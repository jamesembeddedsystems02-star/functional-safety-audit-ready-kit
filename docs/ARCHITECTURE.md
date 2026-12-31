# Architecture

FUZA keeps the project data in one Excel workbook, because small suppliers already work in Excel and can share it with a customer. A small command line tool reads that workbook and reports gaps. Nothing is stored anywhere else.

```mermaid
flowchart LR
  subgraph Build["Build (maintainer)"]
    C[content.py, documents.py] --> B[build.py]
    S[schema.py, scales.py] --> B
  end
  B --> W[Workbook]
  B --> D[Word templates]
  subgraph Check["Check (user)"]
    W --> R[read]
    R --> K[check]
    R --> T[trace]
    K --> O[Terminal, HTML, JSON]
    T --> O
  end
```

## Modules

| Module | Responsibility |
|---|---|
| `schema.py` | Sheet names and columns. The builder and the checker both use it. |
| `scales.py` | ASIL calculation and the TARA rating tables |
| `checks.py` | Reads the workbook, applies the rules, builds the trace |
| `report.py` | HTML report |
| `cli.py` | Command line and exit codes |
| `build.py` | Writes the workbook and Word files |
| `content.py`, `documents.py`, `example_documents.py`, `ecu_examples.py` | Text of the checklist, templates and examples |

## Traceability model

```mermaid
flowchart LR
  H[Hazard] --> SG[Safety goal] --> F[FSR] --> TS[TSR] --> L[SSR or HSR]
  TH[Threat] --> CG[Cybersecurity goal] --> CS[CSR]
  T1[Tests] -. verify .-> F & TS & L & CS
  T2[Validation] -. validates .-> SG & CG
```

## Decisions

1. **The checker calculates ASIL and risk itself.** It does not trust the results stored in the workbook, which may be stale or overwritten. For the TARA it uses the tables on the Scales sheet.
2. **A finding is plain data** (severity, rule, sheet, row, item, message). Every output uses the same list.
3. **A file that cannot be read is not a clean file.** A missing sheet, column or rating table stops the check with exit code 2.
4. **Two dependencies at most.** The checker needs `openpyxl`. Only the builder needs `python-docx`.
5. **No network access.** Safety and security data stays on the user's computer.

## Adding a check

Add the rule in `checks.py`, a line in `docs/RULES.md` and a test. A test fails if a rule is not documented.
