# ADAS front ECU

Guideline and worked example for an ECU with emergency braking and lane centering, where the driver stays responsible (SAE Level 2).

## Typical hazards

| Hazard | Typical cause | Note |
|---|---|---|
| Unintended braking | False object, corrupted request | New danger for traffic behind |
| Wrong or excessive steering | Wrong lane, corrupted request | Little time to correct |
| Function stops silently | Camera frozen, software reset | Driver relies on the function |
| Poor handover to the driver | Late or unclear warning | Human factor |
| Driver cannot override | Request is not withdrawn | Must always be possible |

NHTSA published a safety analysis of a generic lane centering system. It names five hazards: too little steering, too much steering, unexpected loss, poor handover, and blocking other systems. For systems that keep the driver engaged, it rates them from ASIL B to D. See [DOT HS 812 573](https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/13498a_812_573_alcsystemreport.pdf).

## ISO 26262 is not enough

A camera without any fault can still misjudge a scene.

| Question | Standard |
|---|---|
| What if a part fails? | ISO 26262 |
| What if everything works, but the sensor or algorithm is not good enough, or the driver misuses the function? | [ISO 21448 (SOTIF)](https://www.iso.org/standard/77490.html) |
| What if somebody attacks it? | ISO/SAE 21434 |

ISO names emergency intervention systems and automation levels 1 to 5 as the main use of ISO 21448. Agree in the DIA who does this work.

## Design rules

1. **Rate too much and too little separately.** Unintended braking and missing braking have different ratings and different safe states.
2. **Limit the output, not only the input.** A simple, independent limiter for braking and steering is easier to prove than a neural network.
3. **Look for shared sensors.** Two channels that use the same radar are not independent for radar faults.
4. **Switching off is an action.** Steering needs a warning and a fade-out, not a hard stop.
5. **Detect a frozen picture.** The last image can look perfectly valid. Use counters and time stamps.
6. **Confirm the limits of the brake and steering ECUs.** They are part of your safety argument, so put them in the DIA.
7. **Control calibration data like software.** A wrong threshold is as dangerous as a wrong line of code.

## Test ideas

| Test | Finds |
|---|---|
| Inject a brake request with no object | Missing plausibility in the safety controller |
| Freeze, delay and drop camera frames | Function continues on old data |
| Replay recorded false-positive scenes | Weak confirmation logic |
| Override by steering and accelerator during braking | Late withdrawal |
| Misalign the radar by a few degrees | Missing alignment monitoring |

## Common assessment findings

- Sensor performance limits are listed as faults, or left out completely
- Controllability C is claimed without a driver study or a reference
- Hands-on detection is claimed as driver attention
- The machine learning component has no defined operating conditions

## Rules by market

| Rule | Note |
|---|---|
| [UN Regulation No. 152](https://eur-lex.europa.eu/eli/reg/2024/2497/oj/eng), emergency braking for cars and vans | Has an annex on the safety of electronic control systems and an appendix with false reaction scenarios |
| [UN Regulation No. 131](https://eur-lex.europa.eu/eli/reg/2025/1329/oj), emergency braking for heavy vehicles | Also has false reaction scenarios |

Check the status of each rule before you use it.

## More reading

- [DOT HS 812 572](https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/13496_812572_alcsynthesis_080318.pdf): lane centering together with steering and braking systems
- [DOT HS 812 575](https://www.nhtsa.gov/sites/nhtsa.gov/files/documents/13501_812575_electricpowersteeringreport.pdf): electric power steering
- [DOT HS 812 574](https://rosap.ntl.bts.gov/view/dot/37210/dot_37210_DS1.pdf): hydraulic braking

## Example files

[Item definition](adas-item-definition.docx) · [Functional safety concept](adas-functional-safety-concept.docx) · [Workbook](adas-workbook.xlsx) · [Gap report](adas-gap-report.html)

All values are invented. Do not use them in a product.
