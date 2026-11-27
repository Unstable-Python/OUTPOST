# OUTPOST Rev B — Zynq-7035 Supporting Circuit Architecture

**Status:** schematic-entry engineering definition; not a released schematic, verified BOM, or fabrication design.  
**Date:** 2026-11-27  
**Lead compute candidate:** AMD/Xilinx Zynq-7035 (XC7Z035), package/speed/temperature suffix TBD.  
**Architecture constraint:** one integrated PCB; no compute or RF daughterboards.

## 1. Design intent and important limits

This document defines the supporting circuit blocks required around the XC7Z035. It deliberately does not invent a complete pin map, exact regulator MPNs, resistor values, DDR routing lengths, or a production footprint. Those must be derived from the exact AMD package pinout, power estimator, reference schematics, selected memory datasheets, and the final board stack-up.

The Zynq-7035 is a substantial device. The Analog Devices ADRV9361-Z7035 is a useful architectural precedent: it combines the Zynq-7035 with AD9361, uses DDR3L memory, QSPI flash, and carefully designed power rails. It is a 100 × 62 mm module and reports typical power below 5 W for its module configuration. This precedent demonstrates technical compatibility, not that the same circuit will fit OUTPOST's smaller handheld enclosure or meet its power budget.

The Zynq-7035 selection remains conditional on package fit, power, thermal dissipation, lifecycle and availability. The XC7Z035 package is a major mechanical constraint; check the actual package drawing and PCB escape routing against the internal enclosure before committing.

## 2. Proposed compute subsystem

### U1 — XC7Z035

- Use the exact device/package ordering code only after comparing FBG676/FFG676/FFG900 options, speed grade and temperature grade.
- Prefer the smallest package that exposes the required PS DDR/MIO and enough PL I/O for the AD9361 LVDS interface, control buses, display, audio, LoRa, GNSS and expansion.
- Do not assume all package variants expose identical I/O or transceiver resources.
- Create the KiCad symbol from the official package pinout; validate every bank voltage and pin assignment against AMD UG865 and the selected device datasheet.
- Keep the PS DDR pins and dedicated PS power pins exactly as specified; do not route DDR through PL fabric.

### U2/U3 — DDR3L memory

**Baseline to evaluate:** two x16 DDR3L devices, 1.35 V, forming a 32-bit interface; 1 GB total is the reference-platform precedent (two 256M × 16 devices). The final density may be reduced only after Linux, UI, map cache and SDR processing memory requirements are benchmarked.

- Use the Zynq hard PS DDR controller and dedicated DDR pins.
- Follow AMD UG933/UG586 topology, byte-lane grouping, fly-by command/address routing, DQS/DQ matching, termination, VREF and VTT requirements.
- Include the memory-specific ZQ resistor and decoupling exactly per the selected DDR3L datasheet.
- Route DDR on a controlled-impedance stack-up with length matching and package flight-time compensation.
- Do not copy lengths or resistor values from another board without recalculation for the selected package, memory and stack-up.
- Provide test access/bring-up support where practical; DDR calibration and memory diagnostics are mandatory prototype tests.

### U4 — QSPI boot flash

- Start with a 256-Mbit (32-Mbyte) QSPI NOR candidate, matching the ADRV9361-Z7035 precedent.
- Connect to the selected PS QSPI MIO pins; include the required boot-mode strap configuration and reset behavior.
- Confirm voltage compatibility, supported QSPI width/frequency, erase/program endurance, temperature grade, lifecycle and secure-boot compatibility from the flash datasheet.
- Reserve separate, versioned image regions for bootloader/FSBL, FPGA bitstream, Linux image, device tree, recovery image and configuration. Final partition sizes must be determined from actual image sizes.
- Provide a protected recovery/update strategy and power-fail-safe metadata scheme; do not assume a raw browser upload directly to the Zynq BootROM.

## 3. Power tree and sequencing

Use a dedicated PMIC / multi-rail regulator solution only after calculating the XC7Z035 rail currents from the exact device power estimator, implemented PL utilization, clock rates, DDR load and ambient temperature.

At minimum, create separately filtered/regulator outputs for:
- VCCINT and VCCBRAM (core/BRAM rails; exact voltage per device datasheet).
- VCCPINT and other PS core rails as specified.
- VCCAUX / VCCO auxiliary rails.
- Each PL I/O bank VCCO, matched to the bank's assigned interfaces.
- DDR3L VDD/VDDQ at 1.35 V, plus DDR VTT and VREF termination supply.
- Any required analog, transceiver and reference rails for the chosen package/device.
- 3.3 V, 1.8 V and lower-voltage system rails for peripherals as their datasheets require.

Power sequencing is not optional. Implement the AMD-specified rail order, ramp, monotonicity, power-good and reset behavior. Use supervisor/enable logic so PS_POR_B and PS_SRST_B remain asserted until all required rails and clocks are valid. Verify the exact rail list and sequencing from the XC7Z035 datasheet and UG to avoid carrying over an incorrect generic Zynq rail table.

Place local high-frequency decoupling at every power pin group per AMD guidance, with bulk capacitance at regulator outputs and near load clusters. Review regulator stability with the actual capacitor derating, layout and load transient profile. Keep noisy PA and switch-mode converter current loops away from RF receive and reference-clock sections.

## 4. Clocking, reset, configuration and debug

- Provide the required PS reference clock on PS_CLK with frequency, tolerance, jitter and oscillator type per AMD documentation.
- Provide dedicated low-jitter reference clocking for the AD9361 and any RF synthesizer requirements; do not derive RF reference clocks from a noisy switching node.
- Provide an FPGA/PL clocking plan based on actual HDL timing constraints.
- Include PS_POR_B, PS_SRST_B, INIT_B/DONE and relevant configuration signals as required by the exact device.
- Include accessible JTAG signals (TCK/TMS/TDI/TDO plus required reset/reference pins) on a compact service connector or test pads.
- Add safe boot-mode straps with defined default states and a service override that cannot be triggered accidentally in normal field use.
- Provide reset supervision and brownout behavior that prevents corrupted flash writes and uncontrolled RF transmission.

## 5. USB-C, firmware update and recovery

USB-C has two separate jobs and must be designed as separate functions:
1. USB-C PD sink negotiation for up to 60 W system input (controller, CC protection, VBUS protection, current-rated connector/cable path and power-path controller).
2. USB data connectivity for browser-based update, debug and service.

The 60 W PD controller is not the battery charger and does not itself provide a firmware flasher. The battery charger current is limited by the selected cell pack, temperature, BMS and thermal design.

**Firmware update architecture to prototype before PCB freeze:**
- Connect the USB 2.0 data pair from the USB-C receptacle to a supported Zynq PS USB interface or a dedicated USB-capable service controller, after checking the selected USB-C/PD controller's data-path behavior.
- Keep a dedicated JTAG service path for first-article bring-up and unbricking.
- Evaluate a dedicated USB service MCU as the browser-facing updater/recovery controller. It must have a documented way to write/verify the Zynq boot flash, enforce signed-image checks, verify board revision, and recover safely after interrupted updates. The exact MCU and flash-bus arbitration are open design items.
- Do not claim WebUSB/WebSerial compatibility until a working browser prototype has been tested on desktop Chromium.
- Use A/B image slots or another power-fail-safe update scheme if flash capacity and boot architecture allow. Preserve user settings separately from firmware.
- Firmware must boot into receive-only / transmit-inhibited state after update or recovery. A physical hardware transmit inhibit must remain independent of application software.

**Important Zynq-7000 limitation to resolve:** Zynq-7000 boot and configuration modes documented in UG585 include QSPI, SD, NAND/NOR and JTAG. Do not assume the modern USB DFU workflow of a newer SoC exists on this device. Prove the selected USB update path and secure-image chain on an evaluation setup before finalizing the connector and service-MCU architecture.

## 6. AD9361 interface and RF partition

- Place AD9361 close to its RF matching/filtering network and RF connector/antenna switching region.
- Connect the AD9361 digital interface to a dedicated PL I/O bank with correct bank voltage, LVDS termination, clock/data timing and matched routing per ADI reference design.
- Include SPI control, enable/reset, calibration and status signals.
- Provide a low-jitter reference clock with an appropriate distribution/termination strategy.
- Separate receive-sensitive analog rails from FPGA core and PA switching currents; use RF partitioning, shielding provisions and continuous ground reference.
- The AD9361 covers 70 MHz–6 GHz only. Retain a separate HF receiver path for the required 100 kHz–70 MHz range.
- The AD9361 is not a 15 W power amplifier. Its RF output must feed a separately selected, band-specific transmit chain, filters, protection and hardware TX inhibit.

## 7. Required support circuitry and design outputs

| Refdes block | Function | Schematic status |
|---|---|---|
| U1 | XC7Z035 SoC | Pinout/package TBD |
| U2/U3 | DDR3L x16 × 2 baseline | Exact MPN TBD |
| U4 | QSPI NOR boot flash | Exact MPN TBD |
| U5… | Multi-rail regulators / PMIC | Power estimate required |
| U… | DDR VTT/VREF regulator | Exact topology TBD |
| Y1 | PS reference oscillator | Frequency/part TBD |
| Y2… | AD9361 low-jitter reference clock | Frequency/part TBD |
| U… | Reset/power-good supervisor | Exact MPN TBD |
| JTAG | Debug/service connector or pads | Pinout TBD |
| USB-C | PD sink + USB data + ESD | Separate PD/data architecture |
| U… | Optional USB service MCU | Evaluate/prototype before selection |
| U… | AD9361 interface and RF front end | Must follow ADI reference design |
| U… | HF receiver path | Required, not yet selected |

## 8. Schematic capture order

1. Freeze exact XC7Z035 package and create/verify its symbol and footprint.
2. Capture all mandatory power pins, decoupling, sequencing, reset and boot straps.
3. Capture DDR3L and run pin/byte-lane/topology review before placement.
4. Capture QSPI boot flash and JTAG/debug.
5. Capture PS USB and/or service-MCU update path; prove the browser update prototype.
6. Capture AD9361 clocks, LVDS interface, SPI and analog supplies.
7. Add peripheral interfaces and the remaining RF receive/transmit subsystems.
8. Run ERC, pin-bank voltage review, power-tree review, DDR constraint review and independent schematic review.
9. Only after these gates, begin placement and routing.

## 9. Blocking checks before exact BOM or PCB layout

- [ ] Select exact XC7Z035 orderable MPN, package, speed and temperature grade.
- [ ] Confirm package availability/lifecycle and distributor stock.
- [ ] Verify package dimensions and escape routing fit the internal enclosure and PCB outline.
- [ ] Complete AMD power estimator for intended PL design and clocks.
- [ ] Select DDR3L exact MPNs and validate density, topology, timing and termination.
- [ ] Select QSPI flash exact MPN and verify boot/secure-image support.
- [ ] Design and simulate regulator rail sequencing and transients.
- [ ] Prototype USB browser update/recovery and signed-image verification.
- [ ] Finalize AD9361 reference clock and LVDS pin assignment.
- [ ] Complete RF/PA thermal and battery power budgets.
- [ ] Confirm stack-up, impedance, DDR and RF routing constraints with PCB fabricator.

## 10. Primary design references

- AMD UG933, Zynq-7000 PCB Design Guide: https://docs.amd.com/v/u/en-US/ug933-Zynq-7000-PCB
- AMD UG865, Zynq-7000 Packaging and Pinout Product Specification: https://docs.amd.com/v/u/en-US/ug865-Zynq-7000-Pinout
- AMD UG585, Zynq-7000 Technical Reference Manual: https://docs.amd.com/v/u/en-US/ug585-zynq-7000- trm
- AMD UG821, Zynq-7000 Software Developers Guide: https://docs.amd.com/r/en-US/ug821-zynq-7000-swdev/Overview
- Analog Devices ADRV9361-Z7035 reference design: https://developer.analog.com/docs/system-level/solutions/reference-designs/adrv9361z7035/
- Analog Devices ADRV9361-Z7035 electrical specifications and DDR3L implementation: https://developer.analog.com/docs/system-level/solutions/reference-designs/adrv9361z7035/electrical-specifications.html
- Analog Devices ADRV9361-Z7035 power rails: https://wiki.analog.com/resources/eval/user-guides/adrv936x_rfsom/user-guide/additional-information

## 11. Engineering status

This is a detailed support-circuit architecture and schematic-entry plan. It is not a completed electrical schematic, verified component BOM, routed PCB, or manufacturing release. No Gerbers or PCBWay order should be generated from this document alone.


## Revision note — compute candidate superseded for low-power evaluation

This document is retained as the XC7Z035 support-circuit reference only. It is **not** the current schematic baseline. The primary compute candidate has been changed to XC7Z020 / CLG400 for power and package evaluation, with XC7Z035 retained only as a fallback if actual HDL resource/timing evidence requires it.

All device-specific pin numbers, package escapes, DDR3 routing, bank voltages, rail requirements and power sequencing in this note must be re-derived for the exact XC7Z020 CLG400 part before use. In particular, do not reuse an XC7Z035 FBG676 pin map or DDR3 fly-by topology in the XC7Z020 design.

See [REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md](REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md) and [REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md](REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md).
