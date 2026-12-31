"""Sheet names and columns. The builder writes these and the checker reads them."""

SHEETS = {
    "HARA": ["Hazard ID", "Function", "Malfunctioning behaviour", "Operational situation", "Hazardous event",
             "S", "E", "C", "Rating rationale", "ASIL", "Safety goal ID", "Safety goal", "Safe state", "FTTI"],
    "Requirements": ["Req ID", "Type", "Requirement", "Parent IDs", "ASIL", "Decomposed from",
                     "Independence evidence", "Allocated to", "Status"],
    "Tests": ["Test ID", "Level", "Verifies IDs", "Method", "Result", "Evidence", "Date"],
    "TARA": ["Threat ID", "Asset", "Property", "Damage scenario", "Threat scenario", "Attack path",
             "Safety", "Financial", "Operational", "Privacy",
             "Elapsed time", "Expertise", "Knowledge", "Window", "Equipment",
             "Impact", "Feasibility", "Risk", "Treatment", "Goal or claim ID", "Goal or claim"],
    "DIA": ["Work product", "Reference", "Customer role", "Supplier role", "Responsible person",
            "Exchange form", "Due", "Status"],
    "Checklist": ["No.", "Area", "Question", "Evidence an assessor will ask for", "Reference",
                  "Answer", "Evidence or justification", "Owner"],
}
IMPACT_COLUMNS = ["Safety", "Financial", "Operational", "Privacy"]
