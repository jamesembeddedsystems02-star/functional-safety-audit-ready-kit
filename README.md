# FUZA: ISO 26262 and ISO/SAE 21434 audit-ready kit

Free, open source templates and a Python checker for automotive **functional safety (ISO 26262)** and **cybersecurity (ISO/SAE 21434)**. It covers HARA, ASIL, TARA, safety goals, requirements traceability, DIA, safety plan and safety case, with worked examples for a **BMS**, an **ADAS** ECU and a door ECU. It is made for small automotive suppliers who prepare for an audit or assessment.

It has five parts:

- **A project workbook** (Excel) for HARA, requirements, tests, TARA, the development interface agreement (DIA) and a 43-question audit checklist
- **Six Word templates**: safety plan, safety case, cybersecurity plan, cybersecurity case, dependent failure analysis and tool confidence
- **A worked example**: a fictional door ECU with a completed workbook, safety plan, safety case and dependent failure analysis
- **A checker** (Python) that reads the workbook and lists the gaps an assessor would find
- **[Guidelines by ECU](ecu-functional-safety/README.md)**: typical hazards, design rules, test ideas and concept documents for BMS and ADAS

## Try it

You need Python 3.10 or later.

```
git clone https://github.com/jamesembeddedsystems02-star/functional-safety-audit-ready-kit
cd functional-safety-audit-ready-kit
pip install .
fuza kit/example-door-ecu.xlsx --report gaps.html
```

The example is a fictional door ECU with gaps left in on purpose. The output looks like this:

```
ERROR   Requirements!8 SSR-01: ASIL QM is lower than parent TSR-01 (ASIL B) and no decomposition is recorded [asil-lowered]
ERROR   Requirements!9 SSR-02: no verification covers this requirement [requirement-without-test]
ERROR   TARA!6 TH-03: risk 3 has no treatment decision [risk-without-treatment]
```

`gaps.html` holds the same list and a traceability matrix from each goal to its tests.

## Use it on your project

1. Copy `kit/fuza-kit.xlsx` and fill in the white cells. Grey cells are calculated.
2. Fill in the Word templates in `kit/`.
3. Run `fuza your-file.xlsx --report gaps.html` before each review.

The exit code is 0 when there are no errors, 1 when there are errors and 2 when the file cannot be read, so the check can run in CI. Add `--strict` to fail on warnings too, or `--json findings.json` to pass the result to another tool.

Everything runs on your computer. The checker sends nothing over the network.

## What it checks

| Area | Examples |
|---|---|
| HARA | Missing ratings or rationale, hazards without a safety goal |
| Requirements | Broken or circular links, lowered ASIL, invalid decomposition, missing tests |
| Tests | Failed or open tests, a pass with no report |
| TARA | Unrated threats, risks without treatment, retained risks without a claim |
| DIA | Work products with no single responsible party |
| Checklist | Answers without evidence, open questions |

## Limits

- It checks links and completeness. It does not judge technical content.
- It does not certify compliance or replace a confirmation review, audit or assessment.
- The checker is tested, but it is not a qualified tool. Use [docs/VALIDATION.md](docs/VALIDATION.md) and the tool confidence template for your own evaluation before you rely on it as evidence.
- The kit has not been used on a real customer project yet.
- The TARA ratings on the Scales sheet are defaults. You can change the numbers there. The workbook and the checker both use them.
- The kit follows the published editions, ISO 26262:2018 and ISO/SAE 21434:2021. New editions of both are in preparation. See [Editions](docs/REFERENCES.md#editions-and-what-is-coming).
- The kit contains no text from the standards. Check the clause references against your own licensed copy. [docs/REFERENCES.md](docs/REFERENCES.md) says which ones were compared with public sources.

## Documentation

- [Architecture](docs/ARCHITECTURE.md): parts, data flow and design decisions
- [Rules](docs/RULES.md): every check and its severity
- [Validation](docs/VALIDATION.md): how the checker is tested, and its known limits
- [References](docs/REFERENCES.md): standards, regulations and public sources
- [Plan](docs/PLAN.md): approach, status and next steps

## Development

```
pip install -e ".[test]"
pytest
python -m fuza.build    # rebuild the workbooks and Word files
```

Excel calculates the grey cells when it opens a rebuilt workbook.

See [CONTRIBUTING.md](CONTRIBUTING.md) to report a wrong reference or add a check, and [SECURITY.md](SECURITY.md) for security problems.

## Licence

Apache License 2.0. See [LICENSE](LICENSE). You may use the templates in commercial projects.
