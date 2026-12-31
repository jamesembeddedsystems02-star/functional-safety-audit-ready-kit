"""Text of the Word templates: (heading, guidance, [paragraph or (header, rows)])."""

ROLES = (["Role", "Name", "Organisation", "Responsibility"], [
    ["Project manager", "[name]", "[company]", "Provides time, budget and people"],
    ["Safety manager", "[name]", "[company]", "Plans and tracks safety activities"],
    ["Confirmation reviewer", "[name]", "[company or third party]", "Independent review of key work products"],
])

DOCUMENTS = {
    "safety-plan.docx": ("Safety plan", [
        ("Scope", "State what you develop and what you do not. An assessor reads this first.", [
            "This plan covers the functional safety activities of [company] for [item or element], variant [variant], from [start milestone] to [release milestone].",
            "The highest ASIL allocated to our scope is ASIL [A, B, C or D]. The customer is responsible for [HARA, safety goals, vehicle validation].",
            "Development type: [new development / modification / reuse / safety element out of context]."]),
        ("Roles", "Name people, not departments. Show that the reviewer does not report to the project manager where the ASIL requires it.", [ROLES]),
        ("Tailoring", "List each activity you leave out or change, with the reason. An empty table means nothing is tailored.", [
            (["Activity", "Tailoring", "Justification", "Agreed with customer"], [["[activity]", "[omitted, reduced or moved]", "[reason]", "[yes, date]"]])]),
        ("Activities and schedule", "Match the milestones to the project plan. Update the status before every review.", [
            (["Activity", "Work product", "Owner", "Due", "Status"], [
                ["Agree interfaces", "DIA", "[name]", "[date]", "[open]"],
                ["Specify technical safety", "Technical safety concept", "[name]", "[date]", "[open]"],
                ["Analyse hardware", "FMEDA", "[name]", "[date]", "[open]"],
                ["Specify software safety", "Software safety requirements", "[name]", "[date]", "[open]"],
                ["Analyse dependencies", "Dependent failure analysis", "[name]", "[date]", "[open]"],
                ["Verify software", "Unit, integration and embedded test reports", "[name]", "[date]", "[open]"],
                ["Verify system", "System integration report", "[name]", "[date]", "[open]"],
                ["Argue safety", "Safety case", "[name]", "[date]", "[open]"]])]),
        ("Confirmation measures", "Set the independence of each reviewer from the ASIL, using the table in ISO 26262-2.", [
            (["Measure", "Subject", "Independence", "Reviewer", "Planned"], [
                ["Confirmation review", "Safety plan", "[level]", "[name]", "[date]"],
                ["Confirmation review", "Safety case", "[level]", "[name]", "[date]"],
                ["Functional safety audit", "Processes", "[level]", "[name]", "[date]"],
                ["Functional safety assessment", "Item or element", "[level]", "[name]", "[date]"]])]),
        ("Supporting processes", "Refer to your existing procedures. Do not copy them here.", [
            (["Process", "Procedure", "Tool"], [
                ["Configuration management", "[document ID]", "[tool]"], ["Change management", "[document ID]", "[tool]"],
                ["Requirements management", "[document ID]", "[tool]"], ["Problem resolution", "[document ID]", "[tool]"],
                ["Tool confidence", "[document ID]", "[tool list]"]])]),
        ("Escalation", "", ["A safety anomaly is reported to the safety manager within [2] working days. If it cannot be resolved in the project, the safety manager escalates it to [name, role]. Anomalies that affect the customer are reported under the DIA."]),
    ]),
    "safety-case.docx": ("Safety case", [
        ("Claim", "One sentence that the rest of the document has to prove.", [
            "[Item or element], version [baseline], is free from unreasonable risk due to malfunctioning behaviour of its E/E systems when used under the conditions in section 2."]),
        ("Scope and assumptions", "List every condition the customer must meet. A missing assumption is a common assessment finding.", [
            (["ID", "Assumption", "Owner", "Confirmed"], [["AoU-01", "[The vehicle provides a valid supply between x and y volts]", "[customer]", "[date, reference]"]])]),
        ("Argument for each safety goal", "Repeat this block for each goal. Explain why the evidence is enough. A list of documents is not an argument.", [
            "Safety goal [SG-01]: [text], ASIL [level], safe state [state], FTTI [time].",
            "The goal can be violated by [main causes from the safety analysis]. Each cause is handled by [safety mechanism], which detects the fault within [time] and brings the system to the safe state within [time]. The total of [time] is below the FTTI.",
            "The mechanism is effective because [test or analysis result]. Remaining weaknesses are [weakness], accepted because [reason].",
            (["Evidence", "Document", "Version", "Result"], [
                ["Requirements traceability", "[fuza gap report]", "[version]", "[errors: 0]"],
                ["Safety analysis", "[FMEA, FTA or FMEDA]", "[version]", "[result]"],
                ["Fault injection", "[test report]", "[version]", "[result]"],
                ["Validation", "[validation report]", "[version]", "[result]"]])]),
        ("Hardware metrics", "Delete this section if hardware is outside your scope.", [
            (["Metric", "Target", "Achieved", "Source"], [["Single-point fault metric", "[%]", "[%]", "[FMEDA]"], ["Latent fault metric", "[%]", "[%]", "[FMEDA]"], ["PMHF", "[per hour]", "[per hour]", "[FMEDA]"]])]),
        ("Process evidence", "", [
            (["Topic", "Evidence", "Result"], [["Confirmation reviews", "[report IDs]", "[open points: 0]"], ["Safety audit", "[report ID]", "[result]"],
                ["Tool confidence", "[report ID]", "[result]"], ["Configuration baseline", "[baseline ID]", "[frozen on date]"]])]),
        ("Open points", "Be honest here. An assessor who finds an unlisted gap will doubt the rest.", [
            (["ID", "Open point", "Risk", "Decision", "Due"], [["[ID]", "[description]", "[effect on safety]", "[accepted by, reason]", "[date]"]])]),
        ("Conclusion", "", ["Based on the argument and evidence above, [name, role] [recommends / recommends with conditions / does not recommend] release for [production / prototype use]. Conditions: [list]."]),
    ]),
    "cybersecurity-plan.docx": ("Cybersecurity plan", [
        ("Scope", "Say whether the item is cybersecurity relevant and why.", [
            "This plan covers the cybersecurity activities of [company] for [item or component]. It is cybersecurity relevant because [it has external connectivity / it processes safety-related commands / it stores personal data].",
            "Interfaces in scope: [CAN, Ethernet, diagnostics, debug, wireless]."]),
        ("Roles and interfaces", "Use the DIA sheet of the kit workbook for the full split with the customer.", [
            (["Role", "Name", "Organisation", "Responsibility"], [
                ["Cybersecurity manager", "[name]", "[company]", "Plans and tracks cybersecurity activities"],
                ["Safety manager", "[name]", "[company]", "Exchanges results between HARA and TARA"],
                ["Customer contact", "[name]", "[customer]", "Receives vulnerability reports"]])]),
        ("Activities and schedule", "", [
            (["Activity", "Work product", "Owner", "Due", "Status"], [
                ["Analyse threats and risks", "TARA", "[name]", "[date]", "[open]"],
                ["Set goals and concept", "Cybersecurity goals, claims, concept", "[name]", "[date]", "[open]"],
                ["Specify and design", "Cybersecurity requirements, architecture", "[name]", "[date]", "[open]"],
                ["Verify", "Functional, fuzz and penetration test reports", "[name]", "[date]", "[open]"],
                ["Control production", "Production control plan", "[name]", "[date]", "[open]"],
                ["Argue cybersecurity", "Cybersecurity case", "[name]", "[date]", "[open]"]])]),
        ("Reused and off-the-shelf components", "Include open source software. Link each row to the SBOM.", [
            (["Component", "Version", "Source", "Known vulnerabilities", "Decision"], [["[component]", "[version]", "[supplier or project]", "[none, or IDs]", "[use, patch or replace]"]])]),
        ("Tailoring", "", [(["Activity", "Tailoring", "Justification"], [["[activity]", "[change]", "[reason]"]])]),
        ("After release", "Cybersecurity work continues until end of support. State who pays for it and for how long.", [
            "Vulnerability information is monitored from [sources] every [interval] by [name]. Relevant events are triaged within [time]. Incidents are reported to the customer within [time agreed in the DIA].",
            "Cybersecurity support ends on [date or condition]. The customer is told [period] in advance."]),
    ]),
}
