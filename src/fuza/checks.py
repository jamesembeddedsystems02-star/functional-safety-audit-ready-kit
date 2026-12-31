"""Read a kit workbook and list the gaps an assessor would find."""
import re
import warnings
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

from . import scales
from .schema import IMPACT_COLUMNS, SHEETS


class KitError(Exception):
    """The file cannot be checked."""


@dataclass(frozen=True)
class Finding:
    severity: str  # "error" or "warning"
    rule: str
    sheet: str
    row: int
    item: str
    message: str


def read(path):
    """Return {sheet: [row dict]} plus the TARA ratings under "Scales". Example rows (ID starting EX-) are skipped."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            book = load_workbook(path, data_only=True)
    except (OSError, zipfile.BadZipFile, InvalidFileException, KeyError) as exc:
        raise KitError(f"cannot open {path}: {exc}") from exc
    data = {}
    for sheet, columns in SHEETS.items():
        if sheet not in book.sheetnames:
            raise KitError(f"sheet '{sheet}' is missing")
        rows = list(book[sheet].iter_rows(values_only=True))
        head = next((i for i, r in enumerate(rows) if r and r[0] == columns[0]), None)
        if head is None:
            raise KitError(f"sheet '{sheet}': no header row starting with '{columns[0]}'")
        header = [str(c).strip() if c is not None else "" for c in rows[head]]
        missing = [c for c in columns if c not in header]
        if missing:
            raise KitError(f"sheet '{sheet}': missing column(s) {', '.join(missing)}")
        data[sheet] = []
        for number, values in enumerate(rows[head + 1:], head + 2):
            row = {c: _text(values[header.index(c)]) for c in columns}
            typed = [c for c in columns if c not in ("ASIL", "Impact", "Feasibility", "Risk")]
            if sheet == "Requirements":
                typed = columns
            if any(row[c] for c in typed) and not row[columns[0]].upper().startswith("EX-"):
                data[sheet].append(row | {"_row": number})
    data["Scales"] = scales.DEFAULT
    if "Scales" in book.sheetnames:
        try:
            data["Scales"] = scales.from_rows(list(book["Scales"].iter_rows(min_row=4, values_only=True)))
        except ValueError as exc:
            raise KitError(f"sheet 'Scales': {exc}") from exc
    return data


def _text(value):
    return "" if value is None else str(value).strip()


def ids(cell):
    return [part for part in re.split(r"[,;\s]+", cell) if part]


def goals(data):
    """Safety goals with the highest ASIL of the hazards they cover."""
    found = {}
    for row in data["HARA"]:
        level = scales.asil(row["S"], row["E"], row["C"])
        for goal in ids(row["Safety goal ID"]):
            old = found.get(goal)
            if old is None or scales.ASIL_RANK.get(level, -1) > scales.ASIL_RANK.get(old["asil"], -1):
                found[goal] = {"asil": level, "text": row["Safety goal"] or (old or {}).get("text", ""),
                               "row": old["row"] if old else row["_row"]}
    return found


def cyber_goals(data):
    return {goal: row for row in data["TARA"] if row["Treatment"] == "Reduce"
            for goal in ids(row["Goal or claim ID"])}


def check(data):
    out = []

    def add(severity, rule, sheet, row, item, message):
        out.append(Finding(severity, rule, sheet, row["_row"], item, message))

    for sheet in ("HARA", "Requirements", "Tests", "TARA"):
        key = SHEETS[sheet][0]
        counts = Counter(r[key] for r in data[sheet])
        seen = set()
        for row in data[sheet]:
            if not row[key]:
                add("error", "missing-id", sheet, row, "(blank)", f"{key} is empty")
            elif counts[row[key]] > 1 and row[key] in seen:
                add("error", "duplicate-id", sheet, row, row[key], "ID is already used in this sheet")
            seen.add(row[key])

    # HARA
    for row in data["HARA"]:
        level, item = scales.asil(row["S"], row["E"], row["C"]), row["Hazard ID"]
        if level is None:
            add("error", "hazard-not-rated", "HARA", row, item, "S, E or C is missing or not a valid class")
            continue
        if not row["Rating rationale"]:
            add("error", "rating-without-rationale", "HARA", row, item, "S, E and C have no written rationale")
        if level != "QM" and not row["Safety goal ID"]:
            add("error", "hazard-without-goal", "HARA", row, item, f"ASIL {level} hazard has no safety goal")
        if level != "QM" and row["Safety goal ID"]:
            for column in ("Safety goal", "Safe state", "FTTI"):
                if not row[column]:
                    add("warning", "goal-incomplete", "HARA", row, item, f"{column} is empty")

    # TARA
    ratings = data.get("Scales", scales.DEFAULT)
    for row in data["TARA"]:
        item = row["Threat ID"]
        value = ratings.risk([row[c] for c in IMPACT_COLUMNS], {f: row[f] for f in ratings.attack})
        if value is None:
            add("error", "threat-not-rated", "TARA", row, item, "impact or attack ratings are incomplete")
        treatment = row["Treatment"]
        if not treatment:
            if value is None or value > 1:
                add("error", "risk-without-treatment", "TARA", row, item,
                    f"risk {value or 'not rated'} has no treatment decision")
        elif treatment not in ("Avoid", "Reduce", "Share", "Retain"):
            add("error", "unknown-treatment", "TARA", row, item, f"'{treatment}' is not a treatment option")
        elif treatment == "Reduce" and not row["Goal or claim ID"]:
            add("error", "reduce-without-goal", "TARA", row, item, "risk is to be reduced but has no cybersecurity goal")
        elif treatment in ("Share", "Retain") and not row["Goal or claim"]:
            add("error", "risk-kept-without-claim", "TARA", row, item,
                f"treatment is {treatment} but no cybersecurity claim explains why")

    # Requirements
    safety, cyber = goals(data), cyber_goals(data)
    requirements = {r["Req ID"]: r for r in data["Requirements"] if r["Req ID"]}
    children = defaultdict(list)
    for row in data["Requirements"]:
        for parent in ids(row["Parent IDs"]):
            children[parent].append(row)

    def level_of(name):
        if name in safety:
            return safety[name]["asil"]
        return requirements[name]["ASIL"] if name in requirements else None

    for row in data["Requirements"]:
        item, parents = row["Req ID"], ids(row["Parent IDs"])
        if not row["Requirement"]:
            add("error", "empty-requirement", "Requirements", row, item, "requirement text is empty")
        if not parents:
            add("error", "requirement-without-parent", "Requirements", row, item, "no link to a goal or higher requirement")
        if row["ASIL"] and row["ASIL"] not in scales.ASIL_RANK:
            add("error", "unknown-asil", "Requirements", row, item, f"'{row['ASIL']}' is not an ASIL")
        if row["Decomposed from"] and not row["Independence evidence"]:
            add("error", "decomposition-without-independence", "Requirements", row, item,
                "ASIL is decomposed but no independence evidence is referenced")
        for parent in parents:
            if parent == item:
                add("error", "circular-link", "Requirements", row, item, "requirement is its own parent")
                continue
            if parent not in safety and parent not in cyber and parent not in requirements:
                add("error", "broken-link", "Requirements", row, item, f"parent {parent} does not exist")
                continue
            above = level_of(parent)
            if above not in scales.ASIL_RANK:
                continue
            if not row["ASIL"]:
                add("error", "asil-missing", "Requirements", row, item, f"parent {parent} is ASIL {above} but this has no ASIL")
            elif row["ASIL"] in scales.ASIL_RANK and scales.ASIL_RANK[row["ASIL"]] < scales.ASIL_RANK[above]:
                if not row["Decomposed from"]:
                    add("error", "asil-lowered", "Requirements", row, item,
                        f"ASIL {row['ASIL']} is lower than parent {parent} (ASIL {above}) and no decomposition is recorded")
                elif row["Decomposed from"] != above:
                    add("error", "decomposition-mismatch", "Requirements", row, item,
                        f"decomposed from {row['Decomposed from']} but parent {parent} is ASIL {above}")
                else:
                    parts = [scales.ASIL_RANK.get(c["ASIL"], 0) for c in children[parent] if c["Decomposed from"]]
                    if len(parts) < 2 or sum(parts) < scales.ASIL_RANK[above]:
                        add("error", "decomposition-invalid", "Requirements", row, item,
                            f"decomposed requirements under {parent} do not add up to ASIL {above}")

    for item in _cycles(requirements):
        add("error", "circular-link", "Requirements", requirements[item], item, "requirement links form a loop")

    for name, goal in safety.items():
        if goal["asil"] != "QM" and name not in children:
            add("error", "goal-without-requirement", "HARA", {"_row": goal["row"]}, name, "no requirement implements this safety goal")
    for name, row in cyber.items():
        if name not in children:
            add("error", "goal-without-requirement", "TARA", row, name, "no requirement implements this cybersecurity goal")

    # Tests
    tested, known = defaultdict(list), set(requirements) | set(safety) | set(cyber)
    for row in data["Tests"]:
        item, targets = row["Test ID"], ids(row["Verifies IDs"])
        if not targets:
            add("error", "test-without-target", "Tests", row, item, "test verifies nothing")
        for target in targets:
            tested[target].append(row)
            if target not in known:
                add("error", "broken-link", "Tests", row, item, f"{target} does not exist")
        if row["Result"] == "Fail":
            add("error", "test-failed", "Tests", row, item, "test result is Fail")
        elif row["Result"] == "Pass":
            if not row["Evidence"]:
                add("error", "pass-without-evidence", "Tests", row, item, "marked Pass but no report is referenced")
        else:
            add("warning", "test-open", "Tests", row, item, "test has no Pass or Fail result")
    for name, row in requirements.items():
        if name not in tested:
            add("error", "requirement-without-test", "Requirements", row, name, "no verification covers this requirement")
    for sheet, group in (("HARA", {k: {"_row": v["row"]} for k, v in safety.items() if v["asil"] != "QM"}), ("TARA", cyber)):
        for name, row in group.items():
            if name not in tested:
                add("warning", "goal-not-validated", sheet, row, name, "no validation test refers to this goal")

    # DIA
    for row in data["DIA"]:
        item = row["Work product"]
        roles = [row["Customer role"], row["Supplier role"]]
        if roles.count("R") != 1:
            add("error", "dia-responsibility", "DIA", row, item, "exactly one party must be Responsible (R)")
        if not row["Responsible person"]:
            add("warning", "dia-no-person", "DIA", row, item, "no named responsible person")

    # Checklist
    for row in data["Checklist"]:
        item, answer = row["No."], row["Answer"]
        if not answer:
            add("warning", "question-open", "Checklist", row, item, "question is not answered")
        elif answer in ("Yes", "N/A") and not row["Evidence or justification"]:
            add("error", "answer-without-evidence", "Checklist", row, item, f"answered {answer} with no evidence or justification")
        elif answer in ("No", "Partial"):
            add("warning", "question-not-met", "Checklist", row, item, f"answered {answer}")

    order = {"error": 0, "warning": 1}
    return sorted(out, key=lambda f: (order[f.severity], list(SHEETS).index(f.sheet), f.row, f.rule))


def _cycles(requirements):
    """IDs of requirements that lie on a loop of two or more links."""
    found = []
    for start in requirements:
        stack, seen = [p for p in ids(requirements[start]["Parent IDs"]) if p != start], set()
        while stack:
            node = stack.pop()
            if node == start:
                found.append(start)
                break
            if node in requirements and node not in seen:
                seen.add(node)
                stack += ids(requirements[node]["Parent IDs"])
    return found


def trace(data):
    """Rows (goal, ASIL, requirement chain, tests) for the traceability matrix."""
    children, tests = defaultdict(list), defaultdict(list)
    for row in data["Requirements"]:
        for parent in ids(row["Parent IDs"]):
            children[parent].append(row["Req ID"])
    for row in data["Tests"]:
        for target in ids(row["Verifies IDs"]):
            tests[target].append(f"{row['Test ID']} ({row['Result'] or 'open'})")
    rows = []

    def walk(goal, level, node, path):
        rows.append((goal, level, " > ".join(path), ", ".join(tests[node])))
        for child in children[node]:
            if child not in path:
                walk(goal, level, child, path + [child])

    roots = [(g, v["asil"] or "?") for g, v in goals(data).items()] + [(g, "CS") for g in cyber_goals(data)]
    for goal, level in roots:
        rows.append((goal, level, "", ", ".join(tests[goal])))
        for child in children[goal]:
            walk(goal, level, child, [child])
    return rows
