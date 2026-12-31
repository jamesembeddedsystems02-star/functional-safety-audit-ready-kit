import json
import re
from pathlib import Path

import pytest
from openpyxl import load_workbook

from fuza import scales
from fuza.build import build
from fuza.checks import KitError, check, read
from fuza.cli import main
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
    return {(f.rule, f.item) for f in check(data)}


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
    assert check(rows(HARA=[HAZARD], Requirements=[req("R1", "SG1", "C")], Tests=[passed("T1", "R1", "SG1")])) == []


def test_valid_decomposition_is_accepted():
    parts = {"Decomposed from": "C", "Independence evidence": "DFA"}
    data = rows(HARA=[HAZARD], Requirements=[req("R1", "SG1", "B", **parts), req("R2", "SG1", "A", **parts)], Tests=[passed("T1", "R1", "R2", "SG1")])
    assert check(data) == []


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
