# Validation of the checker

This page is input for your tool confidence evaluation. It is not a qualification report. The tests were written by the same author as the checker, and nobody independent has reviewed them yet.

## Use case

FUZA reads a kit workbook and lists missing links, missing evidence and contradictions. It does not change the workbook and does not create product code.

## Possible tool errors

| Error | Effect | Protection |
|---|---|---|
| A gap is not reported | A missing test or requirement stays hidden | One fault test for each rule. Manual sample check by the user. |
| A row or sheet is skipped | False clean result | Empty sheets are reported. Missing columns, damaged files and formulas without a result stop the check with exit code 2. |
| Wrong ASIL or risk | Wrong finding | The workbook formula and the checker agree for all 80 combinations of S0 to S3, E0 to E4 and C0 to C3 (manual comparison, version 0.1.0). The TARA tables come from the workbook. |
| Result belongs to another file version | Wrong evidence in the safety case | The HTML report shows the SHA-256 of the workbook and the FUZA version |
| A gap is reported by mistake | Extra work, no safety effect | A complete project must give no findings |

A missed gap can hide a fault, so expect tool impact TI2. The error detection level depends on your process. If a person also checks a sample of links by hand, record that in the evaluation.

## Tests

Run `pytest --cov=fuza --cov-branch`. The tests run on Windows and Linux with Python 3.10 and 3.13 for every change, and fail below 95% coverage.

| Test | Purpose |
|---|---|
| `test_rule_finds_its_fault` | A clean project with one fault, for each rule in [RULES.md](RULES.md) |
| `test_clean_project_has_no_findings` | No false findings |
| `test_example_reports_exactly_the_seeded_gaps` | Complete run on the door ECU workbook |
| `test_loops_match_a_simple_search` | Loop detection compared with brute force on 300 random graphs |
| `test_truncated_workbooks_never_look_clean` | Damaged files |
| `test_large_and_dense_projects_finish` | 3,000 linked requirements |

## Known limits

- It cannot tell whether a requirement, rationale or test is good. It only sees that one exists.
- It does not open the evidence documents. A wrong document number is not found.
- IDs are case-sensitive and cannot contain spaces.
- Rows with an ID starting `EX-` are skipped.
- The trace list in the HTML report stops after 5,000 paths. The gap list is always complete.

## Before you use it as evidence

1. Pin one version and record it.
2. Run the example and compare the result with `kit/example-gap-report.html`.
3. Put known gaps into a copy of your own workbook and check that they are found.
4. Check a sample of links by hand and keep the record.
