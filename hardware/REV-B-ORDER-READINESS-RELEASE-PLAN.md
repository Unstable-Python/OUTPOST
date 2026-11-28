# OUTPOST Rev B — Order-Readiness Release Plan

**Revision:** B engineering baseline  
**Date:** 2026-11-27  
**Release state:** **HOLD — NOT READY TO ORDER**  
**Tracking:** https://github.com/Unstable-Python/OUTPOST/issues/1

## 1. What “ready to order” means

OUTPOST is ready for a PCB fabrication and assembly order only when this repository contains, for one frozen hardware revision:
- A complete native KiCad project with schematic and PCB files.
- Exact manufacturer part numbers, approved symbols and footprints.
- Schematic ERC report with no unresolved errors and reviewed warnings.
- Routed PCB, board outline, mounting holes, copper/stack-up and impedance constraints.
- PCB DRC report with no unresolved errors and reviewed exceptions.
- Verified footprint-to-datasheet/package drawing checks.
- Gerber X2 (or agreed format), plated and non-plated drill, board/fabrication drawing and stack-up notes.
- BOM with manufacturer MPN, quantity, designator, approved alternates, sourcing notes and lifecycle check.
- CPL/pick-and-place file, assembly drawings and polarity/orientation notes.
- Revision identifier and SHA-256 manifest for the exact order package.
- Mechanical fit review and design review sign-off.

An architecture note, schematic screenshot, un-routed board, generic BOM, empty Gerber folder or placeholder CPL does not meet this definition.

## 2. Frozen user requirements

- Handheld rugged radio form factor, familiar standard-radio proportions.
- Temporary external enclosure CAD planning envelope 180 × 100 × 65 mm; this is not frozen and is not the PCB outline. It was increased to accommodate the 4S2P 21700 battery geometry and must be verified in CAD.
- 2.8-inch touchscreen with essential physical controls usable if the screen fails.
- One integrated PCB; no daughterboards or plug-in radio modules.
- Receive tuning target 100 kHz–6 GHz. This is a tuning range, not a promise of simultaneous full-span digitization or uniform performance.
- Separate HF receive path for 100 kHz–70 MHz because AD9361 receive starts at 70 MHz.
- Separate VHF/UHF amateur transmitter, maximum target 15 W RF output, with 5 W and 10 W modes where supported.
- LoRa US 902–928 MHz, GNSS/navigation, audio and weather-alert capability.
- Removable rechargeable lithium-ion battery pack.
- 72 hours of normal field use with occasional transmission; not 72 hours of continuous transmit.
- USB-C PD input target up to 60 W. This is a source/input capability, not a promise of 60 W cell charge rate.
- Independent physical transmit inhibit; default safe/receive-only during boot, fault and firmware recovery.

## 3. Architecture candidates — not approved BOM

| Function | Current candidate | Release condition |
|---|---|---|
| Main compute | AMD Zynq-7000 XC7Z020, CLG484 evaluation candidate | HDL build, resource/timing proof, XPE, exact orderable suffix and pinout |
| Higher-headroom compute fallback | XC7Z035 | Use only if evidence shows XC7Z020 cannot meet requirements and power/thermal still pass |
| 70 MHz–6 GHz SDR | AD9361 | Complete RF support design, clocks, filters, matching, isolation and measured performance |
| 100 kHz–70 MHz HF ADC | AD9230BCPZ-250 prototype candidate | AFE, clock, alias filtering, LVDS capture, FPGA timing and bench RF tests |
| LoRa | SX1262 candidate | Full 902–928 MHz matching/filter/antenna design and coexistence tests |
| USB-C PD | TPS26750 candidate | PD configuration plus separate battery charger/power path/BMS |
| DDR3L | MT41K256M16TW-107:P candidate | Current Micron datasheet, controller timing, package/stack-up and lifecycle validation |
| Boot storage | QSPI capacity TBD | Signed A/B image size calculation, recovery and wear/lifecycle review |
| VHF/UHF TX | Not selected | Band-specific transceiver/driver/PA/filter/T/R design and measured 15 W performance |

No candidate in this table should be purchased in production quantities until its exact MPN, package, lifecycle, supply and design compatibility are checked.

## 4. Critical technical gates

### 4.1 Define receive performance

The 100 kHz–6 GHz statement must be translated into bands, modes, bandwidths, sensitivity, selectivity, blocker tolerance and whether reception is sequential or simultaneous. A single ADC cannot digitize the entire 6 GHz span directly. AD9361 covers 70 MHz–6 GHz receive; the proposed HF ADC covers a separate lower band but requires its own RF front end and FPGA processing.

### 4.2 Complete transmit design

AD9361 is not the 15 W PA. Select the VHF/UHF transceiver and PA path, band coverage, matching, driver, output filtering, directional coupler/detector, T/R switch, protection and heat spreading. Validate output power, harmonics/spurious emissions, stability, mismatch response and thermal duty cycle per band. The transmitter must be hardware-inhibited on reset, fault, boot failure, recovery/update and thermal fault.

### 4.3 Prove compute

Build the actual AD9361 HDL and HF ADC capture design on the selected XC7Z020-CLG484 package. Report LUT/FF/BRAM/DSP/clock/I/O utilization, timing closure and DDR constraints. Run AMD XPE using the real clocks, IO and utilization. Do not copy XC7Z035 or CLG400 package pin maps or DDR layouts into the CLG484 design.

### 4.4 Prove battery runtime

72-hour endurance is an average-power and energy requirement. For example, 0.5 W average requires 36 Wh; 1 W requires 72 Wh; 2 W requires 144 Wh, before reserve and aging margin. Build a state-by-state power budget, measure representative normal-field-use duty cycle, and select the removable pack from measured usable energy, peak current, cell temperature and enclosure volume.

### 4.5 Separate USB PD from charging

TPS26750 is a PD controller with power-path features, but the actual cell charger, cell protection/BMS, balancing if applicable, fuel gauge, current/voltage/temperature sensing and system power path must be designed separately. A 60 W input profile does not authorize 60 W charging unless the cell configuration, charger, wiring and thermal design support it.

### 4.6 Prove mechanical fit and RF isolation

Derive the actual PCB outline from the internal cavity and component dimensions. The 180 × 100 × 65 mm CAD planning profile is not the PCB outline and is not a validated enclosure. The 140 × 65 × 35 mm profile is retained only as historical comparison geometry. Check the display stack, FPC bend radius, battery, connectors, mounting bosses, RF shields, PA heat path and antenna spacing. Print a fit prototype before board release.

## 5. Manufacturing release checklist

- [ ] Requirements and supported band/mode matrix frozen.
- [ ] Exact MPNs and lifecycle/sourcing checked.
- [ ] Complete electrical schematic captured in KiCad.
- [ ] ERC clean and schematic peer-reviewed.
- [ ] Board outline and stack-up frozen from measured mechanical model.
- [ ] Placement and routing complete.
- [ ] High-speed DDR/LVDS/USB and RF routing reviewed.
- [ ] DRC clean and reviewed.
- [ ] Footprints independently compared to manufacturer drawings.
- [ ] Thermal and power review complete.
- [ ] Mechanical fit check complete.
- [ ] Gerbers and drill files generated from the frozen board revision.
- [ ] BOM, approved alternates and CPL generated from the same revision.
- [ ] Assembly drawing, polarity notes and fabrication notes generated.
- [ ] SHA-256 manifest created and outputs re-opened/validated.
- [ ] PCB manufacturer quote reviewed for stack-up, tolerances and assembly substitutions.
- [ ] Prototype bring-up plan and test fixtures prepared.
- [ ] Final release review approved.

## 6. Known release blockers

The repository currently contains design/evaluation documents, not a completed and validated KiCad electrical design and manufacturing package. The RF/battery/safety circuit architecture is now documented in [REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md](REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md), and a preliminary BOM has been rebuilt. The analog FM transceiver, PA target-band proof, PA driver/28 V converter, external BMS FETs/fuse/secondary protector, charger power-stage parts, full RF front ends, exact compute/memory implementation, display and mechanical CAD remain unresolved. There are no released Gerbers, drill files, final BOM or CPL.

Track all tasks and evidence in GitHub issue #1. Do not close the issue or change this document to READY until the complete artifacts and reviews exist.

## 7. Authoritative starting references

- AMD Zynq-7000 TRM UG585: https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM
- AMD Zynq-7000 package pinout files: https://www.amd.com/en/developer/resources/adaptive-socs-and-fpgas/package-pinout-files/zynq-7000-package-device-pinout-files.html
- AD9361 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/ad9361.pdf
- AD9230 product/datasheet: https://www.analog.com/en/products/ad9230.html
- TPS26750 product and datasheet: https://www.ti.com/product/TPS26750
- SX1262 datasheet: https://www.semtech.com/products/wireless-rf/lora-connect/sx1262

## 8. Release statement

**OUTPOST Rev B is not ready to order.** The work required to reach that state is tracked in issue #1. Do not submit any current repository file as a fabrication package.


## Package reference correction

The active package candidate is XC7Z020-CLG484, not CLG400. AMD's ZC702 provides a 32-bit DDR3 / 1 GB reference on CLG484. CLG400 is a smaller 16-bit DDR3 / 512 MB reference on PYNQ-Z2 and is now a fallback only. See the updated compute-memory evaluation before any schematic pin assignment.


## Circuit architecture update — 2026-11-27

See [selected prototype baseline](REV-B-SELECTED-PROTOTYPE-BASELINE.md), [RF/battery/safety circuit design](REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md), [updated block schematic](REV-B-BLOCK-SCHEMATIC.md) and [preliminary BOM](REV-B-PRELIMINARY-BOM.csv). The 4S2P P45B pack is a design candidate only; 4S BMS, charger, PD and PA protection topologies are specified, but exact external FETs, shunts, fuse, secondary protector, power-stage values and RF matching are not yet approved. No KiCad electrical schematic or PCB has been created. Manufacturing remains HOLD.
