# OUTPOST Rev B — Selected Prototype Baseline

**Date:** 2026-11-27  
**Status:** engineering down-select for schematic capture; not an approved procurement BOM or fabrication release.

The detailed protection and power architecture is in [REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md](REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md). This document is subordinate to that safety specification where they conflict.

## 1. Mechanical and battery decision

The original 140 × 65 × 35 mm envelope is not credible for the requested battery, display, SDR, PA and heat spreader. Set **180 × 100 × 65 mm external** as the temporary CAD planning envelope. It is not a frozen enclosure dimension; the cell bay, PCB, display stack, connectors, antenna ports, insulation and thermal spreader must be modeled before board outline lock.

**Battery topology selected for evaluation: 4S2P Molicel INR-21700-P45B, eight cells.**
- 14.4 V nominal, 16.8 V full charge, 9.0 Ah nominal, 129.6 Wh nominal.
- Molicel product information lists 4.5 Ah typical, 45 A maximum discharge, 21.6 mm maximum diameter and 70.2 mm maximum height.
- Use authentic, matched cells assembled by a qualified pack manufacturer with welded interconnects, pack fuse, insulation, keyed connector, thermistors and safety documentation. No hand-soldered cell assembly.
- Four cells across by two cells thick requires about 86.4 × 43.2 mm raw cross-section before insulation and holder. The selected 100 × 65 mm external cross-section leaves a possible packaging allowance, but the full enclosure CAD must prove fit.
- BQ76952-based 4S monitoring/protection is planned on the integrated main PCB; cell-group sense pins and pack current connections require a keyed, recessed, short-protected connector. The exact pack interface remains a safety-critical design gate.

At 80% usable energy and 90% conversion efficiency, estimated usable system energy is about 93 Wh. For 72 hours, average battery-side load must remain below about 1.29 W. This is not a runtime guarantee. The design needs aggressive standby, scan duty-cycling and display sleep; measured current profiles decide whether the runtime target is feasible.

Cell source: https://www.molicel.com/product/inr-21700-p45b/

## 2. Compute, SDR and memory

**Compute down-select: AMD XC7Z020-1CLG484C candidate.**
- Preferred package for evaluation because the AMD ZC702 reference uses XC7Z020-CLG484 with a 32-bit DDR interface.
- Verify exact orderable suffix, lifecycle/stock, pinout, I/O banks, speed grade, power sequencing, footprint and thermal limits.
- Build the actual AD9361 and HF ADC capture HDL, close timing and run AMD XPE before schematic/layout approval.

**Wideband receive: Analog Devices AD9361BBCZ candidate.**
- Sequential receive tuning 70 MHz–6 GHz, subject to front-end filters and measured performance.
- Do not use its integrated TX path as the amateur FM transmitter; keep the separate narrowband FM chain.
- Requires clock, filters, matching, RF isolation, calibration and HDL/software.

**HF digitizer: Analog Devices AD9230BCPZ-250 candidate.**
- 12-bit, 250 MSPS LVDS ADC for the 100 kHz–below-70 MHz path.
- Requires a complete HF front end, anti-alias filters, attenuation/protection, clock and FPGA decimation. It is not a standalone receiver.

**DDR: two Micron MT41K256M16TW-107:P family candidates.**
- Intended 32-bit / 1 GB configuration.
- Exact full ordering code, temperature grade, lifecycle, speed timing, CLG484 pin compatibility and routing must be confirmed from current Micron documentation before placement.

## 3. VHF/UHF analog FM and PA

**Analog FM transceiver down-select: Beken BK4819 (bare-IC candidate, not yet purchase-approved).** Beken's official product page describes half-duplex analog FM, 18–620 MHz coverage (including 144–148 and 420–450 MHz), 3.0–3.6 V supply, QFN32 4×4 mm package and 7 dBm on-chip PA. The 7 dBm output is only a low-level driver source; it is not the 5/10/15 W PA. Full datasheet, pinout, reference circuit, clock/matching data and traceable authorized supply remain mandatory before pin-level schematic lock. Official page: https://www.bekencorp.com/en/goods/detail/cid/50.html.

**PA candidate: Qorvo QPD1000A — conditional only.**
- Qorvo describes a 30–1215 MHz, 15 W P3dB-class GaN transistor with 28 V drain and 6 × 5 mm package.
- This does not prove 15 W performance at 144–148 or 420–450 MHz. Obtain target-band load-pull, gain, efficiency, stability, bias and thermal data before approval.
- The 4S pack needs a dedicated 28 V PA boost converter. Driver, switched output matching, 2 m / 70 cm harmonic filters, coupler, T/R switching, mismatch protection and thermal spreader are not yet selected.
- If Qorvo cannot provide the required band-specific data, evaluate two band-specific PA stages with published reference designs. Do not guess a matching network.

Qorvo source: https://www.qorvo.com/products/p/QPD1000A

## 4. LoRa and GNSS

- LoRa candidate: Semtech SX1262, bare IC on the main PCB, US 902–928 MHz. Matching, filter, clock, RF switching and coexistence remain open.
- GNSS candidate: Quectel LC76G series soldered on the main PCB. Verify exact variant, supply, package and antenna implementation.

## 5. USB-C PD, charger and BMS

- PD controller candidate: TI TPS26750, configured for a 20 V / 3 A (60 W) USB-C sink contract, subject to TI reference design and connector protection.
- Charger candidate: TI BQ25756, four-switch buck-boost charger supporting 4S Li-ion. First-pass values now documented in `REV-B-CIRCUIT-IMPLEMENTATION-DECISIONS.md`: R_ICHG 26.1 kΩ (~2 A), R_ILIM_HIZ 21.0 kΩ (~2.5 A with 2 mΩ input shunt), 5 mΩ battery shunt, 249 kΩ / 25.1 kΩ FB divider, 1.000 MΩ / 6.98 kΩ / 58.3 kΩ ACUV/ACOV divider, four AONS66614 MOSFETs and 10 µH IHLP76767GZ-01 inductor. At least 80 µF effective input and output capacitance after derating. Exact capacitors, thermal layout and power-path validation remain open.
- BMS candidate: TI BQ76952 configured for 4S, with external charge/discharge FETs, shunt, cell sense filters, balancing, secondary protection and fuse. The exact variant is not released.
- Initial firmware charge-current target is 2 A pack current pending pack vendor approval and thermal validation. This is not a final setting or a substitute for hardware current limits.
- 60 W is input capability, not a 60 W cell charge-rate target.

## 6. Explicit decisions

- Keep one integrated main PCB; no plug-in radio or compute modules.
- Use a separate HF receiver path below 70 MHz and AD9361 receive path from 70 MHz to 6 GHz.
- Keep the conventional analog FM transmitter physically separate from SDR receive circuitry.
- Hardware TX lockout, watchdog, thermal, overcurrent, VSWR and BMS fault inputs gate both RF drive and PA supply.
- Reset, brownout, bootloader, recovery and firmware update all default to TX disabled.
- Use 4S2P P45B as a pack evaluation target, not as an approved battery assembly.
- Defer the analog FM transceiver selection until genuine component documentation and traceable supply are obtained.
- Validate both Mitsubishi modules at the 15 W operating point, including efficiency, temperature, harmonics, spurious emissions and VSWR behavior.
- Do not fabricate until full KiCad schematic, board, ERC/DRC, footprint verification, thermal/RF review and test evidence exist.

## 7. Next engineering sequence

1. Freeze enclosure CAD around the 4S2P cell geometry and 2.8-inch display stack.
2. Obtain vendor application data for the FM transceiver and QPD1000A; otherwise down-select documented alternates.
3. Complete BQ76952 4S protection and BQ25756 charger reference implementation with exact external FETs, shunts, fuse, secondary protection and connector.
4. Complete 28 V PA power sizing from measured target-band PA efficiency and duty cycle.
5. Build Zynq CLG484 + AD9361 + AD9230 reference HDL and power estimates.
6. Capture actual KiCad electrical sheets using manufacturer symbols, footprints and pin maps.
7. Run ERC/DRC, SI/PI/RF/thermal review, mechanical fit and lab bring-up.

**Manufacturing remains HOLD — NOT READY TO ORDER.**
