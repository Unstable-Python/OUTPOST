# OUTPOST Rev B — Circuit Implementation Decisions

**Date:** 2026-11-27  
**Status:** engineering down-select and calculated charger subcircuit; not a fabrication release.

This document records decisions that are supported by manufacturer information and separates them from items still requiring vendor data or laboratory validation.

## 1. VHF/UHF analog FM transceiver down-select

**Selected engineering candidate: Beken BK4819 (bare IC, QFN32 4 × 4 mm).**

Beken's official product page identifies the BK4819 as a half-duplex TDD FM transceiver with:
- Frequency coverage: 18–620 MHz and 840–1200 MHz. The OUTPOST 144–148 MHz and 420–450 MHz ranges fall inside the stated lower band.
- Analog speech communication and FM operation.
- 3.0–3.6 V supply.
- On-chip RF PA output: 7 dBm.
- QFN32, 4 × 4 mm package.
- Three-wire host interface, CTCSS/DCS, DTMF and FSK modem features.

Official manufacturer page: https://www.bekencorp.com/en/goods/detail/cid/50.html

**Why this is the best current candidate:** unlike the earlier RDA1846S lead, the manufacturer itself currently lists the device and explicitly describes it as an FM transceiver, with both target amateur bands inside the published tuning range. The 7 dBm output is a low-level RF source only; it is not the 5/10/15 W transmitter PA. A separate driver and band-specific PA chain remain required.

**Do not release the BK4819 to purchasing or schematic pin-level capture yet.** The public product page does not provide the complete electrical datasheet, pin table, reference circuit, RF output matching, receive sensitivity/selectivity curves, crystal specification, or an authorized distribution list. Obtain these directly from Beken and require written confirmation of:
1. Exact orderable MPN and QFN32 package drawing/pinout.
2. Analog FM TX/RX performance at 144–148 and 420–450 MHz, including deviation and occupied bandwidth.
3. Reference schematic, matching network and required crystal/reference clock.
4. RF output level/load requirements and harmonic/spurious performance.
5. Production lifecycle, MOQ, lead time and traceable authorized supply.

The BK4819's integrated FSK modem is not a substitute for analog FM voice. Firmware must keep the FM transmitter physically inhibited unless the hardware TX permit chain is valid.

## 2. PA selection decision — QPD1000A remains conditional

**Keep Qorvo QPD1000A as the preferred single-device PA evaluation candidate, not an approved PA.**

Qorvo's current product page identifies the device as a 30–1215 MHz GaN transistor with 28 V drain and a 6 × 5 mm package. The headline published load-pull performance is at 1 GHz; this does not establish output power, gain, efficiency, stability or safe impedance at either 144–148 MHz or 420–450 MHz.

Manufacturer page: https://www.qorvo.com/products/p/QPD1000A

**Required before approval:** request from Qorvo the current Rev B datasheet and load-pull/application data at representative points in both target bands (at minimum 146 MHz and 435 MHz), including:
- Optimum source/load impedances versus frequency and output power.
- Gain, P1dB/P3dB/saturated output power and PAE at 28 V.
- Quiescent drain current, recommended gate bias and bias sequencing.
- Stability data and required stabilization components.
- Thermal resistance, mounting/ground recommendations and derating.
- Safe operating area and mismatch/VSWR ruggedness.

Until this data is received, do not assign matching capacitors/inductors, PA bias resistor values, boost converter current rating, output filter values or a guaranteed 15 W output. A broadband transistor's frequency coverage is not a guarantee of 15 W output at every frequency.

If Qorvo cannot provide usable target-band data, the design decision is to use two separate, documented band-specific PA stages (one 2 m and one 70 cm) rather than invent a broadband match. The 5 W and 10 W power modes are output targets to be validated, not assumed from the 15 W class headline.

## 3. BQ25756 4S charger — first-pass values from TI's 4S reference design

**Topology:** TPS26750 USB-C PD sink → protected 20 V VBUS rail → BQ25756 four-switch buck-boost charger → protected 4S2P pack. The BQ25756 is not connected directly to raw USB VBUS without the PD/power-path and input protection circuitry.

**Operating targets:**
- USB-C PD sink contract: 20 V / 3 A maximum (60 W input capability).
- Charger switching frequency: 250 kHz.
- Battery: 4S Li-ion, 16.8 V maximum.
- Initial hardware charge-current ceiling: approximately 2.0 A pack current.
- Hardware input-current ceiling: approximately 2.5 A.
- Charger must suspend on missing/invalid pack thermistor, BMS fault, pack removal, temperature fault, input-window fault or charger fault.

**Calculated/programmed values:**

| Function | Selected first-pass value | Basis |
|---|---:|---|
| BQ25756 battery current sense, R_BAT_SNS | 5 mΩ, Kelvin, low-inductance | TI specifies 5 mΩ; do not change |
| BQ25756 input current sense, R_AC_SNS | 2 mΩ, Kelvin | TI default/reference basis for hardware ILIM gain |
| ICHG pin resistor, R_ICHG | 26.1 kΩ, 0.1% | K_ICHG = 48–52 A·kΩ; worst-case high current 52/26.1 ≈ 1.99 A |
| ILIM_HIZ resistor, R_ILIM_HIZ | 21.0 kΩ, 0.1% | K_ILIM = 48–52 A·kΩ at 2 mΩ; worst-case high current 52/21.0 ≈ 2.48 A |
| Battery FB divider top, R_TOP | 249 kΩ, 0.1% | TI recommended top resistor |
| Battery FB divider bottom, R_BOT | 25.1 kΩ, 0.1% | Calculated for 16.8 V nominal target including TI's 33 Ω internal FBG pull-down; 25.1 kΩ gives a slightly conservative nominal target below 16.8 V |
| ACUV/ACOV divider top, R_AC1 | 1.000 MΩ, 1% | TI recommended low-leakage top resistor |
| ACUV/ACOV divider middle, R_AC2 | 6.98 kΩ, 1% | Calculated for about 18.0 V UV threshold |
| ACUV/ACOV divider bottom, R_AC3 | 58.3 kΩ, 1% | Calculated for about 21.9 V OV threshold |
| Switching MOSFETs Q1–Q4 | onsemi AONS66614, 60 V, 3.1 mΩ class | TI's 4S 12–48 V reference-design recommended part |
| Main buck-boost inductor L1 | Vishay IHLP76767GZ-01, 10 µH, 12 mΩ class | TI's 4S reference-design recommended part |
| Switching frequency | 250 kHz | TI's 4S reference design |
| REGN capacitor | 4.7 µF ceramic | TI pin/application recommendation |
| DRV_SUP capacitor | 4.7 µF ceramic | TI pin/application recommendation |
| SRP–SRN differential filter | 470 nF | TI datasheet recommendation |
| Input/output current-sense filters | 10 Ω series resistors and 100 nF capacitors per TI application schematic | Preserve TI's differential/common-mode filter topology |
| Battery thermistor | Murata 103AT-2, 10 kΩ NTC | TI-recommended thermistor type |
| I²C pull-ups | 10 kΩ to the host I/O rail | TI pin guidance; verify bus capacitance and host voltage |
| INT / STAT / PG pull-ups | 10 kΩ to the appropriate logic rail | TI pin guidance |

The ACUV/ACOV resistor values above are calculated using TI's published equations and 1.1 V / 1.2 V thresholds. Nominal calculated trip points are approximately 18.0 V undervoltage and 21.9 V overvoltage. Verify actual thresholds with resistor tolerances, PD contract tolerance and input transients before release.

**Capacitance and layout:** provide at least 80 µF effective input and 80 µF effective output capacitance after DC-bias and temperature derating, following the TI 4S application. Use local ceramics at each switching half-bridge and suitable bulk capacitance with adequate ripple-current rating. Exact capacitor manufacturer part numbers and voltage ratings remain open until the chosen stack-up, source impedance, thermal envelope and availability are checked. Keep the four FETs, L1 and their high-di/dt loops tightly grouped; Kelvin-route both sense resistors.

**Important:** TI's published 4S reference design supports the topology and lists AONS66614 and IHLP76767GZ-01, but TI explicitly requires customers to validate their implementation. This is a first-pass circuit design, not an electrically reviewed charger layout. The PD controller configuration, input fuse/TVS/reverse-blocking parts, capacitor part numbers, thermal checks and charger power-path behavior still require schematic review and bench validation.

Datasheet and reference source:
- https://www.ti.com/lit/ds/symlink/bq25756.pdf
- https://www.ti.com/product/TPS26750
- https://www.ti.com/product/BQ25756

## 4. BQ76952 battery protection — capture constraints and parts still open

Keep the BQ76952 on the integrated main PCB and configure it for four series groups. The pack connector carries B+, B− and the four group sense taps. The pack itself must be assembled and qualified by a battery-pack manufacturer.

The following values/topology are fixed for schematic capture:
- Use TI's BQ76952 reference cell-input filter topology and calculate the 4S VC0–VC4 network from the exact TI datasheet/reference circuit; unused cell inputs must be handled exactly as TI specifies for 4S.
- Use a Kelvin-connected current shunt and configure the device's current thresholds from the measured worst-case radio load, connector rating and pack limit.
- Use back-to-back high-side N-channel charge/discharge FETs with the BQ76952 charge-pump drive and gate protection shown in TI's reference implementation.
- Include an independent secondary protector and a one-time fuse path. Use the BQ76952 FUSE pin circuit in TI's technical reference manual, including its NFET drive and secondary-protector interaction.
- Include pack thermistor, FET/PCB thermistor, cell balancing components, precharge/predischarge where required, and test points for all cell groups, PACK+, PACK−, SRP/SRN, CHG, DSG and FUSE.
- BMS fault, open-wire, cell undervoltage/overvoltage, overcurrent, short-circuit, overtemperature, secondary-protector assertion or communication/configuration failure must disable charging and independently inhibit TX.

**Not yet released:** exact BMS power-FET MPN/count, shunt resistance/rating, fuse MPN/rating/interrupt capacity, secondary-protector MPN, cell-tap resistor/capacitor values and balancing resistor wattage. These cannot be responsibly finalized from the current project record because the maximum pack current, connector, wiring, pack fault-current capability, 4S cell-tap topology and required clearing time have not yet been established. Copying a 16S TI evaluation schematic's component values into this 4S pack would be unsafe.

Reference:
- https://www.ti.com/lit/ds/symlink/bq76952.pdf
- https://www.ti.com/lit/ug/sluuby2b/sluuby2b.pdf
- https://www.ti.com/tool/BQ76952EVM

## 5. KiCad deliverable status

A native KiCad schematic and routed PCB are **not generated by this change**. The current execution environment has no KiCad CLI, Eeschema, or SKiDL installation, and a pin-level schematic cannot be honestly generated from incomplete BK4819 and QPD1000A documentation. The correct next step is to obtain Beken's full datasheet/reference design and Qorvo's 2 m/70 cm load-pull data, then capture the BQ25756 subcircuit and 4S BQ76952 protection circuit in KiCad using verified manufacturer symbols and footprints.

Do not order bare boards, assembly or battery parts from this preliminary work. Manufacturing remains **HOLD — NOT READY TO ORDER** until the complete KiCad project passes ERC/DRC, footprint/pin-map review, layout review, thermal analysis and bench verification.
