"""Build the customer deliverables: python -m fuza.build [repository folder]"""
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from . import scales
from .content import CHECKLIST, DIA, EXAMPLE, HINTS
from .documents import DOCUMENTS
from .ecu_examples import ECUS
from .example_documents import DOCUMENTS as EXAMPLE_DOCUMENTS, META
from .schema import SHEETS

HEAD, FIRST, LAST = 3, 4, 303  # header row, first and last prepared row
FORMULAS = {("HARA", "ASIL"), ("TARA", "Impact"), ("TARA", "Feasibility"), ("TARA", "Risk")}
NOTES = {
    "HARA": "One row per hazardous event. ASIL is calculated from S, E and C.",
    "Requirements": "One row per requirement. Parent IDs link to safety goals, cybersecurity goals or higher requirements. Separate several IDs with commas.",
    "Tests": "One row per test. Verifies IDs links to requirements, or to goals for validation tests.",
    "TARA": "One row per threat scenario. Impact, feasibility and risk are calculated using the Scales sheet.",
    "DIA": "R responsible, A approves, S supports, I informed, C consulted. Exactly one party is R for each work product.",
    "Checklist": "Answer Yes, Partial, No or N/A. Yes needs an evidence reference. N/A needs a justification.",
}
WIDTHS = {"Hazard ID": 12, "S": 6, "E": 6, "C": 6, "ASIL": 8, "FTTI": 10, "Req ID": 12, "Type": 8, "Test ID": 10,
          "Requirement": 52, "Question": 52, "Evidence an assessor will ask for": 38, "No.": 6, "Work product": 32,
          "Risk": 8, "Answer": 10, "Threat ID": 12, "Evidence or justification": 34, "Reference": 26, "Area": 25,
          "Rating rationale": 32, "Safety goal": 32, "Goal or claim": 32, "Damage scenario": 28, "Threat scenario": 28,
          "Malfunctioning behaviour": 26, "Operational situation": 28, "Hazardous event": 28}
CHOICES = {
    "S": "S0,S1,S2,S3", "E": "E0,E1,E2,E3,E4", "C": "C0,C1,C2,C3", "Type": "FSR,TSR,HSR,SSR,CSR",
    "Decomposed from": "A,B,C,D", "Level": "Unit,Integration,Hardware,System,Vehicle,Review", "Result": "Pass,Fail,Open",
    "Property": "Confidentiality,Integrity,Availability,Authenticity,Authorization", "Treatment": "Avoid,Reduce,Share,Retain",
    "Customer role": "R,A,S,I,C", "Supplier role": "R,A,S,I,C", "Answer": "Yes,Partial,No,N/A",
}
STATUS = {"Requirements": "Draft,Reviewed,Approved", "DIA": "Open,In progress,Done"}

INK, LINE = "1C2326", Side(style="thin", color="D0D6D8")
BOX = Border(left=LINE, right=LINE, top=LINE, bottom=LINE)
HEADER, CALC = PatternFill("solid", fgColor="22343A"), PatternFill("solid", fgColor="E9EDEE")
ASIL_FILL = {"A": "FFF1C9", "B": "FFDF8E", "C": "FFB866", "D": "F28B70"}


def font(**kw):
    return Font(name="Arial", **({"size": 10, "color": INK} | kw))


def title(ws, text, note):
    ws["A1"], ws["A2"] = text, note
    ws["A1"].font, ws["A2"].font = font(size=15, bold=True), font()


def scales_sheet(book):
    ws = book.create_sheet("Scales")
    title(ws, "Scales", "Default ratings for the TARA. You may change the numbers. The workbook and the checker both use this sheet.")
    row, places = 4, {}

    def block(name, head, rows):
        nonlocal row
        for c, value in enumerate(head, 1):
            cell = ws.cell(row, c, value)
            cell.font, cell.fill = font(bold=True, color="FFFFFF"), HEADER
        start = row + 1
        for r, values in enumerate(rows, start):
            for c, value in enumerate(values, 1):
                ws.cell(r, c, value).font = font()
                ws.cell(r, c).border = BOX
        end = start + len(rows) - 1
        places[name] = (start, end)
        row = end + 2

    block("Impact", ["Impact", "Order"], list(scales.IMPACT.items()))
    for factor, values in scales.ATTACK.items():
        block(factor, [factor, "Points"], list(values.items()))
    block("Feasibility", ["Total points from", "Feasibility"], scales.FEASIBILITY)
    columns = ["Very low", "Low", "Medium", "High"]
    block("Risk", ["Impact"] + columns, [[i] + [scales.RISK[i][c] for c in columns] for i in scales.IMPACT])
    ws.column_dimensions["A"].width = 24
    for c in "BCDE":
        ws.column_dimensions[c].width = 14
    ws.sheet_view.showGridLines = False
    return places


def formula(sheet, column, r, places):
    col = {c: get_column_letter(i) for i, c in enumerate(SHEETS[sheet], 1)}
    if column == "ASIL":
        s, e, c = (f"{col[x]}{r}" for x in "SEC")
        return (f'=IF(OR({s}="",{e}="",{c}=""),"",IF(OR({s}="S0",{e}="E0",{c}="C0"),"QM",'
                f'CHOOSE(MAX(1,RIGHT({s})+RIGHT({e})+RIGHT({c})-5),"QM","A","B","C","D")))')
    ref = lambda name, letter: f"Scales!${letter}${places[name][0]}:${letter}${places[name][1]}"
    if column == "Impact":
        cells = [f"{col[c]}{r}" for c in ("Safety", "Financial", "Operational", "Privacy")]
        order = ",".join(f"INDEX({ref('Impact', 'B')},MATCH({c},{ref('Impact', 'A')},0))" for c in cells)
        return f'=IFERROR(INDEX({ref("Impact", "A")},MATCH(MAX({order}),{ref("Impact", "B")},0)),"")'
    if column == "Feasibility":
        total = "+".join(f"INDEX({ref(f, 'B')},MATCH({col[f]}{r},{ref(f, 'A')},0))" for f in scales.ATTACK)
        return f'=IFERROR(INDEX({ref("Feasibility", "B")},MATCH({total},{ref("Feasibility", "A")},1)),"")'
    low, high = places["Risk"]
    return (f'=IFERROR(INDEX(Scales!$B${low}:$E${high},MATCH({col["Impact"]}{r},Scales!$A${low}:$A${high},0),'
            f'MATCH({col["Feasibility"]}{r},Scales!$B${low - 1}:$E${low - 1},0)),"")')


def data_sheet(book, sheet, rows, places):
    ws, columns = book.create_sheet(sheet), SHEETS[sheet]
    title(ws, sheet, NOTES[sheet])
    last = max(FIRST + len(rows) - 1, LAST) if sheet not in ("DIA", "Checklist") else FIRST + len(rows) + 19
    if sheet == "Checklist":
        last = FIRST + len(rows) - 1
    for c, name in enumerate(columns, 1):
        letter, cell = get_column_letter(c), ws.cell(HEAD, c, name)
        cell.font, cell.fill = font(bold=True, color="FFFFFF"), HEADER
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[letter].width = WIDTHS.get(name, 16)
        calculated = (sheet, name) in FORMULAS
        for r in range(FIRST, last + 1):
            cell = ws.cell(r, c)
            if calculated:
                cell.value, cell.fill = formula(sheet, name, r, places), CALC
            elif r - FIRST < len(rows):
                cell.value = rows[r - FIRST][c - 1] or None
            cell.font, cell.border = font(), BOX
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        source = None
        if name in places and not calculated:
            source = f"Scales!$A${places[name][0]}:$A${places[name][1]}"
        elif name in ("Safety", "Financial", "Operational", "Privacy"):
            source = f"Scales!$A${places['Impact'][0]}:$A${places['Impact'][1]}"
        elif name == "ASIL" and not calculated:
            source = '"QM,A,B,C,D"'
        elif name == "Status":
            source = f'"{STATUS[sheet]}"'
        elif name in CHOICES:
            source = f'"{CHOICES[name]}"'
        if source:
            dv = DataValidation(type="list", formula1=source, allow_blank=True, showErrorMessage=True,
                                errorTitle=name, error="Choose a value from the list.")
            dv.add(f"{letter}{FIRST}:{letter}{last}")
            ws.add_data_validation(dv)
        if name == "ASIL":
            for level, colour in ASIL_FILL.items():
                ws.conditional_formatting.add(f"{letter}{FIRST}:{letter}{last}", FormulaRule(
                    formula=[f'{letter}{FIRST}="{level}"'], fill=PatternFill("solid", bgColor=colour)))
    ws.row_dimensions[HEAD].height = 32
    ws.freeze_panes = ws.cell(FIRST, 4 if sheet == "Checklist" else 2)
    ws.auto_filter.ref = f"A{HEAD}:{get_column_letter(len(columns))}{last}"
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation, ws.page_setup.paperSize = "landscape", 9
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{HEAD}:{HEAD}"
    return last


def workbook(path, example=None, subtitle="ISO 26262 and ISO/SAE 21434 project workbook"):
    """Write the blank workbook, or an example if its rows are given."""
    book = Workbook()
    guide = book.active
    guide.title = "Guide"
    places = scales_sheet(book)
    questions = [[i, a, q, e, ref, "", "", ""] for i, (a, q, e, ref) in enumerate(CHECKLIST, 1)]
    if example is EXAMPLE:
        questions[0][5:7] = ["Yes", "SP-001 rev C"]
        questions[1][5:7] = ["Yes", ""]
        questions[7][5:7] = ["Partial", "DIA waiting for customer signature"]
    rows = {s: (example[s] if example else [HINTS[s]]) for s in ("HARA", "Requirements", "Tests", "TARA")}
    rows["DIA"] = example["DIA"] if example else [[n, ref] + [""] * 6 for n, ref in DIA]
    rows["Checklist"] = questions
    last = {s: data_sheet(book, s, rows[s], places) for s in SHEETS}
    book.move_sheet("Scales", offset=len(SHEETS))

    title(guide, "FUZA audit-ready kit", subtitle)
    steps = ["1. Fill in white cells. Grey cells are calculated.",
             "2. Start with HARA and TARA, then add requirements and tests.",
             "3. Use IDs without spaces, and use the same ID everywhere.",
             "4. Rows with an ID starting EX- are examples. The checker skips them. Delete them when you start.",
             "5. Save, then run:  fuza <this file> --report gaps.html"]
    for r, text in enumerate(steps, 4):
        guide.cell(r, 1, text).font = font()
    guide["A11"], guide["B11"] = "Checklist progress", "Questions"
    for c in ("A11", "B11"):
        guide[c].font, guide[c].fill = font(bold=True, color="FFFFFF"), HEADER
    answers = f"Checklist!$F${FIRST}:$F${last['Checklist']}"
    for r, (label, f) in enumerate([("Yes", f'=COUNTIF({answers},"Yes")'), ("Partial", f'=COUNTIF({answers},"Partial")'),
                                    ("No", f'=COUNTIF({answers},"No")'), ("Not applicable", f'=COUNTIF({answers},"N/A")'),
                                    ("Not answered", f"=COUNTBLANK({answers})"), ("Total", "=SUM(B12:B16)")], 12):
        guide.cell(r, 1, label), guide.cell(r, 2, f)
        for c in (1, 2):
            guide.cell(r, c).font, guide.cell(r, c).border = font(bold=label == "Total"), BOX
    guide["A20"] = ("The kit does not contain the text of either standard and does not certify compliance. Clause references point to "
                    "ISO 26262:2018 and ISO/SAE 21434:2021. Check them against your own licensed copy.")
    guide["A20"].font, guide["A20"].alignment = font(), Alignment(wrap_text=True, vertical="top")
    guide.merge_cells("A20:B20")
    guide.row_dimensions[20].height = 48
    guide.column_dimensions["A"].width, guide.column_dimensions["B"].width = 80, 14
    guide.sheet_view.showGridLines = False
    guide.page_setup.paperSize, guide.page_setup.fitToHeight = 9, 0
    guide.sheet_properties.pageSetUpPr.fitToPage = True
    book.save(path)


def shade(cell, colour):
    tag = OxmlElement("w:shd")
    for key, value in (("val", "clear"), ("color", "auto"), ("fill", colour)):
        tag.set(qn(f"w:{key}"), value)
    cell._tc.get_or_add_tcPr().append(tag)


def document(path, name, sections, record=None, meta=META,
             notice="Example only. All names, numbers and results are invented. The open gaps are deliberate."):
    """Write a Word file: a blank template, or a completed example if record is given."""
    doc = Document()
    page = doc.sections[0]
    page.page_width, page.page_height = Mm(210), Mm(297)
    page.left_margin = page.right_margin = page.top_margin = page.bottom_margin = Mm(22)
    for style, size, before, after in (("Normal", 11, 0, 6), ("Title", 24, 0, 4), ("Heading 1", 15, 16, 6)):
        st = doc.styles[style]
        st.font.name, st.font.size, st.font.color.rgb = "Arial", Pt(size), RGBColor.from_string(INK)
        fonts = st.element.get_or_add_rPr().get_or_add_rFonts()
        for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            fonts.attrib.pop(qn(f"w:{key}"), None)
        fonts.set(qn("w:eastAsia"), "Arial")
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(before), Pt(after)
    border = doc.styles["Title"].element.pPr.find(qn("w:pBdr"))
    if border is not None:
        border.getparent().remove(border)

    def table(head, rows):
        t = doc.add_table(rows=1, cols=len(head), style="Table Grid")
        t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
        for row in [None] + rows:
            cells = t.rows[0].cells if row is None else t.add_row().cells
            for cell, value in zip(cells, row or head):
                cell.width = Mm(166 / len(head))
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(2)
                run = p.add_run(value)
                run.font.size = Pt(10)
                if row is None:
                    run.bold, run.font.color.rgb = True, RGBColor(255, 255, 255)
                    shade(cell, "22343A")
        repeat = OxmlElement("w:tblHeader")
        t.rows[0]._tr.get_or_add_trPr().append(repeat)
        for r in t.rows:
            r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        if len(rows) < 8:  # keep a short table on one page
            for r in t.rows[:-1]:
                for cell in r.cells:
                    cell.paragraphs[0].paragraph_format.keep_with_next = True
        doc.add_paragraph().paragraph_format.space_after = Pt(0)

    doc.add_paragraph(name, style="Title")
    doc.add_paragraph(meta if record else "[Project name], [item or element], [customer]")
    table(["Document ID", "Version", "Author", "Reviewed by", "Approved by"], [record or ["[ID]", "0.1 draft", "[name]", "[name, date]", "[name, date]"]])
    note = doc.add_paragraph()
    note.add_run(notice if record else "Replace text in [square brackets]. Delete the guidance in italics before release.").italic = True
    for number, (heading, guidance, body) in enumerate(sections, 1):
        doc.add_heading(f"{number}. {heading}", 1)
        if guidance:
            p = doc.add_paragraph()
            p.paragraph_format.keep_with_next = True
            p.add_run(guidance).italic = True
        for part in body:
            if isinstance(part, tuple):
                table(*part)
            else:
                doc.add_paragraph(part)
    doc.core_properties.title, doc.core_properties.author = name, ""
    doc.settings.element.find(qn("w:zoom")).set(qn("w:percent"), "100")
    doc.save(path)


def build(folder):
    folder.mkdir(parents=True, exist_ok=True)
    workbook(folder / "fuza-kit.xlsx")
    workbook(folder / "example-door-ecu.xlsx", EXAMPLE, "Example project: door ECU (fictional, with deliberate gaps)")
    for filename, (name, sections) in DOCUMENTS.items():
        document(folder / filename, name, sections)
    for filename, (name, record, sections) in EXAMPLE_DOCUMENTS.items():
        document(folder / filename, name, sections, record)


def build_ecus(folder):
    """Write one folder per ECU. The README files in them are written by hand and are kept."""
    for name, ecu in ECUS.items():
        target = folder / name
        target.mkdir(parents=True, exist_ok=True)
        workbook(target / f"{name}-workbook.xlsx", ecu, ecu["title"])
        for filename, (heading, record, sections) in ecu["documents"].items():
            document(target / f"{name}-{filename}", heading, sections, record, ecu["meta"],
                     "Example only. All names, limits, times and ratings are invented. Do not copy them into a product.")


if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    build(root / "kit")
    build_ecus(root / "ecu-functional-safety")
