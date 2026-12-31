"""One faulty dataset for every rule. The same project without the fault must be clean."""
import copy
import random
import re
from pathlib import Path

import pytest

from fuza.checks import TRACE_LIMIT, check, ids, trace
from fuza.schema import SHEETS

THREAT = {"Threat ID": "TH1", "Safety": "Severe", "Financial": "Major", "Operational": "Major", "Privacy": "Negligible",
          "Elapsed time": "<= 1 week", "Expertise": "Expert", "Knowledge": "Public", "Window": "Easy", "Equipment": "Standard",
          "Treatment": "Reduce", "Goal or claim ID": "CG1", "Goal or claim": "x"}
PROJECT = {
    "HARA": [{"Hazard ID": "H1", "S": "S3", "E": "E3", "C": "C3", "Rating rationale": "x", "Safety goal ID": "SG1",
              "Safety goal": "x", "Safe state": "x", "FTTI": "x"}],
    "Requirements": [
        {"Req ID": "R1", "Requirement": "x", "Parent IDs": "SG1", "ASIL": "C"},
        {"Req ID": "R2", "Requirement": "x", "Parent IDs": "R1", "ASIL": "B", "Decomposed from": "C", "Independence evidence": "DFA"},
        {"Req ID": "R3", "Requirement": "x", "Parent IDs": "R1", "ASIL": "A", "Decomposed from": "C", "Independence evidence": "DFA"},
        {"Req ID": "C1", "Requirement": "x", "Parent IDs": "CG1"}],
    "Tests": [{"Test ID": "T1", "Verifies IDs": "R1, R2, R3, C1, SG1, CG1", "Result": "Pass", "Evidence": "TR1"}],
    "TARA": [THREAT],
    "DIA": [{"Work product": "Plan", "Customer role": "A", "Supplier role": "R", "Responsible person": "x"}],
    "Checklist": [{"No.": "1", "Answer": "Yes", "Evidence or justification": "x"}],
}


def dataset(project):
    return {s: [dict.fromkeys(SHEETS[s], "") | r | {"_row": i} for i, r in enumerate(project[s], 4)] for s in SHEETS}


# rule: (sheet, row index, changed cells)
FAULTS = {
    "missing-id": ("Tests", 0, {"Test ID": ""}), "duplicate-id": ("Requirements", 2, {"Req ID": "R2"}),
    "empty-sheet": ("TARA", None, {}),
    "hazard-not-rated": ("HARA", 0, {"E": ""}), "rating-without-rationale": ("HARA", 0, {"Rating rationale": ""}),
    "hazard-without-goal": ("HARA", 0, {"Safety goal ID": ""}), "goal-incomplete": ("HARA", 0, {"FTTI": ""}),
    "goal-text-differs": ("HARA", "add", {**PROJECT["HARA"][0], "Hazard ID": "H2", "Safety goal": "y"}),
    "threat-not-rated": ("TARA", 0, {"Window": "Sometimes"}), "risk-without-treatment": ("TARA", 0, {"Treatment": ""}),
    "unknown-treatment": ("TARA", 0, {"Treatment": "reduce"}), "reduce-without-goal": ("TARA", 0, {"Goal or claim ID": ""}),
    "risk-kept-without-claim": ("TARA", 0, {"Treatment": "Retain", "Goal or claim": ""}),
    "empty-requirement": ("Requirements", 0, {"Requirement": ""}), "requirement-without-parent": ("Requirements", 0, {"Parent IDs": ""}),
    "requirement-without-test": ("Tests", 0, {"Verifies IDs": "R1, R2, R3, SG1, CG1"}), "broken-link": ("Requirements", 1, {"Parent IDs": "R1, R9"}),
    "circular-link": ("Requirements", 0, {"Parent IDs": "SG1, R2"}), "goal-without-requirement": ("Requirements", 3, {"Parent IDs": "R1"}),
    "unknown-asil": ("Requirements", 0, {"ASIL": "E"}), "asil-missing": ("Requirements", 0, {"ASIL": ""}),
    "asil-lowered": ("Requirements", 0, {"ASIL": "B"}), "decomposition-mismatch": ("Requirements", 1, {"Decomposed from": "D"}),
    "decomposition-invalid": ("Requirements", 1, {"ASIL": "A"}), "decomposition-without-independence": ("Requirements", 1, {"Independence evidence": ""}),
    "test-without-target": ("Tests", "add", {"Test ID": "T2", "Result": "Pass", "Evidence": "x"}), "test-failed": ("Tests", 0, {"Result": "Fail"}),
    "pass-without-evidence": ("Tests", 0, {"Evidence": ""}), "test-open": ("Tests", 0, {"Result": "Passed"}),
    "goal-not-validated": ("Tests", 0, {"Verifies IDs": "R1, R2, R3, C1, CG1"}),
    "dia-responsibility": ("DIA", 0, {"Customer role": "R"}), "dia-no-person": ("DIA", 0, {"Responsible person": ""}),
    "unknown-answer": ("Checklist", 0, {"Answer": "yes"}), "answer-without-evidence": ("Checklist", 0, {"Evidence or justification": ""}),
    "question-open": ("Checklist", 0, {"Answer": ""}), "question-not-met": ("Checklist", 0, {"Answer": "Partial"}),
}


def test_clean_project_has_no_findings():
    assert check(dataset(PROJECT)) == []


@pytest.mark.parametrize("rule", FAULTS)
def test_rule_finds_its_fault(rule):
    sheet, index, cells = FAULTS[rule]
    project = copy.deepcopy(PROJECT)
    if index is None:
        project[sheet] = []
    elif index == "add":
        project[sheet].append(cells)
    else:
        project[sheet][index].update(cells)
    assert rule in {f.rule for f in check(dataset(project))}


def test_every_rule_has_a_fault_case():
    page = (Path(__file__).parents[1] / "docs/RULES.md").read_text(encoding="utf-8")
    assert set(FAULTS) == set(re.findall(r"^\| `([a-z-]+)`", page, re.M))


def test_goal_id_used_as_requirement_id():
    project = copy.deepcopy(PROJECT)
    project["Requirements"][3]["Req ID"] = "SG1"
    assert ("duplicate-id", "SG1") in {(f.rule, f.item) for f in check(dataset(project))}


def test_loops_match_a_simple_search():
    """Compare the fast loop search with brute force on random graphs."""
    rng = random.Random(1)
    for _ in range(300):
        names = [f"R{i}" for i in range(7)]
        rows = [{"Req ID": n, "Parent IDs": " ".join(rng.sample(names, rng.choice([0, 1, 1, 2])))} for n in names]
        links = {r["Req ID"]: set(ids(r["Parent IDs"])) - {r["Req ID"]} for r in rows}

        def reaches(start):
            todo, seen = list(links[start]), set()
            while todo:
                n = todo.pop()
                if n not in seen:
                    seen.add(n)
                    todo += links[n]
            return start in seen

        data = dataset({**PROJECT, "Requirements": rows})
        found = {f.item for f in check(data) if f.rule == "circular-link" and "loop" in f.message}
        assert found == {n for n in names if reaches(n)}


def test_large_and_dense_projects_finish():
    chain = [{"Req ID": f"R{i}", "Requirement": "x", "Parent IDs": f"R{i - 1}" if i else "SG1", "ASIL": "C"} for i in range(3000)]
    assert len(trace(dataset({**PROJECT, "Requirements": chain}))) > 3000
    check(dataset({**PROJECT, "Requirements": chain}))
    dense = [{"Req ID": f"L{i}{s}", "Requirement": "x", "ASIL": "C", "Parent IDs": f"L{i - 1}a, L{i - 1}b" if i else "SG1"}
             for i in range(40) for s in "ab"]
    assert len(trace(dataset({**PROJECT, "Requirements": dense}))) == TRACE_LIMIT + 1
