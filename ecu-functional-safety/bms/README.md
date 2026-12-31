# Battery management system (BMS)

Guideline and worked example for a 400 V lithium-ion pack in a passenger car.

## Typical hazards

| Hazard | Typical cause in the BMS | Why it is rated high |
|---|---|---|
| Thermal event, fire | Overcharge, over-temperature, charging damaged cells | Can be fatal, and often nobody is watching |
| Gas from cell venting | Same causes | Toxic or explosive |
| Electric shock | Isolation fault not detected, contactors welded | Invisible to the person |
| Sudden loss of drive power | Contactors open while driving | Depends on traffic |

The US agency NHTSA published a HARA for a generic battery system with these four hazards. It rates thermal events and electric shock up to ASIL D, and venting and loss of power up to ASIL C, depending on the situation. See [DOT HS 812 556](https://www.nhtsa.gov/document/safety-management-automotive-rechargeable-energy-storage-systems-application-functional). Your ratings can differ, because they depend on your vehicle and its use.

## Design rules

1. **Solve the contactor conflict first.** Opening is safe against fire and shock, but it stops the car. Write down which goal has priority in which driving state.
2. **Do not let one part both measure and decide.** Use a second path for the highest voltage limit that works without the main software.
3. **Treat sensor faults as hazards.** An open temperature line can look like a cold cell. Use plausibility between neighbours.
4. **Check that the contactors really open.** Read back the contacts and detect welding before the next start.
5. **Include charging and parking.** The most critical time may be at night with no driver.
6. **Say what the BMS cannot do.** It cannot stop a runaway caused by a defect inside a cell. That needs cell quality, pack design and an early warning.
7. **Get cell limits from the cell maker** as controlled documents, with temperature and ageing.

## Test ideas

| Test | Finds |
|---|---|
| Hold the main controller in reset and raise a cell voltage | Second channel depends on the first |
| Open, short and swap sensor lines | Missing plausibility checks |
| Drop the charger messages during charging | Charging continues without control |
| Remove the BMS supply under load | Uncontrolled contactor behaviour |
| Weld one contactor (simulated) | Restart in an unsafe state |

## Common assessment findings

- FTTI is copied from another project, without thermal or cell data
- Two channels share one voltage reference or one coil driver
- The charger's behaviour is assumed, but not confirmed in the DIA
- State of charge is treated as uncritical although power limits depend on it

## Rules by market

| Market | Rule | Note |
|---|---|---|
| Europe and other UN markets | [UN Regulation No. 100](https://eur-lex.europa.eu/eli/reg/2021/2190/oj/eng) | Tests include overcharge, over-discharge, over-temperature and over-current protection. A [newer consolidated text](https://eur-lex.europa.eu/eli/reg/2026/1695/oj) was published in 2026. |
| India, cars and trucks | [AIS-038 Rev 2](https://emobility.araiindia.com/wp-content/uploads/2022/04/AIS-038_Rev_2.pdf) and [Amendment 2](https://morth.nic.in/sites/default/files/ASI/AIS%20038%20%28Rev2%29_Amend%202.pdf) | Amendment 2 asks for a fuse or circuit breaker in addition to the BMS functions |
| India, two and three-wheelers | [AIS-156](https://emobility.araiindia.com/wp-content/uploads/2022/04/AIS-156.pdf) and [Amendment 3](https://www.acma.in/uploads/ciculer-attachement/Amendment%203%20to%20AIS%20156.pdf) | Includes a thermal propagation test. [ARAI guide](https://evreporter.com/battery-safety-standards-in-india-by-arai/) |

Type approval tests and ISO 26262 are separate. Passing one does not show the other. Check the status of each rule before you use it.

## More reading

- [Assuring the safety of rechargeable energy storage systems](https://www.researchgate.net/publication/381941544_Assuring_the_safety_of_rechargeable_energy_storage_systems_in_electric_vehicles): HARA and requirements against thermal runaway
- [Functional safety assessment of a BMS](https://kth.diva-portal.org/smash/get/diva2:1912361/FULLTEXT01.pdf): KTH thesis on hardware metrics

## Example files

[Item definition](bms-item-definition.docx) · [Functional safety concept](bms-functional-safety-concept.docx) · [Workbook](bms-workbook.xlsx) · [Gap report](bms-gap-report.html)

All values are invented. Do not use them in a product.
