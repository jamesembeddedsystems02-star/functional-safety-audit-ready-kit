"""Completed documents for the fictional door ECU. They match example-door-ecu.xlsx, gaps included."""

META = "Door ECU DE-2, front doors. Fictional supplier Kaveri Controls, fictional customer Northline Motors."

DOCUMENTS = {
    "example-safety-plan.docx": ("Safety plan: door ECU", ["SP-001", "C", "A. Rao", "M. Iyer, 2026-06-12", "S. Khan, 2026-06-15"], [
        ("Scope", "", [
            "This plan covers the functional safety activities of Kaveri Controls for the door ECU DE-2, front doors, from concept handover on 1 June 2026 to release for production on 15 March 2027.",
            "The highest ASIL in our scope is ASIL C, from safety goal SG-01. The customer owns the item definition, the HARA and vehicle validation.",
            "Applicable edition: ISO 26262:2018, as agreed in DIA-001. The third edition is watched by A. Rao. A change of edition needs an impact analysis and customer agreement.",
            "Development type: modification of door ECU DE-1. The CAN message set, the motor driver and the obstacle detection change. The impact analysis is IA-002."]),
        ("Roles", "", [(["Role", "Name", "Organisation", "Responsibility"], [
            ["Project manager", "S. Khan", "Kaveri Controls", "Provides time, budget and people"], ["Safety manager", "A. Rao, 60% of time", "Kaveri Controls", "Plans and tracks safety activities"],
            ["Confirmation reviewer", "M. Iyer", "Kaveri Controls, quality department", "Reviews plan and safety case. Does not report to the project manager."], ["Customer contact", "L. Berg", "Northline Motors", "Approves DIA and safety concept"]])]),
        ("Tailoring", "", [(["Activity", "Tailoring", "Justification", "Agreed with customer"], [
            ["Item definition and HARA", "Not done by us", "Owned by the customer. We review the results against our design.", "Yes, 2026-06-10"],
            ["Unit tests of diagnostics module", "Reused from DE-1", "No change in code or requirements, see IA-002", "Yes, 2026-06-10"]])]),
        ("Activities and schedule", "", [(["Activity", "Work product", "Owner", "Due", "Status"], [
            ["Agree interfaces", "DIA-001", "A. Rao", "2026-06-30", "Waiting for customer signature"], ["Specify technical safety", "TSC-001", "A. Rao", "2026-08-14", "Done"],
            ["Analyse hardware", "FMEDA-001", "R. Das", "2026-09-30", "Done"], ["Specify software safety", "SRS-001", "P. Nair", "2026-09-18", "In review"],
            ["Analyse dependencies", "DFA-003", "R. Das", "2026-10-16", "Done"], ["Verify software", "TR-104, TR-106", "P. Nair", "2026-11-27", "Open: TR-104 is missing"],
            ["Verify system", "TR-101 to TR-103", "V. Shah", "2026-12-11", "Open: T-03 failed"], ["Argue safety", "SC-001", "A. Rao", "2027-02-01", "Draft"]])]),
        ("Confirmation measures", "", [(["Measure", "Subject", "Reviewer", "Planned"], [
            ["Confirmation review", "Safety plan SP-001", "M. Iyer", "2026-06-12"], ["Confirmation review", "Safety case SC-001", "M. Iyer", "2027-02-10"],
            ["Functional safety audit", "Processes", "M. Iyer", "2026-10-20"], ["Functional safety assessment", "Door ECU DE-2", "External assessor, to be ordered", "2027-02-22"]])]),
        ("Supporting processes", "", [(["Process", "Procedure", "Tool"], [
            ["Configuration management", "PR-CM-01", "Git, baseline tags"], ["Change management", "PR-CH-01", "Issue tracker, with safety impact field"],
            ["Requirements management", "PR-RQ-01", "FUZA workbook"], ["Tool confidence", "TCR-001", "Compiler, static analysis, FUZA"]])]),
        ("Escalation", "", ["A safety anomaly is reported to A. Rao within 2 working days. If the project cannot resolve it within 10 working days, A. Rao escalates it to the head of engineering. Anomalies that affect the customer are reported to L. Berg under the DIA."]),
    ]),
    "example-safety-case.docx": ("Safety case: door ECU", ["SC-001", "0.3 draft", "A. Rao", "Not yet reviewed", "Not yet approved"], [
        ("Claim", "", ["Door ECU DE-2, baseline DE2-B07, is free from unreasonable risk due to malfunctioning behaviour of its E/E systems when used under the conditions in section 2.",
            "This claim is not yet supported. Section 5 lists what is missing."]),
        ("Scope and assumptions", "", [(["ID", "Assumption", "Owner", "Confirmed"], [
            ["AoU-01", "The body controller sends close requests with E2E protection", "Northline Motors", "2026-08-20, NM-441"], ["AoU-02", "Supply stays between 9 V and 16 V while a window moves", "Northline Motors", "2026-08-20, NM-441"],
            ["AoU-03", "The window switch is recessed or must be pulled to close", "Northline Motors", "Open"]])]),
        ("Argument for SG-01", "", [
            "Safety goal SG-01: prevent unintended closing of the window. ASIL C, safe state: window stopped, FTTI 200 ms.",
            "The goal can be violated by a corrupted close request, by a software fault that starts the motor, or by a motor driver that switches on by itself. FSR-01 is decomposed into two independent parts. TSR-01 (ASIL B) accepts a request only when CRC and counter are valid. TSR-02 (ASIL A) keeps the motor driver blocked unless a separate enable line is active.",
            "Detection takes at most 40 ms, because two message cycles of 20 ms are evaluated. The driver stops within 15 ms and the glass within a further 60 ms. The total is 115 ms, below the FTTI of 200 ms.",
            "TR-101 shows that messages with a wrong CRC, a repeated counter or a timeout do not start the motor. TR-102 shows that a stuck driver input does not move the window while the enable line is inactive. DFA-003 shows that the two parts are independent.",
            "Weakness: SSR-01, which implements the CRC check, is rated QM although its parent is ASIL B. Until this is corrected, TSR-01 is not implemented to the required ASIL and the argument for SG-01 is incomplete.",
            (["Evidence", "Document", "Version", "Result"], [["System test T-01", "TR-101", "B", "Pass"], ["Fault injection T-02", "TR-102", "A", "Pass"],
                ["Dependent failure analysis", "DFA-003", "B", "Independent"], ["Unit test T-04", "Report missing", "", "Marked pass, no evidence"], ["Vehicle validation T-05", "", "", "Open"]])]),
        ("Argument for SG-02", "", [
            "Safety goal SG-02: limit closing force when an obstacle is present. ASIL A, safe state: window reversed, FTTI 100 ms.",
            "The software compares motor load with a learned reference every 5 ms and reverses the motor when the limit is exceeded. The limit of 100 N is taken from the reversal requirement in FMVSS 118 (49 CFR 571.118, S5).",
            "The argument fails today. In T-03 the force reached 118 N with a 10 mm rod at -20 degrees C. The likely cause is a reference curve that does not follow the stiffer door seal. Change request CR-058 adds a temperature correction.",
            (["Evidence", "Document", "Version", "Result"], [["System test T-03", "TR-103", "A", "Fail, CR-058"], ["Unit test of SSR-02", "", "", "Not specified yet"]])]),
        ("Open points", "", [(["ID", "Open point", "Risk", "Decision", "Due"], [
            ["OP-01", "HAZ-03, window opens while driving, has no safety goal", "ASIL A hazard not covered", "Ask customer, L. Berg", "2027-01-08"], ["OP-02", "SSR-01 rated QM", "SG-01 argument incomplete", "Raise to ASIL B, repeat verification", "2027-01-15"],
            ["OP-03", "T-03 failed at -20 degrees C", "SG-02 violated", "CR-058", "2027-01-22"], ["OP-04", "SSR-02 has no test", "SG-02 not verified", "Specify unit test", "2027-01-15"],
            ["OP-05", "Report for T-04 missing", "No evidence for SSR-01", "Repeat and archive", "2027-01-15"], ["OP-06", "AoU-03 not confirmed", "Unintended operation by a child", "Ask customer", "2027-01-08"]])]),
        ("Conclusion", "", ["A. Rao, safety manager, does not recommend release for production. Prototype vehicles may be driven by trained staff with the window lift fuse removed. The decision is reviewed when OP-01 to OP-06 are closed."]),
    ]),
    "example-dependent-failure-analysis.docx": ("Dependent failure analysis: window request monitor and enable line", ["DFA-003", "B", "R. Das", "P. Nair, 2026-10-14", "A. Rao, 2026-10-16"], [
        ("Purpose", "", ["FSR-01 (ASIL C) is decomposed into TSR-01 (ASIL B) and TSR-02 (ASIL A). This analysis shows whether the two elements are sufficiently independent for that decomposition."]),
        ("Elements", "", [(["Element", "ASIL", "Function", "Implemented in"], [
            ["Request monitor", "ASIL B(C)", "Accepts a close request only with valid E2E protection", "Software on the microcontroller"], ["Enable line", "ASIL A(C)", "Blocks the motor driver unless enabled", "Discrete logic, driven by the switch input"]])]),
        ("Common causes and cascading failures", "", [(["Coupling factor", "Possible dependent failure", "Measure", "Evidence"], [
            ["Shared power supply", "Over-voltage damages microcontroller and logic", "Clamp at 20 V. Driver input is pulled low when the logic supply is lost.", "TR-102, case 4"], ["Shared clock", "Not applicable. The enable logic has no clock.", "None", "Schematic SCH-02, sheet 5"],
            ["Shared memory", "Not applicable. The enable logic has no memory.", "None", "Schematic SCH-02, sheet 5"], ["Shared communication", "Corrupted request reaches both", "The enable line uses the wired switch, not CAN", "TSC-001, section 4"],
            ["Same design", "Same systematic fault in both", "One element is software, the other is hardware", "TSC-001, section 4"], ["Same team", "Same wrong assumption about switch logic", "Hardware reviewed by a second engineer", "Review RV-031"],
            ["Environment", "Water bridges the driver input and the enable input", "Coating, and 3 mm distance between the nets", "Layout review RV-034"]])]),
        ("Conclusion", "", ["The request monitor and the enable line are sufficiently independent for the decomposition of FSR-01. One condition applies: remote closing by key bypasses the wired switch and is not covered. It must stay disabled, or this analysis must be repeated."]),
    ]),
}
