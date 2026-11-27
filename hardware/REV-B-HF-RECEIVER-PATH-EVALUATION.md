# OUTPOST Rev B — 100 kHz–70 MHz HF Receive Path Evaluation

**Date:** 2026-11-27  
**Status:** receiver architecture candidate; not a released schematic.

## 1. Requirement

The confirmed receive tuning requirement is 100 kHz–6 GHz. The AD9361 covers 70 MHz–6 GHz receive and does not cover the lower HF range. OUTPOST therefore needs a separate 100 kHz–70 MHz receive chain on the same integrated PCB.

This document addresses the HF chain only. It does not imply simultaneous full-span reception, uniform sensitivity, or that every signal/mode can be decoded.

## 2. Preferred architecture: direct-sampling HF receiver

**Primary ADC candidate: Analog Devices AD9230BCPZ-250 (12-bit, 250 MSPS).**

Reasons:
- ADI lists the AD9230 as PRODUCTION.
- 12-bit, up to 250 MSPS, 1.8 V supply, LVDS output.
- ADI specifies 434 mW at 250 MSPS in LVDS SDR mode (400 mW in LVDS DDR mode).
- The datasheet specifies 64.9 dBFS SNR at input frequencies up to 70 MHz at 250 MSPS.
- The 700 MHz analog input bandwidth is sufficient for direct sampling of the 100 kHz–70 MHz target band, provided the analog front-end and anti-aliasing filter are designed correctly.
- The single-channel ADC is lower power than the AD9643 14-bit dual ADC candidate (ADI lists 785 mW at 250 MSPS), and the HF chain does not need two ADC channels for the current requirements.

The AD9230 is a candidate, not a final approved part. The exact orderable suffix, package land pattern, stock, lifecycle and temperature grade must be rechecked at BOM release.

## 3. Required HF analog front-end blocks

Recommended signal chain:

1. HF antenna input / shared receive antenna switching, with transmit protection and ESD strategy.
2. Input band selection and preselection (at minimum, switched low-pass/band-pass sections to limit out-of-band blockers).
3. Selectable attenuation / overload protection.
4. Low-noise amplifier stage with bypass and gain control; avoid a permanently high-gain front end.
5. Anti-alias low-pass filter with passband covering 100 kHz–70 MHz and a stopband before the ADC Nyquist region.
6. Differential ADC driver matched to AD9230 input common-mode and full-scale requirements.
7. AD9230 differential clock source, low-jitter clock distribution and local low-noise 1.8 V rails.
8. LVDS data and data-clock interface to the Zynq programmable logic.
9. FPGA digital downconversion, decimation and channel filtering; transfer reduced-rate I/Q/audio streams to Linux rather than streaming the raw ADC output into the application processor.

The HF path must have a hardware power-down state and independent gain/attenuation controls. A calibrated gain table and overload indicator are required in firmware.

## 4. Sampling and FPGA implications

At 250 MSPS, a 12-bit ADC produces 3.0 Gbit/s of raw sample payload before framing/clock overhead. This is a continuous high-speed LVDS interface and must be handled in the FPGA fabric with dedicated capture logic and DMA/decimation. Do not route raw samples through the PS/Linux CPU.

The 70 MHz upper receive edge is below the 125 MHz Nyquist frequency at 250 MSPS. The analog anti-alias filter must nevertheless reject energy above Nyquist and prevent strong out-of-band signals from folding into the receive band. Sampling rate, filter transition width, decimation ratios and channel bandwidths must be fixed in the HDL design before timing/resource sign-off.

The 250 MSPS operating point is a maximum-rate capability, not necessarily the selected runtime rate. Confirm supported sample clock modes and interface timing from the exact AD9230 datasheet and the chosen FPGA pin/clock plan.

## 5. Alternative considered: higher-resolution ADC

ADI's AD9643 is a 14-bit dual ADC supporting up to 250 MSPS, with 785 mW total power at 250 MSPS and LVDS outputs. It offers more resolution and a second channel but consumes more power and adds unused channel cost for the present single-path HF requirement. Keep it as an alternative only if bench dynamic-range tests show that the AD9230 plus front-end gain/attenuation cannot meet the desired HF receiver performance.

## 6. What is not yet selected

- Antenna port and whether HF shares the main receive antenna or uses a dedicated internal/external connection.
- Input protection and transmit isolation topology.
- Switched preselector band count, filter frequencies and component values.
- LNA, attenuator, VGA and ADC driver exact part numbers.
- ADC clock source and phase-noise/jitter budget.
- Exact LVDS pin mapping and bank voltage on XC7Z020 CLG400.
- ADC/FPGA timing constraints and resource report.
- Measured sensitivity, noise figure, IIP2/IIP3, blocker handling, image/spur performance and thermal behavior.

Do not invent filter values or matching networks before the antenna impedance, desired performance and enclosure/connector arrangement are established.

## 7. Bench validation before schematic lock

Build or obtain an AD9230 evaluation setup and validate:
- Noise floor and sensitivity across 100 kHz–70 MHz.
- Strong-signal overload and recovery.
- Image/spur response and alias rejection.
- Gain/attenuation steps and AGC behavior.
- Clock spurs and switching-regulator coupling.
- Power consumption in active and powered-down states.
- FPGA capture, decimation and timing at the chosen sample rates.

## 8. Sources

- ADI AD9230 product page and lifecycle: https://www.analog.com/en/products/ad9230.html
- ADI AD9230 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/ad9230.pdf
- ADI AD9643 product page (comparison): https://www.analog.com/en/products/ad9643.html
- ADI AD9361 datasheet (70 MHz receive lower limit): https://www.analog.com/media/en/technical-documentation/data-sheets/ad9361.pdf
- AMD UG585 Zynq-7000 TRM: https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM

## 9. Release status

AD9230BCPZ-250 is the preferred HF ADC candidate for prototype evaluation only. The HF analog front end, clock, FPGA interface, filters, protection, gain stages and RF performance remain unvalidated. No HF schematic or PCB layout is released.
