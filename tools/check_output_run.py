#!/usr/bin/env python3
"""Audit SWAT+ simulation .txt and .csv output files in a run directory.

Example:
    python tools/check_output_run.py /path/to/run_dir --glob "hru_*" --glob "basin_*"
"""
import argparse
import csv
import math
import sys
from pathlib import Path

ID_TIME_COLS = frozenset({
    "jday", "mon", "day", "yr", "unit", "gis_id", "name", "type", "obj",
    "hru", "lyr", "layer", "plant", "op", "date", "time", "step",
})


def parse_rows(path):
    """Return list of tokenized rows for .csv or whitespace-delimited .txt."""
    text = path.read_text(encoding="utf-8", errors="replace")
    raw_lines = [ln for ln in text.splitlines() if ln.strip()]
    if path.suffix.lower() == ".csv":
        return [[cell.strip() for cell in row] for row in csv.reader(raw_lines)]
    return [ln.split() for ln in raw_lines]


def is_int(token):
    try:
        int(token)
        return True
    except ValueError:
        return False


def try_float(token):
    try:
        return float(token)
    except ValueError:
        return None


def looks_like_units_row(row):
    """Heuristic: line 3 is a units row when first token is not an int and <50% parse as floats."""
    if not row:
        return False
    if is_int(row[0]):
        return False
    non_empty = [tok for tok in row if tok != ""]
    if not non_empty:
        return True
    float_count = sum(1 for tok in non_empty if try_float(tok) is not None)
    return float_count * 2 < len(non_empty)


def inspect_file(path):
    """Inspect a single SWAT+ output file and return a summary dict."""
    rows = parse_rows(path)
    n_lines = len(rows)
    if n_lines == 0:
        return {"name": path.name, "lines": 0, "data_rows": 0, "hdr_cols": 0,
                "unit_cols": None, "data_range": None, "flags": ["EMPTY"],
                "zero_cols": [], "num_cols": 0, "has_nonzero": False}
    if n_lines == 1:
        return {"name": path.name, "lines": 1, "data_rows": 0, "hdr_cols": 0,
                "unit_cols": None, "data_range": None, "flags": ["TITLE_ONLY"],
                "zero_cols": [], "num_cols": 0, "has_nonzero": False}

    hdr = rows[1]
    hdr_cols = len(hdr)
    data_start = 2
    unit_cols = None
    if n_lines >= 3 and looks_like_units_row(rows[2]):
        unit_cols = len(rows[2])
        data_start = 3

    data_rows = rows[data_start:]
    flags = []
    if not data_rows:
        flags.append("HEADER_ONLY")

    data_widths = [len(r) for r in data_rows]
    data_range = (min(data_widths), max(data_widths)) if data_widths else None
    if (unit_cols is not None and unit_cols != hdr_cols) or (
        data_range is not None and (data_range[0] != hdr_cols or data_range[1] != hdr_cols)
    ):
        flags.append("COL_MISMATCH")

    # Analyze numeric columns present in header and data rows
    zero_cols = []
    num_cols = 0
    non_finite = False
    has_nonzero = False
    if data_rows:
        check_width = min(hdr_cols, data_range[0])
        for idx in range(check_width):
            col_name = hdr[idx]
            if col_name.lower() in ID_TIME_COLS:
                continue
            vals = []
            all_float = True
            for r in data_rows:
                val = try_float(r[idx])
                if val is None:
                    all_float = False
                    break
                if not math.isfinite(val):
                    non_finite = True
                vals.append(val)
            if not all_float or not vals:
                continue
            num_cols += 1
            if max(abs(v) for v in vals) == 0.0:
                zero_cols.append(col_name)
            else:
                has_nonzero = True

    if non_finite:
        flags.append("NON_FINITE")
    if num_cols > 0 and len(zero_cols) == num_cols:
        flags.append("ALL_ZERO")

    return {
        "name": path.name,
        "lines": n_lines,
        "data_rows": len(data_rows),
        "hdr_cols": hdr_cols,
        "unit_cols": unit_cols,
        "data_range": data_range,
        "flags": flags,
        "zero_cols": zero_cols,
        "num_cols": num_cols,
        "has_nonzero": has_nonzero,
    }


def collect_files(run_dir, globs):
    patterns = globs or ["*.txt", "*.csv"]
    seen = {}
    for pattern in patterns:
        for p in sorted(run_dir.glob(pattern)):
            if p.is_file():
                seen[p.name] = p
    return [seen[k] for k in sorted(seen)]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run_dir", help="SWAT+ run directory containing output files")
    parser.add_argument("--glob", action="append", help="filename glob filter (repeatable; default: *.txt, *.csv)")
    parser.add_argument("--show-zero-cols", action="store_true", help="list all all-zero numeric columns")
    args = parser.parse_args()

    run_dir = Path(args.run_dir).resolve()
    if not run_dir.is_dir():
        parser.error(f"not a directory: {args.run_dir}")

    files = collect_files(run_dir, args.glob)
    if not files:
        print("No matching files found.")
        return 0

    results = [inspect_file(p) for p in files]
    by_name = {r["name"]: r for r in results}

    # Cross-file _aa vs _yr consistency check
    for res in results:
        name = res["name"]
        for suffix in ("_aa.csv", "_aa.txt"):
            if name.endswith(suffix) and "ALL_ZERO" in res["flags"]:
                yr_name = name[:-len(suffix)] + "_yr" + suffix[3:]
                yr_res = by_name.get(yr_name)
                if yr_res and yr_res["has_nonzero"]:
                    res["flags"].append("AA_ZERO_WHILE_YR_NONZERO")

    w = max(len(r["name"]) for r in results)
    print(f"{'file':<{w}}  {'lines':>6}  {'rows':>6}  {'hdr':>4}  {'units':>5}  {'data':>7}  flags")
    print("-" * (w + 46))
    for r in results:
        units_s = "-" if r["unit_cols"] is None else str(r["unit_cols"])
        if r["data_range"] is None:
            data_s = "-"
        elif r["data_range"][0] == r["data_range"][1]:
            data_s = str(r["data_range"][0])
        else:
            data_s = f"{r['data_range'][0]}-{r['data_range'][1]}"
        extra = ""
        if "ALL_ZERO" not in r["flags"] and r["zero_cols"]:
            extra = f"ZERO_COLS={len(r['zero_cols'])}/{r['num_cols']}"
        flag_parts = list(r["flags"]) + ([extra] if extra else [])
        flags_s = ",".join(flag_parts) if flag_parts else "ok"
        print(f"{r['name']:<{w}}  {r['lines']:>6}  {r['data_rows']:>6}  {r['hdr_cols']:>4}  {units_s:>5}  {data_s:>7}  {flags_s}")

    flagged = [r for r in results if r["flags"] or r["zero_cols"]]
    if flagged:
        print("\nDetails:")
        for r in flagged:
            parts = []
            if r["flags"]:
                parts.append(",".join(r["flags"]))
            if r["zero_cols"]:
                cols = r["zero_cols"] if args.show_zero_cols else r["zero_cols"][:6]
                more = "" if args.show_zero_cols or len(r["zero_cols"]) <= 6 else f", ... (+{len(r['zero_cols']) - 6} more)"
                parts.append(f"zero numeric cols ({len(r['zero_cols'])}/{r['num_cols']}): {', '.join(cols)}{more}")
            print(f"  {r['name']}: {'; '.join(parts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
