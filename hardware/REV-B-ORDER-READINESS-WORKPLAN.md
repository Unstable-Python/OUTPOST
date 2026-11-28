# OUTPOST Rev B — Order-Readiness Work Plan

**Updated:** 2026-11-27  
**Current disposition:** Engineering definition in progress. NOT ready to order.

This document converts the current concept into a controlled path toward a PCBWay fabrication and SMT-assembly order. It deliberately distinguishes design outputs that can be authored now from inputs that must be measured, selected or verified before manufacturing files can be released.

## 1. Non-negotiable requirements carried forward

- One integrated PCB for all electronic subsystems. No daughterboards or plug-in radio modules without explicit user approval.
- Rugged vertical handheld-radio form factor; superseding CAD planning profile 180 × 100 × 65 mm. The 140 × 65 × 35 mm profile is historical comparison geometry only.
- 2.8-inch touchscreen target, plus tactile essential controls.
- Side PTT and independent physical transmit lockout. Lockout must electrically inhibit the transmitter, default disabled at power-up/reset/fault, and cannot be overridden by firmware.
- Receive target 100 kHz–6 GHz using separate HF and higher-frequency receive sections on the same PCB. This is a coverage target, not a guarantee of uniform sensitivity or simultaneous full-span reception.
- Separate VHF/UHF transmit chain, LoRa, GNSS, compute, audio, battery/power management.
- User experience target: assembled PCB arrives populated; user installs it, connects documented external parts, and loads/configures software.

## 2. Architecture decisions that should be frozen for the first order

| Area | Rev B planning decision | Why / remaining verification |
|---|---|---|
| PCB count | One rigid integrated PCB | User requirement; board outline and stack-up still need mechanical/RF review |
| Receive | Dedicated HF receiver path plus wideband SDR path | Necessary because AD9361-class parts start at 70 MHz, not 100 kHz |
| SDR candidate | AD9361 only as a candidate for 70 MHz–6 GHz | Confirm bandwidth, interface, clocks, supply, thermal design and availability before schematic capture |
| LoRa | SX1262 candidate for US 902–928 MHz | Select matching network, antenna, filters and legal power configuration |
| TX | Separate VHF/UHF transceiver and PA section | Exact bands, output power and duty cycle must be specified; no PA selected yet |
| TX safety | Physical series/interlock gate on PA enable or equivalent hardware control | Must be independent of UI/firmware and tested under reset/fault |
| Compute | Soldered-down SoC, not a plug-in compute module | Preserves one-PCB requirement; select only after SDR processing/interface workload is benchmarked |
| Battery | Removable protected pack with documented cell configuration | Do not select cells/charger until peak current, runtime and thermal budget are known |
| USB-C | PD sink and controlled power-path | 60 W is an input target, not a cell charge-rate specification |
| Mechanical | Enclosure envelope only; no PCB dimensions inferred from external dimensions | Need cavity, wall, boss, display, battery and connector measurements |

## 3. Order-blocking inputs

These are not cosmetic details. Guessing them can produce a board that is unsafe, nonfunctional or impossible to assemble.

1. **Transmit definition:** exact amateur bands to support, target output power, and maximum transmit duty cycle. The 20 W concept is not accepted as a validated continuous rating.
2. **Compute/SDR workload:** desired receive bandwidth/channelization and whether scanning or simultaneous reception is required. These determine compute, memory, data interfaces and power.
3. **Battery:** chemistry, cell count/format, desired runtime and acceptable pack dimensions.
4. **Mechanical stack:** actual display module, battery, connectors, antenna connectors, control hardware, PCB mounting points and internal cavity.
5. **RF architecture:** selected HF receiver, SDR IC, VHF/UHF transceiver/PA, RF switches, filters, clocking and vendor reference designs.
6. **Manufacturing:** verified footprints, lifecycle/availability, assembly package constraints, thermal relief and test access.

## 4. Required calculations before layout

- Power tree and peak-current table for receive, scan, LoRa TX, VHF/UHF TX, charging and fault states.
- Battery discharge and runtime estimates using selected cells and realistic duty cycles.
- PA efficiency, dissipation, heatsinking/spreading and enclosure temperature rise.
- RF link budget and antenna/matching/filter loss budget for each band.
- Receiver blocker/overload analysis and isolation from the transmitter.
- USB-C PD input, charger thermal and battery charge-current limits.
- PCB stack-up, controlled-impedance trace widths, return paths, via strategy and shield-can placement from the selected RF IC vendor guidance.

## 5. PCBWay release package

The order is released only when all of the following exist and pass review:

- Native KiCad project with complete schematic and assigned verified footprints.
- Routed PCB with final board outline, mounting holes and mechanical keep-outs.
- Fabrication Gerbers and plated/non-plated drill files.
- BOM containing manufacturer, exact MPN, quantity, footprint, approved sourcing and alternates.
- CPL/centroid file with verified rotations and side assignments.
- Assembly drawing, stack-up and fabrication notes.
- ERC and DRC reports with no unexplained errors.
- Mechanical fit check against the actual enclosure CAD.
- Bring-up plan covering power rails, boot, RF receive paths, LoRa, GNSS, audio, hardware TX inhibit, PA thermal behavior and fault shutdown.

## 6. Work that can proceed immediately

- Complete the written requirements and interface-control document.
- Develop the enclosure around actual purchasable display, battery and connector envelopes.
- Build a candidate-part comparison with datasheet links and lifecycle/availability checks.
- Produce a proper KiCad symbol/footprint library and schematic only after the component set is defensible.
- Prototype critical RF/power sections on bench evaluation hardware if needed before committing the integrated PCB.

## 7. Explicit no-fabrication rule

Do not fabricate placeholder Gerbers, guessed footprints, generic BOM entries or a CPL with invented rotations. The current preliminary BOM intentionally marks unresolved parts as TBD. PCBWay quote links are useful only after the design package represents a real, reviewed board.

## 8. Completion criteria

The project is “ready to order” only after the complete PCBWay package above is generated and independently checked. A quote or successful upload is not proof that the board works; the first assembled prototype still requires electrical bring-up, RF alignment/calibration as applicable, safety testing and field validation.


## 9. Firmware and web-flashing is a first-class design requirement

See [firmware/REV-B-WEB-FLASHER-AND-UPDATE-REQUIREMENTS.md](../firmware/REV-B-WEB-FLASHER-AND-UPDATE-REQUIREMENTS.md). The PCB must reserve a data-capable USB-C path, recovery/boot entry, reset and debug/test access. The compute/bootloader selection must support signed updates and recoverable installation. A browser-based updater is the target, but browser/OS support must be tested; iPhone Safari support is not assumed. Firmware updates must never override the independent physical TX inhibit.
