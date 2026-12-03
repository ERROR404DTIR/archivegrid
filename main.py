#!/usr/bin/env python3
"""Validate and search a simple archival box/folder catalogue."""
import argparse, csv, json
from datetime import date
FIELDS=("accession","box","folder","title","start_date","end_date")

def validate_records(rows):
    issues=[]; seen=set()
    for line,row in enumerate(rows,2):
        accession=(row.get("accession") or "").strip()
        for field in FIELDS:
            if not (row.get(field) or "").strip(): issues.append({"line":line,"field":field,"issue":"missing value"})
        if accession in seen: issues.append({"line":line,"field":"accession","issue":"duplicate accession"})
        if accession: seen.add(accession)
        try:
            start=date.fromisoformat(row.get("start_date","")); end=date.fromisoformat(row.get("end_date",""))
            if start>end: issues.append({"line":line,"field":"date_range","issue":"start_date is after end_date"})
        except ValueError: issues.append({"line":line,"field":"date_range","issue":"dates must use YYYY-MM-DD"})
    return issues

def search_records(rows, query):
    q=query.casefold().strip()
    if not q: raise ValueError("search query cannot be empty")
    return [r for r in rows if q in " ".join(str(r.get(k,"")) for k in FIELDS).casefold()]

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest="cmd",required=True)
    v=sub.add_parser("validate"); v.add_argument("csv_file")
    f=sub.add_parser("find"); f.add_argument("csv_file"); f.add_argument("query")
    a=p.parse_args()
    try:
        with open(a.csv_file,newline="",encoding="utf-8-sig") as stream:
            reader=csv.DictReader(stream); missing=set(FIELDS)-set(reader.fieldnames or [])
            if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
            rows=list(reader)
        if a.cmd=="validate":
            issues=validate_records(rows); print(json.dumps(issues,indent=2)); return 1 if issues else 0
        matches=search_records(rows,a.query)
        for r in matches: print(f"{r['accession']} · Box {r['box']} / Folder {r['folder']} · {r['title']}")
        print(f"{len(matches)} record(s)")
    except (OSError,ValueError) as exc: p.error(str(exc))
    return 0
if __name__=="__main__": raise SystemExit(main())
