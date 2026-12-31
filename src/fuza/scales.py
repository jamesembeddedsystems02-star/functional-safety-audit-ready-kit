"""Rating scales: ASIL rules, and the default TARA tables written to the Scales sheet."""
from dataclasses import dataclass, field

ASIL_RANK = {"QM": 0, "A": 1, "B": 2, "C": 3, "D": 4}

IMPACT = {"Negligible": 0, "Moderate": 1, "Major": 2, "Severe": 3}

# Attack potential values. Project defaults: a customer may agree others.
ATTACK = {
    "Elapsed time": {"<= 1 day": 0, "<= 1 week": 1, "<= 1 month": 4, "<= 6 months": 17, "> 6 months": 19},
    "Expertise": {"Layman": 0, "Proficient": 3, "Expert": 6, "Multiple experts": 8},
    "Knowledge": {"Public": 0, "Restricted": 3, "Confidential": 7, "Strictly confidential": 11},
    "Window": {"Unlimited": 0, "Easy": 1, "Moderate": 4, "Difficult": 10},
    "Equipment": {"Standard": 0, "Specialized": 4, "Bespoke": 7, "Multiple bespoke": 9},
}
# (minimum total, rating), ascending
FEASIBILITY = [(0, "High"), (14, "Medium"), (20, "Low"), (25, "Very low")]
RISK = {
    "Negligible": {"Very low": 1, "Low": 1, "Medium": 1, "High": 1},
    "Moderate": {"Very low": 1, "Low": 2, "Medium": 2, "High": 3},
    "Major": {"Very low": 1, "Low": 2, "Medium": 3, "High": 4},
    "Severe": {"Very low": 2, "Low": 3, "Medium": 4, "High": 5},
}


def asil(s, e, c):
    """ASIL from S, E and C classes such as 'S3', or None if not fully rated."""
    try:
        if (s[0], e[0], c[0]) != ("S", "E", "C"):
            return None
        s, e, c = int(s[1:]), int(e[1:]), int(c[1:])
    except (IndexError, TypeError, ValueError):
        return None
    if not (0 <= s <= 3 and 0 <= e <= 4 and 0 <= c <= 3):
        return None
    if 0 in (s, e, c):
        return "QM"
    return ["QM", "A", "B", "C", "D"][max(0, s + e + c - 6)]


@dataclass(frozen=True)
class Ratings:
    """TARA rating tables. The checker reads them from the workbook's Scales sheet."""

    impact: dict = field(default_factory=lambda: IMPACT)
    attack: dict = field(default_factory=lambda: ATTACK)
    levels: list = field(default_factory=lambda: FEASIBILITY)
    matrix: dict = field(default_factory=lambda: RISK)

    def feasibility(self, factors):
        """Attack feasibility from {factor: label}, or None if not fully rated."""
        try:
            total = sum(points[factors[name]] for name, points in self.attack.items())
        except KeyError:
            return None
        return [rating for low, rating in self.levels if total >= low][-1]

    def risk(self, impacts, factors):
        """Risk value from the impact ratings and the attack factors, or None."""
        rating = self.feasibility(factors)
        if rating is None or not impacts or any(i not in self.impact for i in impacts):
            return None
        return self.matrix[max(impacts, key=self.impact.get)][rating]


def from_rows(rows):
    """Ratings from the rows of a Scales sheet. Raises ValueError if a table is damaged."""
    blocks, block = {}, None
    for row in rows:
        cells = [c for c in row if c is not None]
        if not cells:
            block = None
        elif block is None:
            block = blocks.setdefault("Risk" if row[0] == "Impact" and len(cells) > 2 else row[0], [])
            block.append(cells)
        else:
            block.append(cells)
    try:
        impact = {k: int(v) for k, v in blocks["Impact"][1:]}
        attack = {name: {k: int(v) for k, v in blocks[name][1:]} for name in ATTACK}
        levels = [(int(low), rating) for low, rating in blocks["Total points from"][1:]]
        head, *body = blocks["Risk"]
        matrix = {name: dict(zip(head[1:], map(int, values), strict=True)) for name, *values in body}
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"a rating table is missing or damaged ({exc})") from exc
    if not levels or levels != sorted(levels) or levels[0][0] != 0:
        raise ValueError("feasibility levels must start at 0 and go up")
    if set(matrix) != set(impact) or any(set(r) != {name for _, name in levels} for r in matrix.values()):
        raise ValueError("the risk table does not match the impact and feasibility names")
    return Ratings(impact, attack, levels, matrix)


DEFAULT = Ratings()
