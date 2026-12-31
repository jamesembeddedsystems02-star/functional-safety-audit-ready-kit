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

ISO lists the 2018 edition of ISO 26262 as due for revision. Check for a new edition.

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
| ISO 26262-3 clauses 5 and 6 | Yes, [contents](https://standards.iteh.ai/catalog/standards/iso/311ece00-9696-4eb1-bd1a-aec2b4219d47/iso-26262-3-2018) |
| ISO 26262-5 clauses 8 and 9 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423956/toc-3032790/download) |
| ISO 26262-6 clauses 5 to 11 | Yes, [contents](https://standards.iteh.ai/catalog/standards/iso/f041e63d-1a8b-4c7e-8538-60b3df3b7bce/iso-26262-6-2018) and ISO abstract |
| ISO 26262-8 clauses 5 to 12 | Yes, [contents](https://www.din.de/de/mitwirken/normenausschuesse/naautomobil/veroeffentlichungen/wdc-beuth:din21:300423989/toc-3032793/download) |
| ISO 26262-9 clauses 5 to 7 | Yes, contents linked above |
| ISO/SAE 21434 clauses 5 to 11, 13 and 15 | Yes, public previews and [overview](https://www.lhpes.com/blog/what-are-the-automotive-cybersecurity-processes) |
| Attack potential points and feasibility limits | Yes, paper linked above |
| Risk table | Partly: three of 16 cells |
| ISO 26262-3 clause 7, ISO 26262-4 and ISO 26262-7 clauses, ISO/SAE 21434 clause 12 | No |
| ASIL table, decomposition rule and tool confidence levels | No |

"Yes" means that the clause number matches its topic. It does not mean that a checklist question covers everything the clause requires.
