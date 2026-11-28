# OUTPOST Rev B — project closeout and engineering handoff
Date: 2026-11-27
Status: ENGINEERING HOLD — NOT COMPLETE / NOT FOR FABRICATION / DO NOT ENERGIZE

## Executive result
The current work is a documented architecture and engineering-preparation package. It is not a finished radio design. The native KiCad schematic is an architecture-only drawing with no electrical symbols or nets. The native PCB is empty and has no Edge.Cuts outline, components, copper or routing. No manufacturing package exists.

## Decisions retained
- Form factor: rugged handheld radio with minimal physical controls, a small touchscreen, physical PTT and independent TX lockout.
- RF direction: separate VHF and UHF transmit paths using Mitsubishi RA30H1317M1-501 and RA30H3847M1-501 as evaluation candidates; 15 W output is not verified.
- Battery direction: flat pouch-cell 4S Li-ion polymer pack, nominal 14.8 V / 16.8 V full; target capacity 8–10 Ah. No cell or pack MPN approved.
- Charging direction: USB-C PD 20 V / 3 A source target with TPS26750 + BQ25756 candidates. 60 W is the source contract, not guaranteed battery charge power.
- One integrated PCB remains the requested architecture; no daughterboards planned.
- Enclosure depth remains unfrozen. 75 mm assembled-depth study is only a clearance study, not a proven fit or print-ready enclosure.

## Engineering records completed
- Battery candidate geometry comparison and supplier qualification/RFQ requirements.
- BQ76952 4S protection review and explicit schematic hold.
- BQ25756 Rev A first-pass equation audit and corrected current-limit arithmetic.
- Electrical design execution sequence covering BMS, PD/charger, independent TX safety, PA converter, RF chain and integration.
- Mechanical/electrical integration and enclosure-depth studies.
- Procurement cost/index and PCBWay pre-qualification request draft.
- KiCad architecture-page parse/CLI audit and empty-board DRC report.

## Verified CAD status
- KiCad CLI version: 10.0.8.
- Architecture-only schematic ERC: 0 reported violations. This is not electrical ERC because there are no placed electrical symbols or connected nets.
- Empty PCB DRC: one violation, malformed outline/no Edge.Cuts edges. Zero unconnected pads and footprint errors are not meaningful because there are no footprints.
- OpenSCAD was not detected on the workstation; no STL/render or geometry verification is available.
- Therefore: no schematic or PCB is ready for manufacturing.

## Hard blockers before a real build
1. Obtain a controlled cell-maker datasheet and dimensioned finished-pack drawing; confirm current, charge, temperature, impedance, swelling, safety and traceability data. The Balder pouch candidate is catalogue-only.
2. Complete BQ76952 reduced-cell implementation and its secondary protector from the TI datasheet/TRM and selected protector datasheet. Validate configuration and all protection thresholds on a cell simulator before pack connection.
3. Select pack FETs, shunt, fuse, secondary protector, balancing parts, thermistors, interconnect and connector from the pack's actual current/fault limits.
4. Finish the BQ25756/TPS26750 design: PD profile/configuration, CC/CV and current limits, input protection, power-path behavior, component ratings, thermal calculations and fault response.
5. Implement a hardware TX permit chain independent of firmware, including physical lockout/PTT, band interlock, watchdog, BMS, temperature, current, VSWR, power-good and T/R-valid conditions.
6. Calculate the complete LM5176 4S-to-12.5 V power stage; select and verify MOSFETs, inductor, shunt, capacitors, compensation, snubbers, limits, layout and thermal design.
7. Obtain the controlled BK4819 datasheet/pinout/reference circuit; confirm Mitsubishi bias sequencing and verify both PA paths at the target 15 W operating point into a dummy load.
8. Complete RF filters, matching, switching, reflected-power protection, receiver desense/isolation and antenna integration.
9. Freeze exact display, compute/SDR, GNSS, LoRa, audio, clock, storage, connector and antenna parts.
10. Obtain dimensioned drawings for all components and the battery, then complete mechanical stack-up, thermal spreader, antenna spacing, access and serviceability.
11. Build a real electrical schematic and one-board PCB; audit symbols/footprints, complete ERC/DRC, 3D clearance checks, Gerbers, drill, BOM, CPL, assembly drawings and test files.
12. Complete bench validation, prototype/thermal/RF/safety tests, then request PCBWay written eligibility confirmation and binding quote.

## Procurement / external actions
No suppliers were contacted. No emails were sent. No purchase orders were placed. No purchases were made. The $163.56 figure in the procurement index is only a partial candidate-component subtotal and is not a complete build cost. PCBWay has not approved eligibility and has not quoted this design. Do not upload the current scaffold or certify product eligibility before written compliance guidance.

## Immediate next engineering sequence
1. Freeze the actual pouch pack with a qualified pack supplier.
2. Close and simulate the complete BQ76952/secondary-protection circuit.
3. Finish charger and TX hardware safety circuits.
4. Calculate the PA converter and validate RF modules/sequence.
5. Integrate the verified circuits into the single PCB and only then complete CAD/manufacturing outputs.

## Release statement
This project is not 100% complete. It is not safe to order, manufacture, charge, transmit, or energize as a finished radio. This closeout is an honest handoff of completed analysis and remaining engineering work; it does not represent a certification or safety approval.


## 2026-11-28 review correction

The 2026-11-28 review found that the native KiCad baseline remains architecture-only,
DRC/ignored-check evidence is vacuous for electrical release, and the final pouch pack,
PCB stack, component stacks and thermal/bench evidence remain unresolved. Read
`hardware/REV-B-2026-11-28-REVIEW-CORRECTIONS.md` for the current superseding
disposition. No historical entry in this closeout is a production or manufacturing approval.


## Superseding battery/BMS down-select — 2026-11-27
The preferred 4S BMS monitor candidate is now TI BQ7694202PFBR (I2C with CRC, 3S–10S), replacing BQ76952 as the lead. A datasheet-derived 4S cell-input topology concept uses physical cell positions 1/2/3/10 and adjacent-input termination of unused VC4–VC9. Exact RC network, Vcell Mode configuration, secondary OVP/fuse, FETs, shunt, thermistors and validation remain open. The native architecture-only schematic text was updated; no circuit has been captured. See BATTERY-BMS-DOWNSELECT-2026-11-27.md.


## Latest battery/BMS progress — 2026-11-27
- Preferred BMS monitor is now TI BQ7694202PFBR (I2C with CRC enabled), replacing BQ76952 as the lead candidate for the 4S pack.
- TI datasheet-derived 4S cell assignment: actual cells 1/2/3/10; unused VC4–VC9 adjacent-input termination; VC0 R/C to VSS. Preliminary Vcell Mode arithmetic candidate = 0x0207 (bits 9, 2, 1 and 0 enabled). Verify the configuration in BQStudio and on a cell simulator; do not program OTP or connect a real pack based only on this note.
- Cell inquiry leads: Balder 8Ah C1143125HP-8000; EVANTEON 11.5Ah LP-CELL115 (charge/cutoff not yet specified); Sopowers 8Ah SPC1143125HP-8000. None is qualified. Balder remains the primary 8Ah geometry inquiry.
- Created BATTERY-SUPPLIER-EMAIL-DRAFT.md. It is unsent; no supplier contact has occurred.
- Updated native KiCad architecture page to the BQ7694202PFBR candidate. KiCad 10.0.8 CLI recheck: schematic ERC 0 errors / 0 warnings and SVG export exit 0. This is still architecture-only, not electrical validation.


## Secondary protection progress — 2026-11-27
- TI BQ771817DPJT is the preferred secondary cell-OVP candidate for evaluation: 4.275V nominal, 50mV hysteresis, 1s delay, CMOS active-high output, 2S–5S family. BQ76942 TRM §6.8/Fig 6-1 shows the external secondary-protector/FUSE/chemical-fuse interface. Cell maximum voltage and temperature drift must be coordinated before circuit capture.
- Current illustrative partial component subtotal including BQ7694202PFBR and one BQ771817DPJT is $165.15 per radio; it remains incomplete and excludes most of the radio.
- Native architecture page now names the BQ771817DPJT candidate. KiCad CLI ERC recheck: 0 errors / 0 warnings on architecture-only page. This is not electrical validation.


## Active engineering execution — BQ76942 / 4S BMS (late 2026-11-27)
- Reviewed TI BQ76942EVM User's Guide Rev A §4.5/Table 4-1, cell-connection sequencing, schematic and BOM. Created BQ76942-4S-IMPLEMENTATION-WORKSHEET.md with explicit 4S mapping: physical cells 1/2/3/10; unused cell positions 4–9 reduced using TI's short/remove-resistor/0-ohm-capacitor method. The worksheet keeps external simulator terminal shorts distinct from IC-side shorts.
- Reviewed TI BQ7718 Rev L §5, §6, §9.1 and §9.2 Figure 9-9. The datasheet provides a direct 4S topology for BQ771817: VSS at pack negative, V1/V2/V3/V4 at successive cell taps, V5 tied to top node; variant is 4.275 V nominal, 50 mV hysteresis, 1 s delay, CMOS active-high output. Input network ranges: RIN 900–1100Ω (1k nominal), CIN 0.01–0.1µF, RVD 100Ω–1kΩ, CVD 0.1µF. Exact BOM values/ratings still require cell/thermal coordination and layout review.
- Reviewed TI BQ76942 TRM §5.3 and §6.8 Figure 6-1. Documented the shared BQ76942/secondary-protector fuse-trigger architecture: two separate 5.1kΩ gate feed resistors and 100kΩ pull-down to an external NFET gate, with the FUSE pin high impedance when not asserted. Chemical-fuse trigger, fuse location, NFET and configuration are still not selected.
- Updated native architecture schematic text to reflect the verified TI 4S cell-input and secondary-OVP references. KiCad 10 CLI SVG export succeeded; architecture-page ERC reports 0 violations. This remains a graphical architecture page, not a connected electrical schematic; zero ERC violations are not circuit validation.
- No actual electrical symbols/nets, CHG/DSG FET circuit, shunt, pack fuse, cell thresholds or thermistor circuit has yet been captured. Cell manufacturer controlled data and finished pack drawing are still missing. Production remains HOLD — NOT FOR FABRICATION / DO NOT ENERGIZE.
