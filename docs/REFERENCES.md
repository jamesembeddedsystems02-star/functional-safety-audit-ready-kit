# References

The kit does not copy text from the standards. Buy the current editions before you use it on a product.

## Standards

| Standard | Used for |
|---|---|
| [ISO 26262-2:2018](https://www.iso.org/standard/68384.html), management | Safety plan, safety case, confirmation measures |
| [ISO 26262-3:2018](https://www.iso.org/standard/68385.html), concept | HARA sheet |
| ISO 26262-4:2018, system | Technical safety, integration, validation |
| ISO 26262-5:2018, hardware | Metrics |
| [ISO 26262-6:2018](https://www.iso.org/standard/68388.html), software | Software checklist questions |
| [ISO 26262-8:2018](https://www.iso.org/standard/68390.html), supporting processes | DIA, requirements, tool confidence |
| [ISO 26262-9:2018](https://standards.iteh.ai/catalog/standards/iso/2ac3ad99-7439-4817-a402-74543eb2965b/iso-26262-9-2018), ASIL-oriented analyses | Decomposition, dependent failures |
| [ISO/SAE 21434:2021](https://standards.iteh.ai/catalog/standards/iso/d11cbd42-b16a-49b0-8cd4-df3296059a5e/iso-sae-21434-2021), cybersecurity | TARA, cybersecurity plan and case |

## Editions and what is coming

Checked on 31 December 2026. The kit follows the published editions. Do not use a draft for a product unless your customer agrees in writing.

| Standard | Published edition | Next |
|---|---|---|
| ISO 26262 | Second edition, December 2018 | Third edition is a draft (DIS). ISO marks the 2018 parts "to be revised" and [expects the drafts to replace them](https://www.iso.org/standard/68390.html). The draft ballot is [reported](https://www.vwaycorp.com/en/resource-center/iso-26262-3rd-edition-dis-stpa-safety-analysis-visualpro) to run from 14 October 2026 to 6 January 2027, and text and clause numbers can still change. |
| ISO/SAE 21434 | First edition, August 2021 | [Second edition is registered as a project](https://www.iso.org/standard/95437.html), stage 20.00. No draft for ballot yet. |
| ISO/SAE TR 8477, cybersecurity verification and validation | [Reported as published](https://genorma.com/en/standards/iso-sae-tr-8477-2026) on 6 November 2026 | Guidance for the cybersecurity test questions in the checklist |
| ISO/SAE PAS 8475, assurance levels and targeted attack feasibility | Not published | [Draft in the approval phase](https://www.iso.org/standard/83187.html) |

### If your project will meet the third edition

1. Agree the edition in the contract or DIA (checklist question 10).
2. Keep the clause references in one place, the Reference column of the workbook, so they can be changed later.
3. Do an impact analysis when the new edition is published. Do not renumber from a draft.

## Regulations

| Regulation | Why it matters |
|---|---|
| [UN Regulation No. 155](https://eur-lex.europa.eu/eli/reg/2025/5/oj/eng) | Cybersecurity type approval. Vehicle manufacturers need it and pass requirements to suppliers. Annex 5 lists threats that help with a TARA. |
| [UN Regulation No. 156](https://www.vehicle-certification-agency.gov.uk/connected-and-automated-vehicles/cyber-security-and-software-updating/) | Software updates |
| [FMVSS 118, 49 CFR 571.118](https://codes.findlaw.com/cfr/title-49-transportation/cfr-sect-49-571-118/) | Source of the 100 N reversal limit in the door ECU example |

## Technical sources

- [AUTOSAR E2E Protocol Specification, R24-11](https://autosar.org/fileadmin/standards/R24-11/FO/AUTOSAR_FO_PRS_E2EProtocol.pdf): CRC, counter and data ID, used in the example
- [Automotive Hardware Attacks: An Architect's Guide to TARA](https://arxiv.org/pdf/2610.09697): reproduces the attack potential example values
- [Automating Function-Level TARA](https://arxiv.org/pdf/2504.18083): describes the five risk levels

## What was compared with public sources

Public tables of contents and papers were used on 31 December 2026. They show clause numbers and titles, not the requirements.

| Item | Compared |
|---|---|
| ISO 26262-2 clauses 5 and 6 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423923/toc-3032787/download) |
| ISO 26262-3 clauses 5 to 7 | Yes, [contents](https://standards.iteh.ai/catalog/standards/iso/311ece00-9696-4eb1-bd1a-aec2b4219d47/iso-26262-3-2018) |
| ISO 26262-5 clauses 8 and 9 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423956/toc-3032790/download) |
| ISO 26262-6 clauses 5 to 11 | Yes, [contents](https://standards.iteh.ai/catalog/standards/iso/f041e63d-1a8b-4c7e-8538-60b3df3b7bce/iso-26262-6-2018) and ISO abstract |
| ISO 26262-8 clauses 5 to 12 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423989/toc-3032793/download) |
| ISO 26262-9 clauses 5 to 7 | Yes, contents linked above |
| ISO/SAE 21434 clauses 5 to 13 and 15 | Yes, public previews, [overview](https://www.lhpes.com/blog/what-are-the-automotive-cybersecurity-processes) and [Eclipse S-CORE](https://eclipse-score.github.io/score/pr-867/process/standards/isosae21434/isosae21434.html) |
| Attack potential points and feasibility limits | Yes, paper linked above |
| Risk table | Yes, all 16 values, [paper](https://arxiv.org/pdf/2610.40944) |
| ISO 26262-4 clauses 6 to 8 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423945/toc-3032789/download) |
| ISO 26262-7 clause 5 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423978/toc-3032792/download) |
| Decomposition pairs and the 0 to 4 count | Yes, [thesis](https://arxiv.org/pdf/2001.02496) and [paper](https://hull-repository.worktribe.com/OutputFile/411143) |
| Tool confidence levels | Yes, [Synopsys white paper](https://www.synopsys.com/content/dam/synopsys/solutions/documents/automotive-tool-confidence-iso-26262-wp.pdf) |
| ASIL table | Rule yes, [paper](https://arxiv.org/pdf/1804.04349): it uses the sum S + E + C when none is zero. Single results compared with public examples, not the whole table |

"Yes" means that the clause number matches its topic. It does not mean that a checklist question covers everything the clause requires.
