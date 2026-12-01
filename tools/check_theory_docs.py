#!/usr/bin/env python3
"""Check SWAT+ theoretical documentation pages before commit.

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
"""
import argparse
import json
import re
import subprocess
import sys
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


def line_count(source, commit, path, cache):
    """Return line count of path at commit, or None if missing."""
    key = (commit, path)
    if key not in cache:
        shown = subprocess.run(
            ["git", "-C", source, "show", f"{commit}:{path}"],
            capture_output=True,
        )
        cache[key] = None if shown.returncode else len(shown.stdout.splitlines())
    return cache[key]


def linked_pages(summary):
    """Collect all local markdown targets referenced in io-docs/SUMMARY.md."""
    pages = set()
    for target in LINK.findall(summary.read_text(encoding="utf-8-sig")):
        target = unquote(target.strip("<>").split("#")[0])
        if target and "://" not in target:
            pages.add((summary.parent / target).resolve())
    return pages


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
    listed = linked_pages(summary) if summary.exists() else None
    counts = dict.fromkeys(CHECKS, 0)
    cache = {}
    for page in sorted(pages):
        for check, detail in check_page(page, args, listed, cache, commit_cache):
            counts[check] += 1
            shown = page.relative_to(REPO) if REPO in page.parents else page
            print(f"{check}: {shown.as_posix()} {detail}".encode("ascii", "backslashreplace").decode())

    if not args.source:
        del counts["badLines"]

    if args.json:
        print(json.dumps({"pages": len(pages), "counts": counts}))
    else:
        print(f"pages={len(pages)} " + " ".join(f"{name}={count}" for name, count in counts.items()))
    if not args.source:
        print("badLines not checked: pass --source to verify linked files and line ranges")
    return 1 if any(counts.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
