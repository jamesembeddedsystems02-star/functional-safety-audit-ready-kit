# Rules

An error is missing or contradictory evidence. A warning is open work. A test in `tests/` keeps this list in step with the code.

| Rule | Severity | Sheet | Meaning |
|---|---|---|---|
| `missing-id` | error | Any row | The ID cell is empty |
| `duplicate-id` | error | Any row | The ID is used twice, or for a goal and a requirement |
| `empty-sheet` | warning | HARA, Requirements, Tests, TARA | The sheet has no entries, so nothing was checked |
| `hazard-not-rated` | error | HARA | S, E or C is missing or invalid |
| `rating-without-rationale` | error | HARA | S, E and C have no written reason |
| `hazard-without-goal` | error | HARA | An ASIL A to D hazard has no safety goal |
| `goal-incomplete` | warning | HARA | Goal text, safe state or FTTI is empty |
| `goal-text-differs` | warning | HARA | One goal ID has two different texts |
| `threat-not-rated` | error | TARA | Impact or attack ratings are incomplete |
| `risk-without-treatment` | error | TARA | Risk above 1, or not rated, has no treatment |
| `unknown-treatment` | error | TARA | Treatment is not Avoid, Reduce, Share or Retain |
| `reduce-without-goal` | error | TARA | Reduce is chosen without a cybersecurity goal |
| `risk-kept-without-claim` | error | TARA | Share or Retain is chosen without a claim |
| `empty-requirement` | error | Requirements | Requirement text is empty |
| `requirement-without-parent` | error | Requirements | No link to a goal or higher requirement |
| `requirement-without-test` | error | Requirements | No test verifies it |
| `broken-link` | error | Requirements, Tests | A linked ID does not exist |
| `circular-link` | error | Requirements | Parent links form a loop |
| `goal-without-requirement` | error | HARA, TARA | No requirement implements the goal |
| `unknown-asil` | error | Requirements | The ASIL is not QM, A, B, C or D |
| `asil-missing` | error | Requirements | The parent has an ASIL, this row has none |
| `asil-lowered` | error | Requirements | ASIL is below the parent and no decomposition is recorded |
| `decomposition-mismatch` | error | Requirements | Decomposed from differs from the parent ASIL |
| `decomposition-invalid` | error | Requirements | The decomposed parts do not add up to the parent ASIL |
| `decomposition-without-independence` | error | Requirements | No independence evidence is referenced |
| `test-without-target` | error | Tests | The test verifies nothing |
| `test-failed` | error | Tests | The result is Fail |
| `pass-without-evidence` | error | Tests | Marked Pass without a report |
| `test-open` | warning | Tests | No Pass or Fail result |
| `goal-not-validated` | warning | HARA, TARA | No validation test refers to the goal |
| `dia-responsibility` | error | DIA | Not exactly one party is Responsible |
| `dia-no-person` | warning | DIA | No named person |
| `answer-without-evidence` | error | Checklist | Yes or N/A without evidence or justification |
| `unknown-answer` | error | Checklist | The answer is not Yes, Partial, No or N/A |
| `question-open` | warning | Checklist | No answer |
| `question-not-met` | warning | Checklist | Answered No or Partial |

ASIL decomposition counts QM as 0, A as 1, B as 2, C as 3 and D as 4. The parts under one parent must add up to at least the parent's value.
