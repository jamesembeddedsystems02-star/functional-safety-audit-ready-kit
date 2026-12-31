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
            "Applicable editions: ISO 26262:[2018] and ISO/SAE 21434:[2021], as agreed in [contract or DIA]. A change of edition is handled by [impact analysis, owner].",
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
    "cybersecurity-case.docx": ("Cybersecurity case", [
        ("Claim", "One sentence that the rest of the document has to prove.", [
            "The cybersecurity risks of [item or component], version [baseline], are treated to the level agreed with [customer], when it is used under the conditions in section 2."]),
        ("Scope and assumptions", "List what the vehicle or customer must provide.", [
            (["ID", "Assumption", "Owner", "Confirmed"], [["CA-01", "[The gateway blocks diagnostic requests while driving]", "[customer]", "[date, reference]"]])]),
        ("Argument for each cybersecurity goal", "Repeat this block for each goal in the TARA.", [
            "Cybersecurity goal [CSG-01]: [text]. It treats threat [TH-01], initial risk [value].",
            "The attack path is [path]. It is blocked by [control], implemented by [requirement IDs]. The control is effective because [test or analysis result]. The remaining risk is [value], accepted because [reason].",
            (["Evidence", "Document", "Version", "Result"], [
                ["TARA", "[document ID]", "[version]", "[open risks: 0]"], ["Functional tests", "[report ID]", "[version]", "[result]"],
                ["Fuzz and penetration tests", "[report ID]", "[version]", "[findings and closure]"], ["Vulnerability scan", "[report ID]", "[version]", "[result]"]])]),
        ("Claims for retained or shared risk", "Each claim needs an owner who monitors it after release.", [
            (["Claim ID", "Threat", "Claim", "Monitored by"], [["[ID]", "[threat ID]", "[why the risk is acceptable]", "[name]"]])]),
        ("Requirements after development", "Controls that production and operations must keep in place.", [
            (["Topic", "Requirement", "Handed over to"], [["Keys", "[how keys are created and installed]", "[production, date]"],
                ["Debug access", "[locked before shipping, how it is verified]", "[production, date]"], ["Updates", "[how a fix reaches vehicles]", "[customer, date]"]])]),
        ("Open points", "", [(["ID", "Open point", "Risk", "Decision", "Due"], [["[ID]", "[description]", "[value]", "[accepted by, reason]", "[date]"]])]),
        ("Conclusion", "", ["Based on the argument above, [name, role] [recommends / recommends with conditions / does not recommend] release for post-development. Conditions: [list]."]),
    ]),
    "dependent-failure-analysis.docx": ("Dependent failure analysis", [
        ("Purpose", "Needed for ASIL decomposition, for mixed ASILs on one ECU, and for safety mechanisms that must not fail with the function they monitor.", [
            "This analysis shows whether [element A] and [element B] are sufficiently independent for [decomposition of requirement ID / freedom from interference / effectiveness of mechanism]."]),
        ("Elements", "", [(["Element", "ASIL", "Function", "Implemented in"], [["[A]", "[ASIL]", "[function]", "[hardware or software part]"], ["[B]", "[ASIL]", "[function]", "[hardware or software part]"]])]),
        ("Common causes and cascading failures", "Go through every row. Write why a row does not apply. Do not leave it empty.", [
            (["Coupling factor", "Possible dependent failure", "Measure", "Evidence"], [
                ["Shared power supply", "[over-voltage damages both]", "[separate monitoring]", "[ID]"], ["Shared clock", "[drift is not seen by either]", "[external watchdog]", "[ID]"],
                ["Shared memory", "[A overwrites data of B]", "[MPU partitions]", "[ID]"], ["Shared processor time", "[A blocks B]", "[timing protection]", "[ID]"],
                ["Shared communication", "[same corrupted message]", "[E2E protection]", "[ID]"], ["Same design or code", "[same systematic fault]", "[diverse design]", "[ID]"],
                ["Same tools or team", "[same tool error in both]", "[tool confidence, independent review]", "[ID]"], ["Environment", "[heat, water or EMC affects both]", "[physical separation]", "[ID]"]])]),
        ("Conclusion", "", ["[Element A] and [element B] [are / are not] sufficiently independent for the purpose in section 1. Open measures: [list, owner, date]."]),
    ]),
    "tool-confidence.docx": ("Software tool confidence", [
        ("Scope", "Cover every tool whose error could introduce or hide a fault: compiler, code generator, static analysis, test and requirements tools. Include fuza if its report is used as evidence.", [
            "This document evaluates the software tools used for [item or element] up to ASIL [level]."]),
        ("Tool list", "", [(["Tool", "Version", "Use case", "Configuration"], [["[compiler]", "[version]", "[generate object code]", "[options, document ID]"], ["fuza", "[version]", "[find traceability gaps]", "[workbook ID]"]])]),
        ("Classification", "TI1: a tool error cannot introduce or hide a fault. TI2: it can. TD1 to TD3: high, medium or low confidence that the error is found. TI1 or TD1 gives TCL1, TI2 with TD2 gives TCL2, TI2 with TD3 gives TCL3.", [
            (["Tool", "Possible error", "TI", "TD and reason", "TCL"], [["[compiler]", "[wrong object code]", "[TI2]", "[TD, reason]", "[TCL]"], ["fuza", "[gap is not reported]", "[TI2]", "[TD, manual sample check]", "[TCL]"]])]),
        ("Qualification", "Only for tools rated TCL2 or TCL3. Choose the method for your ASIL from ISO 26262-8.", [
            (["Tool", "Method", "Evidence", "Restrictions"], [["[tool]", "[confidence from use / process evaluation / validation / developed to a safety standard]", "[document ID]", "[allowed options and versions]"]])]),
        ("Conclusion", "", ["The listed tools are suitable for use up to ASIL [level] within the restrictions above. A new version or new use case needs a new evaluation."]),
    ]),
}
