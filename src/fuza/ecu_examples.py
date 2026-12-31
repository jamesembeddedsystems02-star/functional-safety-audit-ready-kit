"""Concept-phase examples for the ecu-functional-safety folder. All values are invented."""


def _hara(*rows):
    return [list(r[:9]) + [None] + list(r[9:]) for r in rows]


def _tara(*rows):
    return [list(r[:15]) + [None] * 3 + list(r[15:]) for r in rows]


def _tests(*rows):
    return [[i, level, target, method, "Open", "", ""] for i, level, target, method in rows]


BMS_META = "400 V lithium-ion pack for a passenger car. Fictional supplier Kaveri Controls, fictional customer Northline Motors."
ADAS_META = "Front camera and radar ECU with emergency braking and lane centering. Fictional supplier Kaveri Controls, fictional customer Northline Motors."
RECORD = ["0.2 draft", "A. Rao", "Not yet reviewed", "Not yet approved"]

ECUS = {
    "bms": {
        "title": "Battery management system (fictional, concept phase)",
        "meta": BMS_META,
        "HARA": _hara(
            ("HAZ-01", "Charge control", "Charging continues above the cell voltage limit", "Charging in a garage, people in the house", "Cell overheats, fire or toxic gas", "S3", "E4", "C3",
             "Fire can be fatal. Charging at home is frequent. Occupants are not watching the car.", "SG-01", "Prevent charging of any cell above its safe voltage", "Contactors open, charging stopped", "5 s"),
            ("HAZ-02", "Thermal monitoring", "Cell over-temperature is not detected", "Fast driving or fast charging in hot weather", "Thermal runaway spreads through the pack", "S3", "E3", "C3",
             "Fire can be fatal. High load in hot weather is a regular condition. Occupants cannot stop a runaway.", "SG-02", "Prevent operation of cells above their safe temperature", "Power reduced, then contactors open, warning shown", "10 s"),
            ("HAZ-03", "Contactor control", "Contactors open without need", "Overtaking on a country road", "Sudden loss of drive power", "S3", "E3", "C2",
             "A collision with oncoming traffic can be fatal. Overtaking is common. Most drivers can abort because steering and brakes still work.", "SG-03", "Prevent disconnection of the battery while driving without a warning", "Contactors stay closed, power reduced, warning shown", "500 ms"),
            ("HAZ-04", "Isolation monitoring", "Isolation fault is not detected", "Person touches the vehicle body after a second fault", "Electric shock", "S3", "E2", "C3",
             "A shock at 400 V can be fatal. It needs contact during a second fault. The person cannot see the danger.", "SG-04", "Prevent high voltage on touchable parts", "High voltage switched off, restart blocked", "30 s"),
            ("HAZ-05", "Charge control", "Deeply discharged cells are charged at full current", "Charging after months of parking", "Internal short circuit, fire", "S3", "E2", "C3",
             "Fire can be fatal. Long parking is rare. Nobody is watching the car.", "SG-05", "Prevent normal charging of deeply discharged cells", "Charging blocked, service message", "60 s")),
        "Requirements": [
            ["FSR-01", "FSR", "The BMS shall stop charging within 1.5 s when any cell voltage exceeds 4.25 V.", "SG-01", "D", "", "", "BMS", "Draft"],
            ["TSR-01", "TSR", "The main controller shall compare all cell voltages with the limit every 100 ms and request charge stop.", "FSR-01", "B", "D", "DFA-101", "Main controller", "Draft"],
            ["TSR-02", "TSR", "An independent hardware comparator shall open the contactors when any cell exceeds 4.30 V for 1 s.", "FSR-01", "B", "D", "DFA-101", "Cell monitoring circuit", "Draft"],
            ["FSR-02", "FSR", "The BMS shall reduce power at 55 degrees C and open the contactors at 65 degrees C cell temperature.", "SG-02", "C", "", "", "BMS", "Draft"],
            ["TSR-03", "TSR", "The BMS shall detect an open, shorted or implausible temperature sensor within 2 s and use the highest neighbouring value.", "FSR-02", "C", "", "", "Main controller", "Draft"],
            ["FSR-03", "FSR", "The BMS shall reduce power and warn the driver at least 5 s before it opens the contactors while the vehicle moves, unless SG-01 or SG-02 requires immediate opening.", "SG-03", "B", "", "", "BMS", "Draft"],
            ["FSR-04", "FSR", "The BMS shall measure isolation resistance and block restart when it falls below 500 ohm per volt.", "SG-04", "B", "", "", "BMS", "Draft"],
            ["FSR-05", "FSR", "The BMS shall block normal charging when any cell voltage is below 2.0 V.", "SG-05", "B", "", "", "BMS", "Draft"],
            ["CSR-01", "CSR", "The BMS shall accept charge limits only in authenticated messages.", "CSG-01", "", "", "", "Communication stack", "Draft"],
            ["CSR-02", "CSR", "The BMS shall start only firmware with a valid signature.", "CSG-02", "", "", "", "Bootloader", "Draft"]],
        "Tests": _tests(
            ("T-01", "System", "FSR-01, TSR-01", "Charge a cell simulator above the limit, measure stop time"), ("T-02", "Hardware", "TSR-02", "Main controller held in reset, raise cell voltage"),
            ("T-03", "System", "FSR-02, TSR-03", "Heat ramp, then open and short each sensor line"), ("T-04", "Vehicle", "FSR-03, SG-03", "Fault injection at 80 km/h on a test track, trained driver"),
            ("T-05", "System", "FSR-04", "Resistor ladder between high voltage and body"), ("T-06", "System", "FSR-05", "Cell simulator below 2.0 V, request charging"),
            ("T-07", "System", "CSR-01, CSR-02", "Unauthenticated messages, modified firmware"), ("T-08", "Vehicle", "SG-01, SG-02, SG-04, SG-05, CSG-01, CSG-02", "Validation plan VP-101")),
        "TARA": _tara(
            ("TH-01", "Charge limits from charger or vehicle", "Integrity", "Cells are overcharged", "Forged message raises the limit", "Charging port to vehicle network", "Severe", "Major", "Major", "Negligible", "<= 1 month", "Expert", "Restricted", "Moderate", "Specialized", "Reduce", "CSG-01", "Protect integrity of charge limits"),
            ("TH-02", "BMS firmware", "Integrity", "Protection limits are removed", "Modified firmware is installed", "Diagnostics download", "Severe", "Major", "Major", "Negligible", "<= 1 month", "Expert", "Confidential", "Moderate", "Standard", "Reduce", "CSG-02", "Run only authentic firmware"),
            ("TH-03", "Battery usage history", "Confidentiality", "Driving habits are disclosed", "History is read by a third party", "Diagnostics connector", "Negligible", "Negligible", "Negligible", "Moderate", "<= 1 week", "Proficient", "Public", "Moderate", "Standard", "Retain", "CC-01", "Data holds no location or name. Owner is told in the manual. Reviewed every year.")),
        "DIA": [["HARA and safety goals", "ISO 26262-3, cl. 6", "R", "C", "L. Berg", "PDF", "2026-09-15", "Done"], ["Functional safety concept", "ISO 26262-3, cl. 7", "A", "R", "A. Rao", "PDF", "2026-12-18", "In progress"],
                ["Cell limits and abuse test data", "ISO 26262-8, cl. 5", "R", "I", "L. Berg", "Data sheet", "2026-10-30", "Done"], ["Hardware metrics (FMEDA)", "ISO 26262-5, cl. 8 and 9", "I", "R", "R. Das", "Spreadsheet", "2027-05-28", "Open"],
                ["Safety validation report", "ISO 26262-4, cl. 8", "R", "S", "L. Berg", "PDF", "2027-10-29", "Open"]],
        "documents": {
            "item-definition.docx": ("Item definition: battery management system", ["ID-101"] + RECORD, [
                ("Purpose", "", ["The battery management system (BMS) keeps every cell of the traction battery inside its safe voltage, current and temperature range. It connects and disconnects the battery and reports available power."]),
                ("Functions", "", [(["ID", "Function", "Description"], [["F1", "Cell monitoring", "Measures 96 cell voltages and 24 temperatures"], ["F2", "Charge and discharge limits", "Sends the allowed current to charger and inverter"],
                    ["F3", "Contactor control", "Precharges, closes and opens the main contactors"], ["F4", "Isolation monitoring", "Measures resistance between high voltage and body"], ["F5", "State estimation", "Calculates charge and health"], ["F6", "Balancing", "Discharges high cells through resistors"]])]),
                ("Boundary and interfaces", "", [(["Element", "In the item", "Interface"], [["Main controller and cell monitoring circuits", "Yes", "Internal bus"], ["Contactors and precharge circuit", "Yes", "Coil outputs with read-back"], ["Cells and module housing", "No, customer", "Voltage and temperature taps"],
                    ["Charger", "No, customer", "CAN: limits, stop request"], ["Inverter", "No, customer", "CAN: limits. Has its own under-voltage shutdown."], ["Cooling", "No, customer", "CAN: cooling request"], ["Instrument cluster", "No, customer", "CAN: warnings"]])]),
                ("Operating conditions", "", ["Ambient -30 to 50 degrees C. Modes: driving, AC charging, DC fast charging, parked, service, after a crash. The BMS is also active while the vehicle is parked and charging without a driver."]),
                ("Known hazards and legal requirements", "", ["Known hazards: fire, toxic gas, electric shock, loss of drive power. Applicable rules depend on the market, for example UN Regulation No. 100 for Europe and AIS-038 Rev 2 for passenger cars in India."]),
                ("Assumptions", "", [(["ID", "Assumption", "To be confirmed by"], [["A-01", "The charger stops within 500 ms after the stop request", "Northline Motors"], ["A-02", "The inverter tolerates sudden opening of the contactors", "Northline Motors"], ["A-03", "The contactors can open at maximum fault current, or a fuse clears it", "Northline Motors"]])])]),
            "functional-safety-concept.docx": ("Functional safety concept: battery management system", ["FSC-101"] + RECORD, [
                ("Safety goals", "", [(["ID", "Safety goal", "ASIL", "Safe state", "FTTI"], [["SG-01", "Prevent overcharge", "D", "Contactors open", "5 s"], ["SG-02", "Prevent over-temperature", "C", "Reduced power, then open", "10 s"], ["SG-03", "Prevent unannounced disconnection", "B", "Closed, reduced power", "500 ms"], ["SG-04", "Prevent electric shock", "B", "High voltage off", "30 s"], ["SG-05", "Prevent charging of deeply discharged cells", "B", "Charging blocked", "60 s"]])]),
                ("Conflict between safe states", "", ["SG-01 and SG-02 ask for open contactors. SG-03 asks for closed contactors while driving. The concept uses this order:",
                    (["Priority", "Condition", "Reaction"], [["1", "Cell above 4.30 V or 65 degrees C", "Open at once, also while driving"], ["2", "Vehicle moves, other fault", "Warn, reduce power, open after standstill or at least 5 s"], ["3", "Vehicle stands or charges", "Open at once"]])]),
                ("Concept for overcharge", "", ["FSR-01 is decomposed into two channels of ASIL B(D). Channel 1 is software in the main controller. It asks the charger to stop at 4.25 V. Channel 2 is a comparator in the cell monitoring circuit. It opens the contactors at 4.30 V without software.",
                    (["Step", "Channel 1", "Channel 2"], [["Detect", "0.3 s, three samples", "1.0 s filter"], ["React", "0.5 s, charger stops", "0.1 s, contactors open"], ["Total", "0.8 s", "1.1 s"], ["Limit", "FTTI 5 s", "FTTI 5 s"]]),
                    "Independence must be shown for supply, reference voltage, coil driver and connector. The analysis is planned as DFA-101."]),
                ("Warning and degradation", "", [(["Situation", "Driver sees", "Vehicle behaviour"], [["55 degrees C", "Reduced power", "Power limited to 50%"], ["Sensor fault", "Service soon", "Limits use the worst neighbouring value"], ["Contactors will open", "Stop safely now", "At least 5 s of reduced power"], ["Isolation fault", "Service now", "Drive on is possible, restart is blocked"]])]),
                ("Open points", "", [(["ID", "Open point", "Owner"], [["OP-01", "A welded contactor cannot open. A second contactor and a weld check are needed.", "R. Das"], ["OP-02", "Assumption A-01 on charger stop time is not confirmed", "L. Berg"], ["OP-03", "Behaviour after a crash is not defined", "L. Berg"], ["OP-04", "Thermal runaway from an internal cell defect cannot be prevented by the BMS. Early detection and warning are to be agreed.", "A. Rao"]])])]),
        },
    },
    "adas": {
        "title": "ADAS front ECU: emergency braking and lane centering (fictional, concept phase)",
        "meta": ADAS_META,
        "HARA": _hara(
            ("HAZ-01", "Emergency braking", "Full braking without an obstacle", "Motorway, vehicle close behind", "Rear-end collision at high speed", "S3", "E4", "C3",
             "A high-speed collision can be fatal. Following traffic is present most of the time. The following driver has little time to react.", "SG-01", "Prevent unintended emergency braking", "Braking request off, function disabled, warning shown", "300 ms"),
            ("HAZ-02", "Lane centering", "Steering request is too large or in the wrong direction", "Motorway or country road with oncoming traffic", "Vehicle leaves the lane", "S3", "E4", "C3",
             "Leaving the lane can be fatal. These roads are used daily. A sudden steering movement leaves little time.", "SG-02", "Prevent excessive steering by lane centering", "Steering request zero, warning shown", "200 ms"),
            ("HAZ-03", "Lane centering", "Function stops without a warning", "Motorway curve, driver relies on the function", "Vehicle drifts out of the lane", "S3", "E4", "C2",
             "Leaving the lane can be fatal. Curves are frequent. An attentive driver normally notices the drift.", "SG-03", "Prevent loss of lane centering without a warning", "Warning, then steering request fades out", "500 ms"),
            ("HAZ-04", "Driver monitoring", "Inattentive driver is not warned", "Motorway, hands off the wheel", "Driver does not react to a system limit", "S3", "E4", "C1",
             "The result can be fatal. Motorway use is frequent. A failure alone is simple to control, because the function still steers.", "SG-04", "Ensure that an inattentive driver is warned", "Warning, then function ends in a controlled way", "10 s"),
            ("HAZ-05", "Emergency braking", "Braking does not end after driver override", "City traffic, driver accelerates away", "Vehicle stops in a junction", "S2", "E3", "C3",
             "Side impact at city speed. Junctions are common. The driver cannot release the brake.", "SG-05", "Ensure that the driver can always override", "Braking request off", "300 ms"),
            ("HAZ-06", "Emergency braking", "No braking although a collision is imminent", "Driver does not see a stopped vehicle", "Collision is not reduced", "S3", "E1", "C3",
             "The collision can be fatal. It needs an inattentive driver and an ECU fault at the same moment.", "SG-06", "Prevent undetected loss of emergency braking", "Function disabled, warning shown", "One driving cycle")),
        "Requirements": [
            ["FSR-01", "FSR", "The ADAS ECU shall request emergency braking only when camera and radar both confirm an obstacle.", "SG-01", "D", "", "", "ADAS ECU", "Draft"],
            ["TSR-01", "TSR", "The perception software shall send a brake request only for a target confirmed in three consecutive cycles.", "FSR-01", "B", "D", "DFA-201", "Main processor", "Draft"],
            ["TSR-02", "TSR", "The safety controller shall block a brake request that the radar object list does not support.", "FSR-01", "B", "D", "DFA-201", "Safety controller", "Draft"],
            ["FSR-02", "FSR", "The ADAS ECU shall limit the steering request to a lateral acceleration of 3 m/s2 and a rate of change of 5 m/s3.", "SG-02", "D", "", "", "Safety controller", "Draft"],
            ["FSR-03", "FSR", "The ADAS ECU shall warn the driver for at least 4 s and fade out the steering request when lane centering cannot continue.", "SG-03", "C", "", "", "ADAS ECU", "Draft"],
            ["TSR-03", "TSR", "The safety controller shall detect missing or frozen camera frames within 200 ms.", "FSR-03", "C", "", "", "Safety controller", "Draft"],
            ["FSR-04", "FSR", "The ADAS ECU shall warn when no hands are detected for 15 s and end lane centering after a further 15 s.", "SG-04", "B", "", "", "ADAS ECU", "Draft"],
            ["FSR-05", "FSR", "The ADAS ECU shall withdraw the brake request within 200 ms after a driver override.", "SG-05", "B", "", "", "ADAS ECU", "Draft"],
            ["FSR-06", "FSR", "The ADAS ECU shall test the emergency braking path at every start and show a warning when it is not available.", "SG-06", "A", "", "", "ADAS ECU", "Draft"],
            ["CSR-01", "CSR", "The brake and steering ECUs shall accept requests only in authenticated messages.", "CSG-01", "", "", "", "Communication stack", "Draft"],
            ["CSR-02", "CSR", "The ADAS ECU shall install only signed software and calibration data.", "CSG-02", "", "", "", "Update manager", "Draft"]],
        "Tests": _tests(
            ("T-01", "System", "FSR-01, TSR-01", "Hardware-in-the-loop with recorded false-positive scenes"), ("T-02", "System", "TSR-02", "Inject false brake requests from the main processor"),
            ("T-03", "System", "FSR-02", "Inject maximum steering request, measure output"), ("T-04", "System", "FSR-03, TSR-03", "Freeze and drop camera frames in a curve"),
            ("T-05", "Vehicle", "FSR-04", "Hands-off driving on a test track"), ("T-06", "System", "FSR-05", "Accelerator and steering override during braking"),
            ("T-07", "System", "FSR-06", "Disconnect the brake message at start"), ("T-08", "System", "CSR-01, CSR-02", "Forged messages, modified calibration data"),
            ("T-09", "Vehicle", "SG-01, SG-02, SG-03, SG-04, SG-05, SG-06, CSG-01, CSG-02", "Validation plan VP-201")),
        "TARA": _tara(
            ("TH-01", "Brake and steering requests", "Authenticity", "Vehicle brakes or steers on a forged request", "Forged message on the vehicle network", "Telematics unit to chassis network", "Severe", "Major", "Severe", "Negligible", "<= 6 months", "Multiple experts", "Restricted", "Easy", "Specialized", "Reduce", "CSG-01", "Ensure authenticity of brake and steering requests"),
            ("TH-02", "Software and calibration data", "Integrity", "Detection thresholds are changed", "Modified calibration is installed", "Workshop diagnostics", "Severe", "Major", "Major", "Negligible", "<= 1 month", "Expert", "Confidential", "Moderate", "Specialized", "Reduce", "CSG-02", "Ensure integrity of software and calibration"),
            ("TH-03", "Camera image", "Integrity", "Function reacts to a false object", "Printed or projected object in front of the car", "Physical, on the road", "Major", "Moderate", "Moderate", "Negligible", "<= 1 day", "Layman", "Public", "Moderate", "Standard", "Share", "CC-01", "Handled in the safety of the intended functionality (ISO 21448) work with the customer. Radar check in TSR-02 reduces the effect.")),
        "DIA": [["HARA and safety goals", "ISO 26262-3, cl. 6", "R", "C", "L. Berg", "PDF", "2026-09-30", "Done"], ["Functional safety concept", "ISO 26262-3, cl. 7", "A", "R", "A. Rao", "PDF", "2027-01-15", "In progress"],
                ["Intended functionality analysis (ISO 21448)", "ISO 26262-8, cl. 5", "R", "S", "L. Berg", "PDF", "2027-03-31", "Open"], ["Limits for brake and steering ECUs", "ISO 26262-8, cl. 5", "R", "C", "L. Berg", "Interface specification", "2026-11-30", "Done"],
                ["Safety validation report", "ISO 26262-4, cl. 8", "R", "S", "L. Berg", "PDF", "2027-12-10", "Open"]],
        "documents": {
            "item-definition.docx": ("Item definition: ADAS front ECU", ["ID-201"] + RECORD, [
                ("Purpose", "", ["The ADAS front ECU supports the driver with emergency braking and lane centering. The driver stays responsible and must keep watching the road (SAE Level 2)."]),
                ("Functions", "", [(["ID", "Function", "Description"], [["F1", "Emergency braking", "Warns, then brakes for vehicles and pedestrians, 10 to 130 km/h"], ["F2", "Lane centering", "Steers to keep the car in the lane, 0 to 130 km/h"], ["F3", "Driver monitoring", "Detects hands on the wheel by steering torque"], ["F4", "Availability display", "Shows whether F1 and F2 are ready"]])]),
                ("Boundary and interfaces", "", [(["Element", "In the item", "Interface"], [["Camera, main processor, safety controller", "Yes", "Internal"], ["Front radar", "Yes", "CAN FD: object list"], ["Brake ECU", "No, customer", "CAN FD: deceleration request. Has its own limits."], ["Steering ECU", "No, customer", "CAN FD: steering request. Has its own torque limit."], ["Instrument cluster", "No, customer", "CAN FD: warnings"]])]),
                ("Operating conditions", "", ["Day and night, dry and wet roads, marked lanes. Not intended for construction zones, snow-covered markings or roundabouts. The item detects some of these limits and switches off with a warning."]),
                ("What ISO 26262 does not cover here", "", ["A camera can work without any fault and still misjudge a scene. ISO 26262 covers faults. Performance limits of sensors and algorithms, and foreseeable misuse, are analysed under ISO 21448. Both analyses share this item definition."]),
                ("Assumptions", "", [(["ID", "Assumption", "To be confirmed by"], [["A-01", "The brake ECU rejects requests without valid protection", "Northline Motors"], ["A-02", "The driver can overpower the steering request at any time", "Northline Motors"], ["A-03", "The windscreen in front of the camera is cleaned by the wipers", "Northline Motors"]])])]),
            "functional-safety-concept.docx": ("Functional safety concept: ADAS front ECU", ["FSC-201"] + RECORD, [
                ("Safety goals", "", [(["ID", "Safety goal", "ASIL", "Safe state", "FTTI"], [["SG-01", "No unintended emergency braking", "D", "Request off", "300 ms"], ["SG-02", "No excessive steering", "D", "Request zero", "200 ms"], ["SG-03", "No loss of lane centering without warning", "C", "Warn and fade out", "500 ms"], ["SG-04", "Warn an inattentive driver", "B", "Controlled end", "10 s"], ["SG-05", "Driver can always override", "B", "Request off", "300 ms"], ["SG-06", "No undetected loss of emergency braking", "A", "Disabled, warning", "One driving cycle"]])]),
                ("Too much braking or too little", "", ["The two failures have very different ratings. Unintended braking is ASIL D because it creates a new danger for everybody behind. Missing braking is ASIL A, because the driver still brakes and the fault must coincide with an emergency. The safe state is therefore to switch off and warn. A stricter plausibility check lowers the risk of SG-01 but can delay real braking. That balance is decided in the ISO 21448 work."]),
                ("Concept for unintended braking", "", ["FSR-01 is decomposed into two channels of ASIL B(D). The main processor finds the obstacle in camera and radar data. The safety controller receives the radar object list directly and blocks a request that has no matching object.",
                    (["Step", "Time"], [["Safety controller compares request and object list", "60 ms"], ["Request is blocked and withdrawn", "40 ms"], ["Brake pressure falls", "150 ms"], ["Total", "250 ms"], ["Limit", "FTTI 300 ms"]]),
                    "Both channels use the same radar. A false radar object defeats both, so radar faults need their own analysis. This is the main topic of DFA-201."]),
                ("Warning and degradation", "", [(["Situation", "Driver sees", "Vehicle behaviour"], [["Camera blocked", "Assistance not available", "Both functions off"], ["Radar fault", "Emergency braking off", "Lane centering continues"], ["Lane lost in a curve", "Take over steering, with sound", "Steering request fades out over 4 s"], ["No hands for 15 s", "Hands on the wheel, with sound", "Function ends after a further 15 s"]])]),
                ("Open points", "", [(["ID", "Open point", "Owner"], [["OP-01", "Common radar input weakens the decomposition of FSR-01", "R. Das"], ["OP-02", "Assumption A-02 on steering torque is not confirmed", "L. Berg"], ["OP-03", "Hands-on detection by torque can be cheated. Camera-based monitoring is to be evaluated.", "A. Rao"], ["OP-04", "FTTI values are estimates. Vehicle tests are needed.", "V. Shah"]])])]),
        },
    },
}
