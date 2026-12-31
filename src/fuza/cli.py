import argparse
import json
import sys
from collections import Counter
from dataclasses import asdict
from pathlib import Path

from .checks import KitError, check, read, trace
from .report import html


def main(argv=None):
    parser = argparse.ArgumentParser(prog="fuza", description="Find traceability and evidence gaps in a kit workbook.")
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--report", type=Path, help="also write an HTML report here")
    parser.add_argument("--json", type=Path, help="also write the findings as JSON here")
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    args = parser.parse_args(argv)
    try:
        data = read(args.workbook)
        findings = check(data)
        if args.report:
            args.report.write_text(html(args.workbook.name, findings, trace(data)), encoding="utf-8")
        if args.json:
            args.json.write_text(json.dumps([asdict(f) for f in findings], indent=2), encoding="utf-8")
    except (KitError, OSError) as exc:
        print(f"fuza: {exc}", file=sys.stderr)
        return 2
    for f in findings:
        print(f"{f.severity.upper():7} {f.sheet}!{f.row} {f.item}: {f.message} [{f.rule}]")
    count = Counter(f.severity for f in findings)
    print(f"{count['error']} errors, {count['warning']} warnings")
    return int(bool(count["error"] or (args.strict and findings)))
