# Changelog

## 0.4.0

- New folder `ecu-functional-safety` with guidelines and concept-phase examples for a battery management system and an ADAS front ECU: item definition, functional safety concept, workbook and gap report
- Clearer README introduction

## 0.3.0

Checks that could have given a false clean result are closed:

- A sheet without entries is now reported
- A checklist answer such as "yes" or "Done" is now an error, not ignored
- A formula without a stored result stops the check, so rows cannot be skipped
- One ID used for a goal and a requirement is an error
- Two different texts for one goal ID give a warning
- IDs typed as numbers link correctly

Also:

- The report shows the FUZA version and the SHA-256 of the workbook
- The report cannot overwrite the workbook
- Large and densely linked projects finish quickly
- `--version`
- Fault test for every rule, coverage limit in CI, validation report, security and contribution notes

## 0.2.1

- Checklist question 10 and a safety plan entry on the applicable edition of each standard
- Status of the coming editions of ISO 26262 and ISO/SAE 21434
- More clause references and rating values compared with public sources, see docs/REFERENCES.md
- Repository link follows the new name

## 0.2.0

- The checker reads the TARA rating tables from the workbook, so changed ratings give the same result in Excel and in the report
- New templates: cybersecurity case, dependent failure analysis, tool confidence
- Completed example documents for the door ECU: safety plan, safety case, dependent failure analysis
- `--json` output
- Documentation: architecture, rules, references, plan
- The example obstacle requirement now uses the 100 N limit from FMVSS 118

## 0.1.0

First release: project workbook, three Word templates, example project and gap checker.
