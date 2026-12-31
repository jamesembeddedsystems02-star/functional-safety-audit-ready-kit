# FUZA

An open source starter kit for ISO 26262 (functional safety) and ISO/SAE 21434 (cybersecurity) projects, made for small automotive suppliers.

It has three parts:

- **A project workbook** (Excel) for HARA, requirements, tests, TARA, the development interface agreement (DIA) and a 42-question audit checklist
- **Word templates** for the safety plan, safety case and cybersecurity plan
- **A checker** (Python) that reads the workbook and lists the gaps an assessor would find

## Try it

You need Python 3.10 or later.

```
git clone https://github.com/jamesembeddedsystems02-star/functional-safetey-audit-ready-kit
cd functional-safetey-audit-ready-kit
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

The exit code is 0 when there are no errors, 1 when there are errors and 2 when the file cannot be read, so the check can run in CI. Add `--strict` to fail on warnings too.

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
- The checker itself is not a qualified tool. Evaluate tool confidence before you rely on it as evidence.
- The TARA ratings on the Scales sheet are defaults. If you change them, change `src/fuza/scales.py` too.
- The kit contains no text from the standards. Clause references point to ISO 26262:2018 and ISO/SAE 21434:2021. Check them against your own licensed copy.

## Development

```
pip install -e ".[test]"
pytest
python -m fuza.build kit    # rebuild the workbook and templates
```

Excel calculates the grey cells when it opens a rebuilt workbook.

Found a missing check or a wrong reference? Please open an issue.

## Licence

Apache License 2.0. See [LICENSE](LICENSE). You may use the templates in commercial projects.
