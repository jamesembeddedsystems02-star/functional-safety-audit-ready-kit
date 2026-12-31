"""One-file HTML gap report."""
from collections import Counter
from datetime import date
from html import escape

from . import __version__

CSS = """body{font:15px/1.5 Arial,sans-serif;color:#1c2326;max-width:1100px;margin:32px auto;padding:0 20px}
h1{font-size:26px;margin:0}h2{font-size:18px;margin:32px 0 8px}p{margin:4px 0}
table{border-collapse:collapse;width:100%}th,td{text-align:left;vertical-align:top;padding:6px 10px;border-bottom:1px solid #d5dadc}
th{background:#eef1f2}.error{color:#a3160b;font-weight:bold}.warning{color:#7a5200;font-weight:bold}
.none{color:#a3160b}@media print{body{margin:0}tr{break-inside:avoid}}"""


def html(name, findings, trace, digest="not given"):
    count = Counter(f.severity for f in findings)

    def table(head, rows):
        return ("<table><tr>" + "".join(f"<th>{escape(h)}</th>" for h in head) + "</tr>"
                + "".join("<tr>" + "".join(r) + "</tr>" for r in rows) + "</table>")

    cell = lambda v: f"<td>{escape(str(v))}</td>"
    gaps = [(f'<td class="{f.severity}">{f.severity}</td>', cell(f.sheet), cell(f.row), cell(f.item), cell(f.message))
            for f in findings]
    links = [(cell(g), cell(a), cell(r), cell(t) if t else '<td class="none">none</td>') for g, a, r, t in trace]
    return (f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Gap report: {escape(name)}</title><style>{CSS}</style>'
            f"<h1>Gap report</h1><p>{escape(name)}, {date.today():%d %B %Y}, FUZA {__version__}</p><p>SHA-256 of the workbook: {escape(digest)}</p>"
            f"<p><b>{count['error']} errors, {count['warning']} warnings.</b> "
            "Errors are missing or contradictory evidence. Warnings are open work.</p>"
            "<h2>Gaps</h2>" + (table(["Severity", "Sheet", "Row", "Item", "Gap"], gaps) if gaps else "<p>No gaps found.</p>")
            + "<h2>Traceability</h2>" + table(["Goal", "ASIL", "Requirement path", "Tests"], links)
            + "<p>This report checks links and completeness. It does not judge technical content or replace an assessment.</p></html>")
