"""Rating scales, shared by the workbook builder and the checker."""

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


def feasibility(factors):
    """Attack feasibility from {factor: label}, or None if not fully rated."""
    try:
        total = sum(ATTACK[name][factors[name]] for name in ATTACK)
    except KeyError:
        return None
    return [rating for low, rating in FEASIBILITY if total >= low][-1]


def risk(impacts, factors):
    """Risk value 1 to 5 from the four impact ratings and the attack factors."""
    rating = feasibility(factors)
    if rating is None or not impacts or any(i not in IMPACT for i in impacts):
        return None
    return RISK[max(impacts, key=IMPACT.get)][rating]
