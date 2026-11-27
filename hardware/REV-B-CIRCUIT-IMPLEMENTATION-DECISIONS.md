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

## 2. VHF/UHF PA down-select — Mitsubishi band-specific modules

**Selected PA architecture: two separate Mitsubishi Electric RA-series modules, one for each transmit band.** This replaces the Qorvo QPD1000A single-device evaluation path. The manufacturer publishes formal datasheets for both modules, and both cover the complete OUTPOST target band.

### 2.1 2-meter path — RA30H1317M1
- Manufacturer: Mitsubishi Electric.
- Exact candidate order code: RA30H1317M1-501 (manufacturer datasheet ordering table).
- Frequency range: 135–175 MHz; covers 144–148 MHz.
- Rated output: greater than 30 W at VDD=12.5 V, VGG=5 V, Pin=50 mW.
- Minimum total efficiency: 40% at the specified 30 W test condition.
- Package: H2M; 67 × 19.4 × 9.9 mm.
- Official datasheet: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h1317m1.pdf
- Mitsubishi US product page and active supply status: https://meus-semiconductors.com/products/high-frequency-devices/ra30h1317m1

### 2.2 70-centimeter path — RA30H3847M1
- Manufacturer: Mitsubishi Electric.
- Exact candidate order code: RA30H3847M1-501 (manufacturer datasheet ordering table).
- Frequency range: 378–470 MHz; covers 420–450 MHz.
- Rated output: greater than 30 W at VDD=12.5 V, VGG=5 V, Pin=50 mW.
- Minimum total efficiency: 42% at the specified 30 W test condition.
- Package: H2M; 67 × 19.4 × 9.9 mm.
- Official datasheet: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h3847m1.pdf
- Mitsubishi US product page and active supply status: https://meus-semiconductors.com/products/high-frequency-devices/ra30h3847m1

### 2.3 OUTPOST 15 W operating target

Use the modules as **30 W-rated devices operated at a controlled 15 W nominal output target**, not as 15 W-rated parts. The modules are specified for nonlinear FM service and the manufacturer documents output control through VGG and RF input drive. The final 15 W operating point must be established on a 50-ohm load at 144/146/148 MHz and 420/435/450 MHz, with the actual BK4819/driver chain, after checking output power, deviation, harmonics, spurs, stability, efficiency and temperature.

At the published rated-output efficiency figures, a 15 W RF output would imply indicative DC input of about 37.5 W for the 2 m module at 40% and 35.7 W for the UHF module at 42%. These are arithmetic estimates using efficiency figures specified at the 30 W test point; **they are not guaranteed 15 W operating-point efficiencies**. The 15 W thermal design must be based on measured efficiency at the selected operating point.

### 2.4 Power and RF architecture changes

- Delete the proposed 28 V PA boost rail and QPD1000A matching network.
- Provide a dedicated, current-limited **12.5 V regulated PA rail** from the 4S pack. Because the pack spans approximately 12.0–16.8 V, use a buck-boost topology if the full pack operating range is retained.
- Budget the PA converter, switches, copper and connector from measured current at 15 W, plus startup and fault margin. Do not size from the 30 W rating alone.
- Route BK4819 → low-level driver → band selection → selected PA module → band-specific harmonic filter → forward/reflected detector → fail-safe T/R switch → antenna.
- Only one PA module may be enabled at a time. Hardware band decode and PA supply gating must prevent simultaneous activation.
- Keep independent 2 m and 70 cm output filter paths.
- Preserve the physical TX lockout, watchdog, overtemperature, overcurrent, VSWR and BMS fault interlocks.
- The modules are each 67 × 19.4 × 9.9 mm; enclosure CAD must reserve two module footprints and a heat-spreader arrangement. This is a significant handheld packaging and thermal constraint.

### 2.5 Remaining validation gates

The manufacturer datasheets establish band coverage and rated 30 W capability; they do **not** certify OUTPOST's 15 W implementation. Before PCB release:
1. Obtain current authorized-source quotations and confirm exact suffix, package revision, lifecycle and traceability.
2. Confirm the module's VGG control transfer curve and output behavior at 15 W.
3. Validate driver power at each band; the datasheet's 50 mW input condition is the reference point at rated 30 W.
4. Measure output power, efficiency, harmonics, spurious emissions, FM deviation and stability at all band-edge and center test frequencies.
5. Measure case temperature and heat-spreader temperature at worst-case ambient and intended transmit duty cycle.
6. Verify antenna mismatch protection and full-power isolation from SDR/LoRa receive paths.

Mitsubishi recommends adequate heat sinking, keeping case temperature below 60°C under standard conditions (90°C extreme), and warns that severe mismatch can damage RA-series modules. The final equipment must include calibrated reflected-power protection and thermal shutdown.

### 2.6 Driver-stage down-select — Mini-Circuits PHA-13HLN+ (provisional)

Use two independent Mini-Circuits PHA-13HLN+ devices, one in the 2 m chain and one in the 70 cm chain. The device's published 1 MHz–1 GHz range covers both bands. At 250 MHz the datasheet lists 23.0 dB typical gain and +28.4 dBm P1dB; at 500 MHz it lists 22.7 dB and +28.7 dBm. It operates from 8 V at approximately 234 mA typical (251 mA maximum in the datasheet conditions), in SOT-89.

- Datasheet: https://www.minicircuits.com/pdfs/PHA-13HLN%2B.pdf
- Family overview: https://www.minicircuits.com/ads/PHA_13_23.html
- Distributor listing: https://www.digikey.com/en/products/detail/mini-circuits/PHA-13HLN/13927466

This is a **provisional** down-select, not an approved production part. The datasheet does not tabulate exact gain/P1dB at 144–148 or 420–450 MHz. Confirm those exact frequencies with Mini-Circuits or bench measurements. Follow the manufacturer's TB-969-13HLN+ characterization layout and thermal recommendations.

The BK4819's listed 7 dBm output must not feed the PHA-13HLN+ directly at full level. The approximately 23 dB typical gain means a first-order total attenuation near 13 dB is needed to target +17 dBm output. Implement calibrated fixed-plus-adjustable RF attenuation/level control and set it from measured source power and measured gain. The +17 dBm level is the Mitsubishi module's published 50 mW rated-output test drive, **not** an assumed 15 W operating drive. Calibrate the actual 15 W operating point using PA VGG and/or RF drive on a 50-ohm bench.

Provide separate 8 V power gating for each driver, with only the selected band enabled. Budget about 1.9 W DC per active driver from its typical 8 V / 234 mA data; confirm regulator and thermal performance in the enclosure. The SOT-89 package requires the manufacturer-recommended copper land/heat-spreading pattern.

The RF path is BK4819 → band-specific preselection → calibrated attenuation/level control → selected PHA-13HLN+ → selected Mitsubishi PA. Do not freeze attenuator values, matching L/C values, or an RF switch until source/load impedances, S-parameters and exact-frequency performance are measured. Preserve hardwired RF mute, physical lockout, break-before-make band selection, PA sequencing and all existing safety interlocks.

Full assumptions, test points and acceptance gates: [VHF/UHF driver down-select](REV-B-VHF-UHF-DRIVER-DOWNSELECT.md).

### 2.7 Band selection and matching architecture

The VHF/UHF RF interface baseline is a controlled 50-ohm system. Mitsubishi specifies its PA RF ports in 50-ohm test systems, and the PHA-13HLN+ is a 50-ohm amplifier. Do not add guessed L/C matching networks: measure complex impedance/S11 at 144/146/148 and 420/435/450 MHz and add matching only if the measured interface requires it. The BK4819 output match remains blocked on Beken's complete reference circuit.

Use separate 2 m and 70 cm driver/PA paths, independent output harmonic filters, and break-before-make hardware band selection. A shared antenna requires both a high-power band selector and a high-power T/R switch. All switching must occur with PA drive and drain power disabled.

MACOM MSW2050-205 is a compact PCB switch candidate (50–1000 MHz, published 0.2 dB insertion loss, 52 dB isolation, 150 W CW, 8 × 5 × 2.5 mm), but it requires a high-voltage PIN-diode bias/driver network; it is not a direct GPIO switch. Its bias requirement at the actual 15 W duty cycle and mismatch must be calculated and confirmed before selection. Fairview FMSW8004 is a connectorized 100–500 MHz / 100 W switch suitable as a bench reference, not a handheld PCB part.

No RF filter or matching L/C values are frozen. They require source/load impedance, S-parameter, harmonic, insertion-loss, thermal and isolation measurements. See [VHF/UHF band selection and matching architecture](REV-B-VHF-UHF-BAND-SELECTION-MATCHING.md).

### 2.8 12.5 V PA drain supply — LM5176 provisional controller

Use a dedicated four-switch buck-boost converter from the protected 4S pack to a regulated 12.5 V PA drain rail. Provisional controller down-select: TI LM5176 (4.2–55 V input, 0.8–55 V output, external four-switch power stage, cycle-by-cycle current limit, UVLO, soft start, OVP, power-good and thermal shutdown).

- TI product: https://www.ti.com/product/LM5176
- Datasheet: https://www.ti.com/lit/ds/symlink/lm5176.pdf
- TI LM5176EVM-HP is a useful 6–36 V to 12 V / 12 A topology reference, not a drop-in OUTPOST circuit.

First-pass sizing uses the Mitsubishi typical curves: about 2.5 A at 12.5 V for the 2 m 15 W chart point and about 3.0 A at 12.5 V for the 435 MHz UHF 15 W chart point. These are not bench results. Retain 12.5 V / 6 A (75 W) output capacity and an 8 A battery input path as conservative headroom; actual PA current trips require bench measurements. See [PA 15 W datasheet operating points](REV-B-PA-15W-DATASHEET-OPERATING-POINTS.md). These are engineering envelopes, not the PA's final current limit. The actual PA current trip must be set from measured module SOA, wiring, connector and thermal limits.

The selected driver is PHA-13HLN+ and needs a separate +8 V rail (about 234 mA typical per active device). Mitsubishi VGG/bias control is also separate and hardware-inhibited. Neither the driver rail nor PA bias may be enabled by software alone.

External MOSFETs, inductor, switching frequency, compensation, shunt, capacitors, fuse, input protection and layout remain open pending switching calculations and bench load tests. See [12.5 V PA supply preliminary design](REV-B-12V5-PA-POWER-SUPPLY.md).

### 2.9 Main-board TX integration and bench release plan

The logical TX chain and safety nets are captured in [TX main-board integration](REV-B-TX-MAINBOARD-INTEGRATION.md), including named RF/power/control nets, one-hot band enables, fail-safe TX_PERMIT logic, and ordered TX entry/exit sequences. The complete controlled test sequence is in [RF bench validation plan](REV-B-RF-BENCH-VALIDATION-PLAN.md). These documents guide the KiCad capture but do not replace a native schematic or bench results.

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

A native KiCad schematic and routed PCB are **not generated by this change**. The current execution environment has no KiCad CLI, Eeschema, or SKiDL installation, and a pin-level schematic cannot be honestly generated from incomplete BK4819 manufacturer documentation. The correct next step is to obtain Beken's full datasheet/reference design and verify the Mitsubishi PA modules' 15 W operating point, then capture the BQ25756 subcircuit and 4S BQ76952 protection circuit in KiCad using verified manufacturer symbols and footprints.

Do not order bare boards, assembly or battery parts from this preliminary work. Manufacturing remains **HOLD — NOT READY TO ORDER** until the complete KiCad project passes ERC/DRC, footprint/pin-map review, layout review, thermal analysis and bench verification.
