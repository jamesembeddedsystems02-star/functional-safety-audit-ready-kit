import json
import re
from pathlib import Path

import pytest
from openpyxl import load_workbook

from fuza import scales
from fuza.build import build, build_ecus
from fuza.checks import KitError, check, read
from fuza.cli import main
from fuza.ecu_examples import ECUS
from fuza.schema import SHEETS


@pytest.fixture(scope="session")
def kit(tmp_path_factory):
    folder = tmp_path_factory.mktemp("kit")
    build(folder)
    return folder


def rows(**sheets):
    """A dataset from partial rows; anything not given is empty."""
    return {s: [dict.fromkeys(SHEETS[s], "") | r | {"_row": i} for i, r in enumerate(sheets.get(s, []), 4)] for s in SHEETS}


def rules(data):
    return {(f.rule, f.item) for f in check(data) if f.rule != "empty-sheet"}


HAZARD = {"Hazard ID": "H1", "S": "S3", "E": "E3", "C": "C3", "Rating rationale": "x", "Safety goal ID": "SG1",
          "Safety goal": "x", "Safe state": "x", "FTTI": "x"}


def req(name, parent, asil, **more):
    return {"Req ID": name, "Requirement": "x", "Parent IDs": parent, "ASIL": asil} | more


def passed(name, *targets):
    return {"Test ID": name, "Verifies IDs": ", ".join(targets), "Result": "Pass", "Evidence": "TR"}


@pytest.mark.parametrize("sec,expected", [("333", "C"), ("343", "D"), ("322", "A"), ("142", "A"), ("111", "QM"), ("043", "QM"), ("303", "QM"), ("340", "QM")])
def test_asil(sec, expected):
    assert scales.asil(*(a + b for a, b in zip("SEC", sec))) == expected


@pytest.mark.parametrize("bad", [("", "E1", "C1"), ("S4", "E1", "C1"), ("E1", "S1", "C1"), ("Sx", "E1", "C1")])
def test_asil_rejects_bad_classes(bad):
    assert scales.asil(*bad) is None


def test_complete_chain_has_no_findings():
    assert rules(rows(HARA=[HAZARD], Requirements=[req("R1", "SG1", "C")], Tests=[passed("T1", "R1", "SG1")])) == set()


def test_valid_decomposition_is_accepted():
    parts = {"Decomposed from": "C", "Independence evidence": "DFA"}
    data = rows(HARA=[HAZARD], Requirements=[req("R1", "SG1", "B", **parts), req("R2", "SG1", "A", **parts)], Tests=[passed("T1", "R1", "R2", "SG1")])
    assert rules(data) == set()


def test_decomposition_must_add_up():
    parts = {"Decomposed from": "C", "Independence evidence": "DFA"}
    data = rows(HARA=[HAZARD], Requirements=[req("R1", "SG1", "A", **parts), req("R2", "SG1", "A", **parts)], Tests=[passed("T1", "R1", "R2", "SG1")])
    assert rules(data) == {("decomposition-invalid", "R1"), ("decomposition-invalid", "R2")}


def test_circular_requirements_are_reported_and_do_not_hang():
    data = rows(Requirements=[req("R1", "R2", "B"), req("R2", "R1", "B")], Tests=[passed("T1", "R1", "R2")])
    assert rules(data) == {("circular-link", "R1"), ("circular-link", "R2")}


def test_example_reports_exactly_the_seeded_gaps(kit):
    data = read(kit / "example-door-ecu.xlsx")
    found = {(f.rule, f.item) for f in check(data) if f.rule != "question-open"}
    assert found == {
        ("rating-without-rationale", "HAZ-03"), ("hazard-without-goal", "HAZ-03"), ("asil-lowered", "SSR-01"),
        ("requirement-without-parent", "SSR-03"), ("requirement-without-test", "SSR-02"), ("requirement-without-test", "SSR-03"),
        ("goal-without-requirement", "CSG-02"), ("test-failed", "T-03"), ("pass-without-evidence", "T-04"),
        ("test-open", "T-05"), ("broken-link", "T-06"), ("goal-not-validated", "SG-02"),
        ("goal-not-validated", "CSG-01"), ("goal-not-validated", "CSG-02"), ("risk-without-treatment", "TH-03"),
        ("dia-responsibility", "Safety case"), ("dia-no-person", "Safety case"),
        ("answer-without-evidence", "2"), ("question-not-met", "8"),
    }


def test_blank_workbook_skips_example_rows(kit):
    data = read(kit / "fuza-kit.xlsx")
    assert not any(data[s] for s in ("HARA", "Requirements", "Tests", "TARA"))


def test_cli_exit_codes_and_escaped_report(kit, tmp_path, capsys):
    book = load_workbook(kit / "example-door-ecu.xlsx")
    book["Requirements"]["A4"] = "<script>"
    book.save(tmp_path / "x.xlsx")
    assert main([str(tmp_path / "x.xlsx"), "--report", str(tmp_path / "r.html")]) == 1
    page = Path(tmp_path / "r.html").read_text(encoding="utf-8")
    assert "<script>" not in page and "&lt;script&gt;" in page
    assert main([str(tmp_path / "missing.xlsx")]) == 2


def test_missing_sheet_is_a_clear_error(kit, tmp_path):
    book = load_workbook(kit / "fuza-kit.xlsx")
    del book["TARA"]
    book.save(tmp_path / "x.xlsx")
    with pytest.raises(KitError, match="TARA"):
        read(tmp_path / "x.xlsx")


def scale_cell(ws, text, occurrence=1):
    hits = [c for r in ws.iter_rows(max_col=1) for c in r if c.value == text]
    return hits[occurrence - 1]


def test_workbook_scales_match_the_defaults(kit):
    assert read(kit / "fuza-kit.xlsx")["Scales"] == scales.DEFAULT


def test_customer_scales_change_the_result(kit, tmp_path):
    """TH-03 needs a treatment at risk 3, but not when the customer table says 1."""
    book = load_workbook(kit / "example-door-ecu.xlsx")
    ws = book["Scales"]
    ws.cell(scale_cell(ws, "Moderate", 3).row, 5).value = 1
    book.save(tmp_path / "x.xlsx")
    assert ("risk-without-treatment", "TH-03") not in {(f.rule, f.item) for f in check(read(tmp_path / "x.xlsx"))}


def test_damaged_scales_are_a_clear_error(kit, tmp_path):
    book = load_workbook(kit / "fuza-kit.xlsx")
    scale_cell(book["Scales"], "Expert").offset(0, 1).value = "six"
    book.save(tmp_path / "x.xlsx")
    with pytest.raises(KitError, match="Scales"):
        read(tmp_path / "x.xlsx")


def test_json_output(kit, tmp_path):
    main([str(kit / "example-door-ecu.xlsx"), "--json", str(tmp_path / "f.json")])
    first = json.loads((tmp_path / "f.json").read_text(encoding="utf-8"))[0]
    assert set(first) == {"severity", "rule", "sheet", "row", "item", "message"}


def test_every_rule_is_documented():
    root = Path(__file__).parents[1]
    code = (root / "src/fuza/checks.py").read_text(encoding="utf-8")
    page = (root / "docs/RULES.md").read_text(encoding="utf-8")
    used = set(re.findall(r'add\("(?:error|warning)", "([a-z-]+)"', code))
    assert used and used == set(re.findall(r"^\| `([a-z-]+)`", page, re.M))


def test_formula_without_result_is_not_skipped(kit, tmp_path):
    """openpyxl stores no results, so a formula in an input cell must stop the check."""
    book = load_workbook(kit / "example-door-ecu.xlsx")
    book["Requirements"]["A4"] = '="FSR-"&"01"'
    book.save(tmp_path / "x.xlsx")
    with pytest.raises(KitError, match="formula without a stored result"):
        read(tmp_path / "x.xlsx")


def test_number_ids_link(kit, tmp_path):
    book = load_workbook(kit / "fuza-kit.xlsx")
    book["Requirements"].append([12.0, "FSR", "x"])
    book.save(tmp_path / "x.xlsx")
    assert read(tmp_path / "x.xlsx")["Requirements"][0]["Req ID"] == "12"


def test_output_never_overwrites_the_workbook(kit):
    path = str(kit / "example-door-ecu.xlsx")
    before = Path(path).read_bytes()
    with pytest.raises(SystemExit) as stop:
        main([path, "--report", path])
    assert stop.value.code == 2 and Path(path).read_bytes() == before


@pytest.mark.parametrize("content", [b"", b"not a workbook", b"PK\x03\x04broken"])
def test_unreadable_files_return_2(tmp_path, content):
    (tmp_path / "x.xlsx").write_bytes(content)
    assert main([str(tmp_path / "x.xlsx")]) == 2


def test_truncated_workbooks_never_look_clean(kit, tmp_path):
    whole = (kit / "example-door-ecu.xlsx").read_bytes()
    for part in range(1, 10):
        (tmp_path / "x.xlsx").write_bytes(whole[:len(whole) * part // 10])
        assert main([str(tmp_path / "x.xlsx")]) == 2


@pytest.mark.parametrize("name", ECUS)
def test_ecu_examples_have_open_work_but_no_errors(name, tmp_path):
    build_ecus(tmp_path)
    data = read(tmp_path / name / f"{name}-workbook.xlsx")
    findings = check(data)
    assert [f for f in findings if f.severity == "error"] == []
    assert {f.rule for f in findings} == {"test-open", "question-open"}


@pytest.mark.parametrize("name", ECUS)
def test_ecu_concept_matches_its_hara(name):
    """The ASIL and FTTI in the Word concept must equal the calculated values."""
    rows = {r[10]: (scales.asil(*r[5:8]), r[13]) for r in ECUS[name]["HARA"]}
    table = ECUS[name]["documents"]["functional-safety-concept.docx"][2][0][2][0][1]
    assert {r[0]: (r[2], r[4]) for r in table} == rows


def test_every_ecu_folder_is_complete():
    root = Path(__file__).parents[1] / "ecu-functional-safety"
    for name in ECUS:
        files = {p.name for p in (root / name).iterdir()}
        assert {"README.md", f"{name}-workbook.xlsx", f"{name}-gap-report.html",
                f"{name}-item-definition.docx", f"{name}-functional-safety-concept.docx"} <= files
        assert f"({name}/README.md)" in (root / "README.md").read_text(encoding="utf-8")
