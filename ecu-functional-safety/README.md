# Functional safety by ECU

Every ECU has different hazards, so every ECU needs its own HARA, safety goals and safety concept. The process, the documents and the traceability stay the same. These folders show what that looks like.

| ECU | Main hazards | Highest ASIL in the example | Folder |
|---|---|---|---|
| Battery management system | Fire, toxic gas, electric shock, loss of drive power | D | [bms](bms/README.md) |
| ADAS front ECU | Unintended braking, wrong steering, silent loss of function | D | [adas](adas/README.md) |
| Door ECU | Trapped child, hand injury | C | [kit](../kit), files starting `example-` |

Each folder has:

- **README**: guideline with typical hazards, design rules, test ideas and public references
- **Item definition** and **functional safety concept** (Word)
- **Workbook** (Excel): HARA, requirements, planned tests, TARA and DIA
- **Gap report** (HTML): output of the checker

The BMS and ADAS examples show the concept phase. They have no errors, but their tests and the checklist are open. The door ECU shows a later phase with deliberate errors.

## How to start with your own ECU

1. Read the guideline of the closest ECU.
2. Write your item definition first. Boundary and assumptions decide everything after it.
3. Copy the blank workbook from [kit](../kit) and do your own HARA. Do not copy S, E, C or ASIL values from an example.
4. Agree safety goals and FTTI with your customer before you write requirements.
5. Run `fuza` on your workbook before each review.

## Important

All limits, times and ratings in the examples are invented for teaching. They are not recommendations. No functional safety expert has reviewed these examples yet.
