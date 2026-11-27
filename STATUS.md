# OUTPOST Project Status

**Last updated:** 2026-11-27  
**Overall status:** Rev B engineering definition and circuit architecture; no fabricated prototype.

## Product baseline

- OUTPOST — Off-grid Utility & Portable Operations System Technology.
- Rugged handheld-radio form factor; 2.8-inch touchscreen plus essential physical controls.
- Single integrated main PCB; no plug-in radio or compute modules.
- Temporary enclosure CAD planning envelope: 180 × 100 × 65 mm external. Not frozen until battery/display/PCB CAD fit is proven.
- Sequential receive tuning: 100 kHz–below 70 MHz HF path, 70 MHz–6 GHz wideband SDR path.
- Separate VHF/UHF analog FM transmitter target: 144–148 MHz and 420–450 MHz; 15 W maximum output is a design target only.
- US LoRa target: 902–928 MHz.
- Removable rechargeable 4S2P lithium-ion battery evaluation target.
- 72-hour normal field-use goal with intermittent transmission.
- USB-C PD input target: 20 V / 3 A (60 W), not a 60 W cell charge-rate target.
- Physical TX lockout independent of software; all boot/update/fault states default to TX disabled.

## New engineering work completed

- [x] Created Rev B requirements freeze and separated sequential receive tuning from simultaneous wideband capture.
- [x] Defined initial US transmit band baseline and regulatory constraints.
- [x] Selected XC7Z020-CLG484 as compute evaluation baseline, subject to HDL, power, package and supply validation.
- [x] Selected AD9361 as the 70 MHz–6 GHz receive candidate and AD9230 as the HF ADC candidate.
- [x] Created RF, battery and hardware-safety circuit architecture with explicit protection paths, fail-safe states and verification gates.
- [x] Defined 4S2P P45B battery energy estimate and identified the 72-hour average-power constraint.
- [x] Selected BQ76952 as 4S BMS candidate, BQ25756 as charger candidate and TPS26750 as USB-C PD controller candidate.
- [x] Rebuilt preliminary BOM to distinguish selected architecture candidates from unresolved parts and remove duplicate physical device entries.
- [x] Corrected enclosure planning dimensions to account for 21700 cell geometry.
- [x] Down-selected Beken BK4819 as the analog FM bare-IC candidate using Beken's official product description; full datasheet/pinout/reference design and supply qualification remain gates.
- [x] Selected Mitsubishi RA30H1317M1-501 (2 m) and RA30H3847M1-501 (70 cm) manufacturer-documented 30 W modules for a controlled 15 W operating target; replaced the proposed 28 V PA rail with a 12.5 V regulated PA rail.
- [x] Calculated first-pass BQ25756 4S charger limits, feedback dividers, current shunts, MOSFETs and inductor from TI's 4S application data.
- [x] Provisionally down-selected two Mini-Circuits PHA-13HLN+ RF driver stages, one per band, with calibrated level control and a separate 8 V rail; exact-frequency and thermal validation remain open.
- [x] Defined separate 2 m/70 cm RF paths, controlled 50-ohm interfaces, independent output filters, break-before-make selection and high-power switch candidates; no matching/filter values frozen without measured RF data.
- [x] Provisionally selected TI LM5176 for the 4S-to-12.5 V PA buck-boost rail and established a 75 W / 6 A output engineering envelope plus 8 A battery input path; external power-stage parts and trip points remain open pending measurement.
- [x] Located and reviewed a 22-page BK4819 Rev.1.0 datasheet copy: QFN32 pin map, 26 MHz clock, three-wire interface and typical RF matching circuit transcribed. Beken-controlled revision/layout confirmation still required.
- [x] Extracted Mitsubishi typical 15 W gate-voltage/current chart estimates: ~2.5 A at 2 m and ~3.0 A at 435 MHz UHF, both at 12.5 V. These are not bench measurements; current trips remain unapproved.
- [x] Integrated the transmit signal path and fail-safe net names/sequencing into a main-board logical integration plan.
- [x] Created a controlled RF bench validation plan covering power, driver, PA, filter/switch, isolation, fault-injection and thermal tests.
- [x] Updated selected prototype baseline and safety design with the BK4819 candidate and charger starting values.

## Engineering documents

- [Circuit implementation decisions — BK4819, Mitsubishi PA modules, RF drivers and calculated charger values](hardware/REV-B-CIRCUIT-IMPLEMENTATION-DECISIONS.md)
- [VHF/UHF RF driver down-select and validation plan](hardware/REV-B-VHF-UHF-DRIVER-DOWNSELECT.md)
- [VHF/UHF band selection and matching architecture](hardware/REV-B-VHF-UHF-BAND-SELECTION-MATCHING.md)
- [12.5 V PA supply preliminary design](hardware/REV-B-12V5-PA-POWER-SUPPLY.md)
- [TX main-board integration and safety net plan](hardware/REV-B-TX-MAINBOARD-INTEGRATION.md)
- [Controlled RF bench validation plan](hardware/REV-B-RF-BENCH-VALIDATION-PLAN.md)
- [BK4819 datasheet and reference-circuit review](hardware/REV-B-BK4819-DATASHEET-REVIEW.md)
- [BK4819 QFN32 pin map for CAD capture](hardware/REV-B-BK4819-PINMAP.csv)
- [Mitsubishi PA 15 W datasheet operating-point review](hardware/REV-B-PA-15W-DATASHEET-OPERATING-POINTS.md)
- [Native KiCad capture readiness and blockers](hardware/REV-B-KICAD-CAPTURE-READINESS.md)
- [Requirements freeze](hardware/REV-B-REQUIREMENTS-FREEZE.md)
- [Selected prototype baseline](hardware/REV-B-SELECTED-PROTOTYPE-BASELINE.md)
- [RF, battery and safety circuit design](hardware/REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md)
- [Preliminary BOM](hardware/REV-B-PRELIMINARY-BOM.csv)
- [Block-level schematic](hardware/REV-B-BLOCK-SCHEMATIC.md)
- [Compute/memory/boot evaluation](hardware/REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md)
- [PA selection and circuit implementation decisions](hardware/REV-B-CIRCUIT-IMPLEMENTATION-DECISIONS.md)
- [Order-readiness release plan](hardware/REV-B-ORDER-READINESS-RELEASE-PLAN.md)

## Still open — cannot be represented as complete

- [ ] Obtain Beken-controlled confirmation of BK4819 Rev.1.0 pin map, QFN32 package drawing, reference layout/register resources and traceable authorized supply. Reviewed hosted datasheet copy and pin map are available.
- [ ] Bench-validate Mitsubishi PA modules at 15 W: actual efficiency/current, VGG control point, temperature, harmonic/spurious output, stability and VSWR protection. Typical datasheet curve estimates are documented, but no hardware measurements exist.
- [ ] Validate PHA-13HLN+ gain, P1dB, stability and thermal performance at 144/146/148 and 420/435/450 MHz; finalize calibrated attenuation/level control and 8 V driver rail.
- [ ] Bench-measure PA 5/10/15 W operating points at all six channel points; verify current, efficiency, thermal, harmonics, spurs and deviation. Finalize LM5176 external power stage and hardware trips from measurements.
- [ ] Exact BQ76952 4S cell-sense network, external FETs, current shunt, fuse/interrupt capacity, secondary protector and balancing parts.
- [ ] Validate BQ25756 first-pass circuit; select exact derated capacitors, input fuse/TVS/reverse-blocking parts, power-path details and complete thermal layout.
- [ ] Full power tree and measured subsystem power-state budget.
- [ ] Zynq/AD9361/AD9230 HDL build, timing closure and XPE power estimate.
- [ ] Exact DDR3L MPN, pin mapping and routing constraints.
- [ ] Internal enclosure CAD, battery fit, display stack, connectors, RF shielding and PA heat-spreader fit.
- [ ] Build the native KiCad project/symbols/footprints/schematic/PCB and run ERC/DRC, footprint review and independent design review. The current execution environment has no KiCad CLI, Eeschema or SKiDL; do not mark this complete until native CAD capture and validation are actually performed.
- [ ] Bench RF, battery, thermal, isolation, ESD and fault-injection verification.

## Manufacturing release state

<badge>HOLD — NOT READY TO ORDER</badge>

The repository contains engineering requirements, circuit architecture and a preliminary BOM. It does **not** yet contain a complete electrically verified KiCad project, routed PCB, final approved BOM, Gerbers, drill files, CPL, assembly drawings or validated test reports. No fabrication or assembly order should be placed from the current artifacts.

Track release blockers in [GitHub issue #1](https://github.com/Unstable-Python/OUTPOST/issues/1).
