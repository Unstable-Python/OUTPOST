# OUTPOST Project Status

**Last updated:** 2026-11-27  
**Overall status:** Concept / early planning

## Current state

OUTPOST has a defined project identity and a preliminary feature vision. No integrated hardware prototype or production-ready software is claimed at this stage.

### Defined goals
- [x] Project name and expansion: OUTPOST — Off-grid Utility & Portable Operations System Technology.
- [x] Tagline: “Stay Connected. Stay Prepared.”
- [x] Identify major subsystems: SDR receive, separate VHF/UHF FM radio, LoRa mesh, GPS/maps, weather/APRS research, UI, and power.
- [x] Establish staged development rather than attempting a complete device at once.
- [x] Establish receive-only hardware transmit-inhibit requirement.
- [x] Identify RF isolation, battery safety, and legal operation as design constraints.

### Not yet implemented
- [ ] Finalized requirements and supported bands/modes.
- [ ] Selected and validated compute platform.
- [ ] Working touchscreen UI.
- [ ] SDR receive prototype.
- [ ] Frequency/preset database and license review.
- [ ] GPS and offline maps.
- [ ] LoRa mesh integration.
- [ ] Weather alert decoding.
- [ ] APRS implementation.
- [ ] VHF/UHF radio integration and hardware transmit inhibit.
- [ ] Battery/charging design and measured runtime.
- [ ] Integrated enclosure and field testing.

## Initial targets (unvalidated)

| Metric | Current concept target | Status |
|---|---:|---|
| Approximate enclosure | 140 × 65 × 35 mm external | Aspirational; internal fit unvalidated |
| Prototype budget | $150–$250 | Unvalidated |
| USB-C PD input | Up to 60 W | Aspirational maximum input target |
| Form factor | Slightly thicker than a compact handheld radio | Concept only |

## Next priorities

1. Turn the concept into a requirements document with must-have and later-stage features.
2. Benchmark the Pi Zero 2 W against stronger compute options using a real SDR workload.
3. Build a receive-only SDR bench prototype before designing the enclosure.
4. Create a subsystem power budget and RF isolation plan.
5. Confirm regional LoRa requirements and frequency-database licensing.

Update this file when work is demonstrated. Do not mark an item complete based only on plans or untested code.


## Rev B order-readiness update — 2026-11-27

New planning artifacts committed:
- [x] Block-level system schematic (architecture only; not an electrical schematic).
- [x] Preliminary BOM worksheet (candidate/TBD entries; not an orderable BOM).
- [x] PCB order-readiness work plan and explicit release gates.

Still not completed:
- [ ] Exact component selection and verified manufacturer part numbers.
- [ ] Complete electrical schematic and KiCad project.
- [ ] Board outline based on actual internal mechanical dimensions.
- [ ] Routed PCB, ERC/DRC and mechanical review.
- [ ] Gerbers, drill, final BOM and CPL.

**Manufacturing status remains NOT READY TO ORDER.** Do not upload placeholder or guessed files to PCBWay.

## Firmware / one-click web update requirements — 2026-11-27

- [x] Document desired browser-based firmware update experience.
- [x] Specify signed firmware, integrity checks, board-revision matching, recovery and rollback requirements.
- [x] Add PCB requirements for USB data, boot/recovery, reset and debug access.
- [ ] Select compute SoC and bootloader architecture.
- [ ] Prototype USB bootloader protocol and browser flasher.
- [ ] Implement and test application firmware and recovery path.

The web-flasher document is a requirements specification, not a working flasher. Desktop Chromium is the initial target; iPhone/iPad browser support is not assumed until tested.


## User-confirmed Rev B component-selection targets — 2026-11-27

- [x] Target maximum VHF/UHF transmit output: 15 W, subject to band-specific RF design, thermal validation and regulatory limits.
- [x] Include lower transmit power modes, targeting 5 W and 10 W where supported.
- [x] Removable rechargeable lithium-ion battery pack accepted.
- [x] 2.8-inch touchscreen target confirmed.
- [x] US LoRa operating plan: 902–928 MHz, subject to regional rules and final radio configuration.
- [x] Component-selection and engineering trade studies delegated to the project assistant.
- [x] User clarified that 72 hours means normal field operation, with intermittent/occasional transmission rather than continuous 15 W transmission.
- [ ] Define a representative field-use duty cycle for power budgeting (receive/standby, screen-on time, GNSS, LoRa traffic, and occasional 5/10/15 W transmissions).
- [ ] Size removable battery pack against a 72-hour operational endurance target using measured or defensible subsystem power estimates, reserve margin and thermal limits. Runtime remains a design target until validated on hardware.

These are design targets, not verified performance. The single-integrated-PCB requirement and independent physical TX inhibit remain in force.


## USB-C power input target clarification — 2026-11-27

- [x] Retain USB-C Power Delivery input capability up to 60 W as an aspirational maximum input target.
- [ ] Select and validate the USB-C PD controller, negotiated voltage/current profiles, protection, thermal limits and power-path architecture.
- [ ] Define the battery charging rate separately from the 60 W system input rating. A 60 W USB-C input does not mean the removable battery will charge at 60 W; system loads, conversion losses, cell limits, balancing and thermal constraints determine the safe charge rate.

The 60 W USB-C PD input target does not resolve the separate continuous 72-hour / 15 W transmit energy requirement.


## Component-selection progress — 2026-11-27

- [x] Record 15 W maximum transmit target and 5/10 W lower modes.
- [x] Record 72-hour normal field-use endurance target with intermittent TX.
- [x] Record removable Li-ion pack, 2.8-inch touchscreen, US 902–928 MHz LoRa, 60 W USB-C PD input target and one-PCB constraint.
- [x] Establish preliminary silicon shortlist: AD9361 wideband RFIC, Zynq-7000 ARM+FPGA compute architecture under evaluation (XC7Z020 vs XC7Z035), SX1262 LoRa, and TPS26750 as a 60 W-class USB-C PD sink-controller candidate.
- [ ] Validate exact package variants, lifecycle/availability, reference layouts, power, thermal and mechanical fit.
- [ ] Select HF receive path, VHF/UHF transceiver and 15 W PA/filter chain.
- [ ] Complete power budget, battery charger/power path and 72-hour field-use capacity estimate.
- [ ] Complete remaining component selections and produce detailed KiCad electrical schematic.

The shortlist is an engineering starting point, not a final BOM or manufacturing-ready design.


## Zynq-7035 supporting-circuit architecture — 2026-11-27

- [x] Documented an XC7Z035 support-circuit reference architecture; it is now superseded as the active compute baseline by the XC7Z020 evaluation.
- [ ] Select exact XC7Z020 CLG484 orderable MPN and verify enclosure fit, lifecycle and availability; retain XC7Z035 only if HDL proof requires it.
- [ ] Complete AMD power estimate and regulator/sequence design.
- [ ] Select and validate DDR3L and QSPI flash exact MPNs.
- [ ] Prototype browser-based USB update and recovery; determine whether a service MCU is required.
- [ ] Capture complete KiCad schematic and verify pinout/footprints.
- [ ] Complete RF, battery, thermal and mechanical validation.

Architecture note: [hardware/REV-B-ZYNQ7035-SUPPORT-CIRCUIT-ARCHITECTURE.md](hardware/REV-B-ZYNQ7035-SUPPORT-CIRCUIT-ARCHITECTURE.md).

This is an engineering architecture document only. No complete schematic, routed PCB, Gerbers, final BOM or CPL have been released. Manufacturing status remains NOT READY TO ORDER.


## Compute memory and boot evaluation — 2026-11-27

- [x] Added package-family and memory/boot architecture evaluation; original XC7Z035 package baseline is now superseded by XC7Z020 CLG484 evaluation.
- [x] Identified the ADRV9361-Z7035 DDR3L and QSPI implementation as a reference precedent.
- [ ] Select exact XC7Z020 CLG484 package/suffix after I/O allocation and mechanical fit; use XC7Z035 only if the smaller device fails resource/timing proof.
- [ ] Verify DDR3L exact MPN lifecycle, availability, timing and footprint.
- [ ] Verify QSPI exact MPN, boot compatibility, secure boot and update capacity.
- [ ] Complete DDR topology/termination/length constraints and power estimation.
- [ ] Start KiCad compute-sheet capture after exact pinout and components are approved.

Evaluation document: [hardware/REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md](hardware/REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md).

No complete schematic, routed PCB, Gerbers, final BOM or CPL have been released. Manufacturing remains NOT READY TO ORDER.


## Compute down-select and power feasibility — 2026-11-27

- [x] Reopened XC7Z035 selection against AMD low-power guidance.
- [x] Set XC7Z020 / CLG484 as the primary compute candidate for resource and power evaluation; retain XC7Z035 only as a fallback if a measured HDL resource/timing requirement demands it.
- [x] Added a 72-hour energy-threshold table and mandatory power-state architecture.
- [x] Retained TPS26750 only as a USB-C PD-controller candidate; it is not the battery charger or complete battery power path.
- [ ] Build AD9361 HDL reference design on exact XC7Z020 package and verify LUT/BRAM/DSP/I/O/timing margin.
- [ ] Run AMD XPE on the actual design and compare XC7Z020 vs XC7Z035 power.
- [ ] Measure subsystem power states and representative normal-field-use duty cycle.
- [ ] Select battery pack from measured energy and verified enclosure geometry.
- [ ] Select PA, charger, regulators and power path after RF and battery requirements are quantified.

Engineering note: [hardware/REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md](hardware/REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md).

No exact SoC MPN, battery, PA, charger or regulator is approved. No complete electrical schematic, routed PCB, Gerbers, drill files, final BOM or CPL have been released. Manufacturing remains **NOT READY TO ORDER**.


## DDR3L supply-chain review — 2026-11-27

- [x] Checked the previously referenced Micron MT41K256M16HA-125:E against a distributor listing.
- [x] Found that exact part marked obsolete in the checked DigiKey listing.
- [x] Recorded MT41K256M16TW-107:P as a direct-substitute candidate shown by DigiKey, subject to current Micron datasheet and timing/voltage/package validation.
- [ ] Verify the substitute against the XC7Z020 CLG484 PS DDR controller timing and the exact package pinout.
- [ ] Confirm current lifecycle, temperature grade, manufacturer traceability, reel/assembly supply and price at time of BOM release.

The earlier ADRV9361-Z7035 DDR topology and pin mapping must not be copied into an XC7Z020 CLG484 design. See the updated [compute memory and boot evaluation](hardware/REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md).


## HF receive path evaluation — 2026-11-27

- [x] Confirmed the HF receiver must cover 100 kHz–70 MHz separately from the AD9361.
- [x] Evaluated direct-sampling architecture.
- [x] Set AD9230BCPZ-250 (12-bit, 250 MSPS) as the preferred HF ADC prototype candidate because ADI lists it in production and specifies 434 mW at 250 MSPS.
- [x] Compared AD9643 (14-bit dual ADC, 785 mW at 250 MSPS) as a higher-resolution but higher-power alternative.
- [ ] Validate ADC sample clock, analog front-end, anti-alias filters, gain/attenuation, protection and overload performance.
- [ ] Implement LVDS capture/decimation in the selected Zynq FPGA and prove timing/resource margin.
- [ ] Bench-measure HF sensitivity, dynamic range, spurs, power and thermal behavior before schematic lock.

Evaluation: [hardware/REV-B-HF-RECEIVER-PATH-EVALUATION.md](hardware/REV-B-HF-RECEIVER-PATH-EVALUATION.md). This is a prototype candidate, not a validated receiver or released BOM item.


## Order-readiness release control — 2026-11-27

<badge>HOLD — NOT READY TO ORDER</badge>

- [x] Created a single release definition and manufacturing checklist in [REV-B-ORDER-READINESS-RELEASE-PLAN.md](hardware/REV-B-ORDER-READINESS-RELEASE-PLAN.md).
- [x] Opened [GitHub issue #1](https://github.com/Unstable-Python/OUTPOST/issues/1) to track all release-blocking requirements, RF, compute, power, mechanical, electrical, manufacturing and bring-up evidence.
- [ ] Complete all release-blocking tasks and attach test reports/artifacts before approving fabrication.
- [ ] Generate and validate a single frozen KiCad/Gerber/BOM/CPL release package.

The current project has architecture and evaluation notes, not a complete electrically verified KiCad project or manufacturing package. Do not place a PCBWay fabrication or assembly order from the current files.


## Requirements freeze — 2026-11-27

- [x] Defined 100 kHz–6 GHz as sequential tuning, not simultaneous full-span digitization.
- [x] Defined separate HF (100 kHz–below 70 MHz) and wideband (70 MHz–6 GHz) receive paths for first prototype.
- [x] Set first US transmit frequency baseline to 144–148 MHz and 420–450 MHz, subject to FCC geographic/service restrictions.
- [x] Corrected the maximum RF output target to 15 W, with 5 W and 10 W modes desired where supported.
- [x] Froze the 2.8-inch display target, essential physical controls, single integrated main PCB and independent physical TX lockout requirements.
- [ ] Define per-band TX duty cycle, emissions/harmonics, mismatch response and regional rule data/lockouts.
- [ ] Validate the one-PCB RF isolation, placement, routing and thermal feasibility.
- [ ] Implement and electrically verify the independent hardware TX inhibit.

Requirements baseline: [hardware/REV-B-REQUIREMENTS-FREEZE.md](hardware/REV-B-REQUIREMENTS-FREEZE.md). FCC references for the US band scope are included in that document. These are design definitions, not evidence of RF performance or legal authorization.


## Zynq package and DDR width correction — 2026-11-27

- [x] Compared AMD XC7Z020 package reference platforms.
- [x] Changed the primary package candidate from CLG400 to **CLG484** because AMD's ZC702 reference uses XC7Z020-CLG484 with a 32-bit DDR3 interface and 1 GB memory.
- [x] Recorded CLG400 as a smaller fallback only; AMD's PYNQ-Z2 reference uses CLG400 with 16-bit DDR3 and 512 MB.
- [ ] Verify the exact CLG484 orderable MPN, pinout, I/O banks, speed/temperature grade and enclosure fit.
- [ ] Validate the 2 × x16 4-Gbit DDR3L candidate against the exact CLG484 PS DDR controller configuration and routing.

See [compute memory and boot evaluation](hardware/REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md). The prior CLG400 memory topology is superseded.


## VHF/UHF PA candidate screening — 2026-11-27

- [x] Screened current 15 W-class wideband PA candidates for 144–148 MHz and 420–450 MHz.
- [x] Identified Qorvo QPD1000A as the preferred vendor inquiry candidate (30–1215 MHz, 28 V, 6 × 5 mm QFN, 15 W P3dB class).
- [ ] Obtain complete QPD1000A datasheet/application data; current product page gates datasheet behind Preview notice.
- [ ] Obtain 144–148 MHz and 420–450 MHz load-pull/gain/efficiency/stability data and verify orderability.
- [ ] Design 28 V PA rail, driver, switched output matching, filters, coupler, T/R switching and protection.
- [ ] Validate 15 W output, harmonics, mismatch response, duty cycle and thermal behavior on bench.

Review: [REV-B-VHF-UHF-PA-CANDIDATE-REVIEW.md](hardware/REV-B-VHF-UHF-PA-CANDIDATE-REVIEW.md). QPD1000A is not approved for schematic or production BOM.
