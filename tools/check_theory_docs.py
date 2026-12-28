#!/usr/bin/env python3
r"""Check SWAT+ theoretical documentation pages before commit.

Usage:
    python tools/check_theory_docs.py <paths...> --commit <full sha> --source <SWAT+ checkout>

Checks:
- zwsp: zero-width space characters (\u200b)
- entity20: literal &#x20; entities
- htmlTables: raw <table> tags outside fenced code blocks
- textUnderscore: underscores inside \\text{...} (breaks GitBook KaTeX)
- inlineMathUnderscore: unbraced }_<alnum> inside inline $...$
- unbalancedMath: odd number of $$ delimiters
- brokenLinks: local relative markdown links whose target file does not exist
- untitledSlug: links pointing to legacy untitled/ paths
- badUrls: swatplus GitHub blob links not pinned to --commit (unless --allow-other-commits)
- badLines: linked source files missing or line ranges out of bounds at --commit
- unlisted: pages under io-docs/ missing from io-docs/SUMMARY.md
- topCodeLeak: source/input/bug specifics above 'Source Code Implementation' (unless --allow-top-code);
  input file names and introduction-1/ links are allowed under 'Model Implementation'

When --strict is passed, also check:
- topBackticks: inline `...` code spans above 'Source Code Implementation'
- bareF90: unlinked *.f90 mentions outside fenced blocks and markdown links
- unmatchedBackticks: lines outside fenced blocks with an odd number of backticks
- staleBib: stale "missing/absent from bibliography/references.md" notes in prose
- tierJargon: internal Tier A-E labels leaked into user-facing prose
- strayQ: encoding glitches matching [A-Za-z]?[A-Za-z] outside URLs and code
- missingFortran: pages with 'Source Code Implementation' having zero fortran code blocks
- missingClass: pages with display equations or non-README pages missing a classification table/header
- missingSymTable: pages with display equations or non-README pages missing 'Term or result | Source-code value | Origin'
- badSnippets: fortran blocks with '...' ellipses or lacking a preceding pinned #La-Lb link matching their exact lines at --commit
- trailingSpace: lines ending with trailing spaces or tabs (also emits advisory SUSPICIOUS_FORTRAN for declaration-only/stub blocks)

When --style is passed, also enforce:
- inlineWhere: non-bulleted 'where $...$' lines outside fenced code blocks
- britishSpelling: British unit spellings (millimetre(s), metre(s), litre(s), tonne(s)) outside code/URLs
- suspiciousFortran: declaration-only or bare header Fortran blocks (type/use/real/integer/character/logical/implicit/namelist/subroutine/module)
- sectionOrder: 'Related literature' heading placed before 'Changes from SWAT 2009'

When --check-numbering is passed, also enforce:
- numbering: display equation labels (\qquad \text{S:C.SC.N}) ordered by io-docs/SUMMARY.md must run strictly 1..K per prefix without gaps or duplicates
"""
import argparse
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path
from urllib.parse import unquote

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "io-docs"
CHECKS = (
    "zwsp",
    "entity20",
    "htmlTables",
    "textUnderscore",
    "inlineMathUnderscore",
    "unbalancedMath",
    "brokenLinks",
    "untitledSlug",
    "badUrls",
    "badLines",
    "unlisted",
    "topCodeLeak",
)
STRICT_CHECKS = (
    "topBackticks",
    "bareF90",
    "unmatchedBackticks",
    "staleBib",
    "tierJargon",
    "strayQ",
    "missingFortran",
    "missingClass",
    "missingSymTable",
    "badSnippets",
    "trailingSpace",
)
STYLE_CHECKS = (
    "inlineWhere",
    "britishSpelling",
    "suspiciousFortran",
    "sectionOrder",
)
NUMBERING_CHECKS = ("numbering",)

DECL_LINE_RE = re.compile(
    r"^(?:type\b|end\s*type\b|real\b|integer\b|character\b|logical\b|use\b|implicit\b|namelist\b|subroutine\b|module\b|allocate\b|deallocate\b)",
    re.I,
)
INLINE_WHERE_RE = re.compile(r"(?m)^where\s+\$")
BRITISH_RE = re.compile(r"\b(?:milli|centi|kilo)?metres?\b|\blitres?\b|\btonnes?\b|\bcancell(?:ed|ing)\b", re.I)
EQ_TAG_RE = re.compile(r"\\qquad\s*\\text\{(\d+:\d+(?:\.\d+)*)\.(\d+)\}")

TOP_SRC_HDR = re.compile(r"^#{2,3}\s+Source Code Implementation\b", re.M | re.I)
CHANGES_HDR = re.compile(r"^#{2,3}\s+Changes from SWAT 2009\b", re.M | re.I)
LIT_HDR = re.compile(r"^#{2,3}\s+Related literature\b", re.M | re.I)
DISP_EQ_RE = re.compile(r"(?m)^\$\$(?:[^\n]*\$\$|\s*\n.*?\n\$\$)", flags=re.S)
F90_FENCE_RE = re.compile(r"```fortran\r?\n(.*?)\r?\n```", flags=re.S | re.I)
STALE_BIB_RE = re.compile(
    r"\b(?:absent|missing|lacks?|not\s+listed|not\s+present|not\s+in)\b.{0,45}\b(?:bibliography|references\.md|reference\s+list)\b",
    re.I,
)
TIER_JARGON_RE = re.compile(r"\bTier\s+[A-E]\b")
STRAY_Q_RE = re.compile(r"[A-Za-z]\?[A-Za-z]")
CLS_HEADER_RE = re.compile(
    r"(^\*\*Classification:\s*|\|\s*Equation\b|\|\s*Process\b|\|\s*Relationship to current SWAT\+ code\s*\||\*\*[^*\n]+?\s+[—–-]\s+[^*\n]+?\.\*\*)",
    re.I | re.M,
)
SYM_TBL_RE = re.compile(
    r"\|\s*Term or result\s*\|\s*Source-code value\s*\|\s*Origin\s*\|",
    re.I,
)
# '### Model Implementation' may name input files and link to their pages.
MODEL_IMPL_SECTION = re.compile(
    r"^###[ \t]+Model Implementation[ \t]*$.*?(?=^#{1,3}[ \t]|\Z)", re.M | re.S
)
INPUT_FILE_LABELS = ("intro1Link", "inputFilename")
TOP_LEAK_PATTERNS = (
    ("f90", re.compile(r"\.f90(?:\.in)?\b")),
    ("githubUrl", re.compile(r"github\.com/swat-model/swatplus")),
    ("intro1Link", re.compile(r"introduction-1/")),
    ("structAccess", re.compile(r"`[^`\n]*[A-Za-z_)\]]%[A-Za-z_][^`\n]*`")),
    (
        "inputFilename",
        re.compile(
            r"\b[\w-]+\.(?:bsn|hyd|cli|sim|sol|lum|wet|con|dat|hru|wgn|pcp|tmp|slr|hmd|wnd|pet|sno|urb|cha|shf|ini|sch)\b"
        ),
    ),
    ("modelIssues", re.compile(r"MODEL_ISSUES\.md")),
)

LINK = re.compile(r"\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
SOURCE_URL = re.compile(
    r"https://github\.com/swat-model/swatplus/blob/([^/\s)]+)/([^\s)#\"]+)(?:#L(\d+)(?:-L(\d+))?)?"
)


def commit_exists(source, commit, commit_cache):
    """Return True if commit exists in source checkout."""
    if commit not in commit_cache:
        res = subprocess.run(
            ["git", "-C", source, "cat-file", "-e", f"{commit}^{{commit}}"],
            capture_output=True,
        )
        commit_cache[commit] = res.returncode == 0
    return commit_cache[commit]


def file_lines(source, commit, path, lines_cache):
    """Return list of right-stripped lines for path at commit, or None if missing."""
    key = (commit, path)
    if key not in lines_cache:
        shown = subprocess.run(
            ["git", "-C", source, "show", f"{commit}:{path}"],
            capture_output=True,
        )
        if shown.returncode:
            lines_cache[key] = None
        else:
            raw = shown.stdout.decode("utf-8", errors="replace").splitlines()
            lines_cache[key] = [line.rstrip() for line in raw]
    return lines_cache[key]


def line_count(source, commit, path, cache):
    """Return line count of path at commit, or None if missing."""
    lines = file_lines(source, commit, path, cache)
    return None if lines is None else len(lines)


def is_suspicious_fortran(block_text):
    """Return a short reason if a fortran block is declaration-only or a stub header."""
    lines = [
        line.strip()
        for line in block_text.splitlines()
        if line.strip() and not line.strip().startswith("!")
    ]
    if not lines:
        return "empty or comment-only"
    if all(DECL_LINE_RE.match(line) for line in lines):
        return f"declaration-only ({lines[0][:50]})"
    return None


def summary_order(summary):
    """Return local markdown paths in io-docs/SUMMARY.md reading order."""
    ordered = []
    seen = set()
    for target in LINK.findall(summary.read_text(encoding="utf-8-sig")):
        target = unquote(target.strip("<>").split("#")[0])
        if target and "://" not in target:
            resolved = (summary.parent / target).resolve()
            if resolved not in seen:
                seen.add(resolved)
                ordered.append(resolved)
    return ordered


def check_numbering(pages, ordered_summary):
    """Yield ('numbering', detail) tuples if equation tags per prefix are not 1..K."""
    rank = {path: idx for idx, path in enumerate(ordered_summary)}
    ordered_pages = sorted(pages, key=lambda p: (rank.get(p, len(rank)), p.as_posix()))
    groups = {}
    for page in ordered_pages:
        if "theoretical-documentation" not in page.parts or page.name == "references.md":
            continue
        text = page.read_text(encoding="utf-8-sig")
        for prefix, num in EQ_TAG_RE.findall(text):
            groups.setdefault(prefix, []).append((int(num), page))
    for prefix, items in sorted(groups.items()):
        actual = [num for num, _ in items]
        expected = list(range(1, len(actual) + 1))
        if actual != expected:
            first_page = items[0][1]
            shown = first_page.relative_to(REPO) if REPO in first_page.parents else first_page
            yield (
                "numbering",
                f"{shown.as_posix()} prefix {prefix}: found {actual}, expected {expected}",
            )


def linked_pages(summary):
    """Collect all local markdown targets referenced in io-docs/SUMMARY.md."""
    return set(summary_order(summary))


def check_page(page, args, listed, cache, commit_cache=None):
    """Yield (check, detail) pairs for problems found in one page."""
    if commit_cache is None:
        commit_cache = {}
    text = page.read_text(encoding="utf-8-sig")

    for _ in range(text.count("\u200b")):
        yield "zwsp", ""
    for _ in range(text.count("&#x20;")):
        yield "entity20", ""

    no_code = re.sub(r"```.*?```", "", text, flags=re.S)
    for found in re.findall(r"<table\b[^>]*>", no_code, flags=re.I):
        yield "htmlTables", found
    for found in re.findall(r"\\text\{[^}]*_[^}]*\}", text):
        yield "textUnderscore", found

    no_display = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
    for found in re.findall(r"(?<![\\$])\$(?!\$)([^$\n]+)\$", no_display):
        if re.search(r"\}_\w", found):
            yield "inlineMathUnderscore", found
    if text.count("$$") % 2:
        yield "unbalancedMath", "odd number of $$"

    for target in LINK.findall(text):
        target = target.strip("<>")
        if "untitled/" in target:
            yield "untitledSlug", target
        if target.startswith(("#", "mailto:")) or "://" in target:
            continue
        local = unquote(target.split("#")[0])
        if local and not (page.parent / local).exists():
            yield "brokenLinks", target

    for sha, path, first, last in SOURCE_URL.findall(text):
        if sha != args.commit:
            if args.allow_other_commits and re.fullmatch(r"[0-9a-f]{40}", sha):
                if not args.source or not commit_exists(args.source, sha, commit_cache):
                    continue
            else:
                yield "badUrls", f"{sha[:8]}/{path}"
                continue
        if args.source:
            total = line_count(args.source, sha, path, cache)
            end = int(last or first or 0)
            if total is None:
                yield "badLines", f"{path} is not in {sha[:8]}"
            elif end > total or (first and not 1 <= int(first) <= end):
                yield "badLines", f"{path}#L{first}-L{end} (file has {total} lines)"

    if listed is not None and page.name != "SUMMARY.md" and DOCS in page.parents and page not in listed:
        yield "unlisted", "not in io-docs/SUMMARY.md"

    if not args.allow_top_code and "theoretical-documentation" in page.parts and page.name != "references.md":
        hdr = TOP_SRC_HDR.search(text)
        top = text[: hdr.start()] if hdr else text
        short_sha = args.commit[:8]
        if short_sha in top:
            yield "topCodeLeak", f"sha ({short_sha})"
        top_no_impl = MODEL_IMPL_SECTION.sub("", top)
        for label, pat in TOP_LEAK_PATTERNS:
            found = pat.search(top_no_impl if label in INPUT_FILE_LABELS else top)
            if found:
                yield "topCodeLeak", f"{label} ({found.group(0)})"

    if args.strict and "theoretical-documentation" in page.parts and page.name != "references.md":
        hdr = TOP_SRC_HDR.search(text)
        top = text[: hdr.start()] if hdr else text
        impl = text[hdr.end() :] if hdr else ""
        is_readme = page.name.lower() == "readme.md"

        top_no_code = re.sub(r"```.*?```", "", top, flags=re.S)
        for bt in re.findall(r"`[^`\n]+`", top_no_code):
            yield "topBackticks", bt

        no_links = re.sub(r"\[[^\]]+\]\([^)]+\)", "", no_code)
        for bare in re.findall(r"\b[a-zA-Z0-9_]+\.f90\b", no_links):
            yield "bareF90", bare

        in_fence = False
        for idx, line in enumerate(text.splitlines(), start=1):
            if line.endswith((" ", "\t")):
                yield "trailingSpace", f"line {idx}"
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence and line.count("`") % 2 == 1:
                yield "unmatchedBackticks", f"line {idx}"

        no_code_urls = re.sub(r"(\[[^\]]+\])\([^)]+\)", r"\1", no_code)
        for m in STALE_BIB_RE.finditer(no_code_urls):
            yield "staleBib", m.group(0)
        for m in TIER_JARGON_RE.finditer(no_code_urls):
            yield "tierJargon", m.group(0)
        for m in STRAY_Q_RE.finditer(no_code_urls):
            yield "strayQ", m.group(0)

        disp_eqs = len(DISP_EQ_RE.findall(top))
        h3s = len(re.findall(r"^###\s+", top, flags=re.M))
        total_lines = len(text.splitlines())

        if hdr:
            blocks = list(F90_FENCE_RE.finditer(impl))
            if not blocks:
                yield "missingFortran", "0 fortran code blocks under Source Code Implementation"
            needs_eq_tables = (disp_eqs > 0) or (not is_readme)
            if needs_eq_tables and not CLS_HEADER_RE.search(impl):
                yield "missingClass", "missing classification header or Process/Equation table"
            if needs_eq_tables and not SYM_TBL_RE.search(impl):
                yield "missingSymTable", "missing 'Term or result | Source-code value | Origin' table"

            prev_end = 0
            for bidx, m in enumerate(blocks, start=1):
                blines = [line.rstrip() for line in m.group(1).splitlines()]
                if any(line.strip() == "..." for line in blines):
                    yield "badSnippets", f"block {bidx} contains '...' placeholder"
                elif args.source:
                    prose_before = impl[prev_end : m.start()]
                    pinned = [
                        (path, int(first), int(last or first))
                        for sha, path, first, last in SOURCE_URL.findall(prose_before)
                        if sha == args.commit and first
                    ]
                    matched = False
                    dedent_blk = textwrap.dedent("\n".join(blines)).splitlines()
                    for path, a, b in pinned:
                        src_lines = file_lines(args.source, args.commit, path, cache)
                        if src_lines is not None and len(src_lines) >= b and b >= a:
                            dedent_src = textwrap.dedent("\n".join(src_lines[a - 1 : b])).splitlines()
                            if dedent_src == dedent_blk:
                                matched = True
                                break
                    if not matched:
                        yield "badSnippets", f"block {bidx} lacks preceding pinned #La-Lb link matching exact source lines"
                reason = is_suspicious_fortran(m.group(1))
                if reason:
                    if args.style:
                        yield "suspiciousFortran", f"block {bidx}: {reason}"
                    else:
                        shown = page.relative_to(REPO) if REPO in page.parents else page
                        print(f"SUSPICIOUS_FORTRAN: {shown.as_posix()} block {bidx}: {reason}")
                prev_end = m.end()

        if (disp_eqs >= 7) or (disp_eqs >= 4 and h3s >= 2) or (total_lines >= 180):
            shown = page.relative_to(REPO) if REPO in page.parents else page
            print(f"SPLIT_CANDIDATE: {shown.as_posix()} (eqs={disp_eqs}, h3={h3s}, lines={total_lines})")

    if args.style and "theoretical-documentation" in page.parts and page.name != "references.md":
        no_code_urls = re.sub(r"(\[[^\]]+\])\([^)]+\)", r"\1", no_code)
        for m in INLINE_WHERE_RE.finditer(no_code):
            yield "inlineWhere", m.group(0).strip()
        for m in BRITISH_RE.finditer(no_code_urls):
            yield "britishSpelling", m.group(0)
        if not args.strict:
            for bidx, m in enumerate(F90_FENCE_RE.finditer(text), start=1):
                reason = is_suspicious_fortran(m.group(1))
                if reason:
                    yield "suspiciousFortran", f"block {bidx}: {reason}"
        chg_m = CHANGES_HDR.search(no_code)
        lit_m = LIT_HDR.search(no_code)
        if chg_m and lit_m and lit_m.start() < chg_m.start():
            yield "sectionOrder", "Related literature appears before Changes from SWAT 2009"


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("paths", nargs="+", help="pages or folders to check")
    parser.add_argument("--commit", required=True, help="full SWAT+ commit sha this review targets")
    parser.add_argument("--source", help="SWAT+ git checkout that contains the commit")
    parser.add_argument(
        "--allow-other-commits",
        action="store_true",
        help="allow links pinned to other 40-char commits",
    )
    parser.add_argument(
        "--allow-top-code",
        action="store_true",
        help="skip checking for source/input specifics above Source Code Implementation",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="enforce full theoretical-documentation pilot standard and exact #La-Lb snippet verification",
    )
    parser.add_argument(
        "--style",
        action="store_true",
        help="enforce bulleted where: lists, American English unit spellings, section order, and reject declaration-only/stub Fortran blocks",
    )
    parser.add_argument(
        "--check-numbering",
        action="store_true",
        help="verify sequential 1..K display equation numbering per prefix in io-docs/SUMMARY.md order",
    )
    parser.add_argument("--json", action="store_true", help="print summary counts as JSON")
    args = parser.parse_args()

    if not re.fullmatch(r"[0-9a-f]{40}", args.commit):
        parser.error("--commit must be a full 40-character sha")
    commit_cache = {}
    if args.source and not commit_exists(args.source, args.commit, commit_cache):
        parser.error(f"{args.source} does not contain commit {args.commit}")

    pages = set()
    for name in args.paths:
        path = Path(name).resolve()
        if not path.exists():
            parser.error(f"no such path: {name}")
        pages.update(path.rglob("*.md") if path.is_dir() else [path])
    if not pages:
        parser.error("no markdown pages found")

    summary = DOCS / "SUMMARY.md"
    ordered = summary_order(summary) if summary.exists() else []
    listed = set(ordered) if summary.exists() else None
    active_checks = (
        CHECKS
        + (STRICT_CHECKS if args.strict else ())
        + (STYLE_CHECKS if args.style else ())
        + (NUMBERING_CHECKS if args.check_numbering else ())
    )
    counts = dict.fromkeys(active_checks, 0)
    cache = {}
    for page in sorted(pages):
        for check, detail in check_page(page, args, listed, cache, commit_cache):
            counts[check] += 1
            shown = page.relative_to(REPO) if REPO in page.parents else page
            print(f"{check}: {shown.as_posix()} {detail}".encode("ascii", "backslashreplace").decode())

    if args.check_numbering:
        for check, detail in check_numbering(pages, ordered):
            counts[check] += 1
            print(f"{check}: {detail}".encode("ascii", "backslashreplace").decode())

    if not args.source:
        del counts["badLines"]
        counts.pop("badSnippets", None)

    if args.json:
        print(json.dumps({"pages": len(pages), "counts": counts}))
    else:
        print(f"pages={len(pages)} " + " ".join(f"{name}={count}" for name, count in counts.items()))
    if not args.source:
        print("badLines not checked: pass --source to verify linked files and line ranges")
    return 1 if any(counts.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
