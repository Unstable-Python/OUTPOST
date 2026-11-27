# OUTPOST Rev B — Compute Down-Select and 72-Hour Power Feasibility

**Date:** 2026-11-27  
**Status:** engineering decision note; no electrical schematic or orderable BOM released.

## 1. Decision: reopen the XC7Z035 selection

The previous compute shortlist treated XC7Z035 as the lead candidate because the Analog Devices ADRV9361-Z7035 demonstrates an AD9361 + Zynq-7035 implementation. That is a useful functional precedent, but it is not sufficient justification for a battery-powered handheld.

AMD's current Zynq-7000 Technical Reference Manual (UG585, v1.15, 2026-02-06) explicitly advises selecting Zynq-7010/7020 dual-core devices or smaller single-core devices for low-power applications, notes that shutting down the PL can dramatically reduce power, and directs designers to the Zynq-7000 Xilinx Power Estimator (XPE) for device-specific estimates.

**New primary candidate for evaluation: XC7Z020, CLG484 package family. CLG400 is retained only as a smaller fallback if the 16-bit DDR / 512 MB memory tradeoff is explicitly accepted.**  
**XC7Z035 is demoted to a fallback only if the actual FPGA design cannot fit the 7Z020.**

Reasons:
- XC7Z020 has 85K logic cells and is available in CLG400 and CLG484 packages; CLG484 is selected as the first package to evaluate because it has a direct 32-bit DDR3 reference design.
- A 7Z020 can host a Linux-capable dual Cortex-A9 processing system and programmable logic for the AD9361 interface, subject to resource/timing proof.
- The 7Z035's much larger PL resource budget has not yet been justified by an HDL utilization report and brings package, power, thermal and escape-routing penalties.
- This is a down-select for engineering evaluation, not a final MPN approval. The exact speed/temperature suffix, silicon revision, pinout, lifecycle and real distributor stock must be checked before footprint lock.

Do not use a generic 7Z020 symbol or footprint. Download the exact AMD package pinout and land-pattern data for the chosen orderable part. CLG400 and CLG484 are not interchangeable footprints.

## 2. Compute proof required before schematic freeze

The 7Z020 recommendation is valid only if a resource estimate and implementation demonstrate sufficient margin for:
- AD9361 LVDS/CMOS interface, DMA and timing closure.
- Required receive-channel processing and FFT/spectrum display workload.
- Linux PS, memory controller, interrupts and peripheral interfaces.
- GPIO/SPI/I2C/UART, display, audio, GNSS, LoRa and service interfaces.
- Hardware transmit-inhibit status/control and fault reporting.
- Future timing/resource margin; do not target near 100% LUT/BRAM/DSP utilization.

Required evidence:
1. Build the AD9361 HDL reference design against the exact 7Z020 device/package.
2. Record LUT, FF, BRAM, DSP, clocking and I/O-bank utilization.
3. Run timing analysis and confirm all required interfaces close at the intended sample rates.
4. Run AMD XPE using the actual PS/PL clocks, utilization, DDR interface and I/O loads.
5. Compare XPE estimates for 7Z020 and 7Z035 under the same workload.
6. Revert to 7Z035 only if the 7Z020 fails a documented functional/resource/timing requirement and the thermal/power analysis still passes.

## 3. 72-hour endurance is an average-power requirement

The user clarified that 72 hours means normal field use with occasional transmission, not continuous 15 W RF output. The exact workload profile is not yet measured. Therefore, do not claim 72-hour runtime from a guessed battery size.

The required usable battery energy follows directly from average system power:

| Average battery-side load | Energy for 72 hours |
|---:|---:|
| 0.25 W | 18 Wh |
| 0.50 W | 36 Wh |
| 0.75 W | 54 Wh |
| 1.00 W | 72 Wh |
| 1.50 W | 108 Wh |
| 2.00 W | 144 Wh |
| 3.00 W | 216 Wh |
| 5.00 W | 360 Wh |

These values are energy arithmetic, not OUTPOST measured consumption. Usable pack energy must be higher than the table's value to account for conversion losses, battery reserve, aging, temperature and cutoff limits.

For perspective, a 50 Wh nominal pack with 85% usable energy would provide 42.5 Wh. Over 72 hours, that permits only about 0.59 W average battery-side load. A 1 W average load requires 72 Wh usable before reserve/aging margin.

This makes power-state architecture mandatory:
- An always-on low-power supervisor manages battery state, wake events, physical TX inhibit and safe shutdown.
- The Zynq/FPGA is not assumed to remain fully active continuously; evaluate complete power gating and restart time.
- AD9361, HF receive chain, display/backlight, GNSS and audio stages need independently controlled power domains where their datasheets permit.
- LoRa receive/listen scheduling and GNSS update rate must be configurable.
- Display brightness and timeout must be controlled.
- Transmit PA is enabled only during authorized PTT and only while independent hardware interlocks are satisfied.
- Measure startup energy and wake latency; repeated power cycling must not corrupt QSPI or user settings.

If the measured field profile cannot stay within the energy available in the actual enclosure, the correct response is to change the duty profile, increase battery volume, use a removable extended pack, or relax the runtime target—not to hide the shortfall in the BOM.

## 4. Transmit power and thermal gate

The 15 W value is RF output power, not battery input power. PA DC input is higher than RF output because of efficiency losses, and regulator losses and the rest of the device add to it. The selected PA's efficiency, supply voltage, band, harmonic filtering, thermal resistance, allowed duty cycle and antenna mismatch behavior must be evaluated before the PA and battery are frozen.

No 15 W PA has been selected. The AD9361 is a low-level transceiver and is not the final 15 W output stage.

The first PCB must include a hardwired TX-enable path that defaults disabled on reset, brownout, boot failure, firmware update, thermal fault and watchdog fault. The UI's receive-only mode is not a substitute for this circuit.

## 5. USB-C PD decision

Retain TPS26750 as a **PD-controller candidate**, not as the charger or complete power-path solution. TI currently lists TPS26750 as ACTIVE and describes USB PD 3.2 / EPR support. It provides PD negotiation and managed Type-C power-path features, but the battery charger, cell protection/BMS, power-path topology, current sensing and thermal design remain separate selections.

The 60 W input target should be implemented as a supported negotiated profile (for example, 20 V × 3 A if the selected source/cable profile supports it), not as a promise that the battery itself charges at 60 W. Choose the charger and pack first, then set the permitted PD profiles and charge current to the actual safe limits.

## 6. Immediate design tasks

1. Down-select compute to XC7Z020 CLG484 for reference-design/resource evaluation; keep XC7Z035 as a fallback.
2. Obtain the official 7Z020 CLG484 pinout, package drawing, datasheet and land pattern.
3. Build the AD9361 reference HDL on 7Z020 and produce a utilization/timing report.
4. Run AMD XPE for the actual PS/PL configuration; do not use a generic board-power estimate.
5. Create a battery-side power budget for OFF, standby, monitoring, scan, GNSS/map use, LoRa traffic, audio receive and 5/10/15 W TX events.
6. Measure a representative field profile on bench hardware and convert it to usable Wh with reserve.
7. Confirm the pack geometry against the actual internal enclosure, including cell holder, BMS, insulation, contacts, fuse and thermal spacing.
8. Select the battery charger/power-path controller after the pack topology and charge current are known.
9. Only then lock the SoC, memory, regulators, battery and PCB outline.

## 7. Sources

- AMD UG585, Zynq-7000 SoC Technical Reference Manual, v1.15 (2026-02-06): https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM
- AMD Xilinx Power Estimator: https://www.amd.com/en/products/adaptive-socs-and-fpgas/technologies/power-efficiency/power-estimator.html
- AMD Zynq-7000 package/device pinout files: https://www.amd.com/en/developer/resources/adaptive-socs-and-fpgas/package-pinout-files/zynq-7000-package-device-pinout-files.html
- Analog Devices AD9361 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/ad9361.pdf
- TI TPS26750 product page: https://www.ti.com/product/TPS26750

## 8. Release status

No compute MPN, battery pack, PA, charger or regulator is approved for production. No KiCad electrical schematic, routed PCB, Gerbers, drill files, final BOM or CPL are released. Manufacturing remains **NOT READY TO ORDER**.


## Package correction — 2026-11-27

The earlier CLG400-first recommendation is superseded. AMD's ZC702 uses XC7Z020-CLG484 with a 32-bit DDR3 interface and 1 GB. AMD's PYNQ-Z2 uses XC7Z020-CLG400 with 16-bit DDR3 and 512 MB. Because OUTPOST's current memory target is 1 GB with a 32-bit interface, **CLG484 is now the primary package candidate**. CLG400 remains a possible fallback only if the project accepts a narrower DDR interface and the corresponding memory-capacity/bandwidth tradeoff.

References:
- ZC702 XC7Z020-CLG484, 32-bit DDR3: https://docs.amd.com/api/khub/documents/V~m~5EUly0QvZEUAqEyKHQ/content
- PYNQ-Z2 XC7Z020-CLG400, 16-bit DDR3 / 512 MB: https://www.amd.com/en/corporate/university-program/aup-boards/pynq-z2.html
- Package pinout matrix: https://www.amd.com/en/developer/resources/adaptive-socs-and-fpgas/package-pinout-files/zynq-7000-package-device-pinout-files.html
