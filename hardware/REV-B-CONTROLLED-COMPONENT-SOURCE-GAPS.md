# OUTPOST Rev B — Controlled Component Source Gaps

**Status:** procurement/evidence checklist only. No component in this file is
production-approved. No component purchase or PCB release is authorized.

## 1. Battery and safety

| Item | Candidate only | Must obtain before schematic lock |
|---|---|---|
| Pouch cells | 4S, conventional Li-ion pouch, 8–10 Ah target | Controlled chemistry/datasheet, charge/CC-CV limits, DCIR, temperature limits, dimensions, swelling, cycle life and UN 38.3 evidence |
| Pack | Qualified 4S1P or 4S2P pack | Complete pack drawing, tabs, connector, fuse, BMS, thermistors, restraint and UN 38.3 documentation |
| BMS | BQ76942 or BQ76952 | Exact 4S reduced-cell topology, RC values, FET gate network, shunt, fuse, secondary protector and TRM configuration |
| Secondary protector | BQ771817 | 4S application, thresholds, temperature drift, external fuse/FET interaction and exact external parts |
| Charger | BQ25756 | Exact IC revision, complete application schematic, external FET/inductor/capacitor BOM and thermal validation |
| USB-C PD | TPS26750 | Exact revision, PD configuration, VBUS protection, cable/adapter behavior and reverse-current/power-path evidence |
| Protection FETs/fuse/shunt | TBD | SOA, RDS(on), clearing time, fault current, connector rating and thermal calculation |

## 2. RF transmit

| Item | Candidate only | Must obtain before schematic lock |
|---|---|---|
| FM transceiver | BK4819 candidate | Controlled manufacturer datasheet, exact MPN/pinout, package drawing, reference RF network and authorized source |
| 2 m PA | RA30H1317M1-501 | 15 W VGG/drive/current/efficiency, harmonics, stability, thermal and mismatch evidence |
| 70 cm PA | RA30H3847M1-501 | 15 W VGG/drive/current/efficiency, harmonics, stability, thermal and mismatch evidence |
| Driver | PHA-13HLN+ | Exact gain/P1dB and layout at 144–148 and 420–450 MHz |
| PA supply | LM5176 | Complete external power stage, compensation, FET/inductor/caps/shunt/fuse and measured trip behavior |
| 8 V driver rail | TBD | Exact regulator, current rating, sequencing, noise and thermal evidence |
| Band selector/T/R switch | TBD | 15 W continuous/pulse rating, mismatch rating, bias, hot-switch and fail-safe receive state |
| Harmonic filters | TBD | Synthesized from measured impedance/output; insertion loss and harmonic rejection results |
| Coupler/detector | TBD | Frequency response, directivity, power rating, calibration and VSWR threshold |

## 3. Receive and RF coexistence

| Item | Candidate only | Must obtain |
|---|---|---|
| Wideband SDR | AD9361 | Exact variant/reference design, clocks, supply, filters, matching, RX/TX isolation and measured performance |
| HF ADC/AFE | AD9230 candidate | Exact MPN, AFE, anti-alias, clock, overload and FPGA capture evidence |
| LoRa | SX1262 | Controlled matching/filter/TCXO, antenna and coexistence evidence |
| GNSS | TBD | Exact receiver, antenna/LNA/filter, ESD and TX isolation evidence |
| Receiver protection | TBD | Low-capacitance ESD, limiter and bypass data with survivability test |

## 4. Compute and storage

| Item | Candidate only | Must obtain |
|---|---|---|
| SoC | XC7Z020-CLG484 candidate | Exact orderable suffix, pinout, package, bank voltages, timing and lifecycle |
| DDR | Candidate only | Exact MPN, controller timing, package, routing and lifecycle |
| QSPI/eMMC | TBD | Signed A/B image sizes, recovery layout and manufacturing/temperature rating |
| HDL | Not written | Utilization, timing closure and verified AD9361/HF capture implementation |

## 5. Mechanical and connectors

| Item | Status | Must obtain |
|---|---|---|
| Display/touch | OPEN | Complete module, active area, glass stack, FPC exit/bend and connector height |
| USB-C | OPEN | Receptacle MPN, shell dimensions, insertion depth, cable clearance and strain support |
| Antenna connectors | OPEN | Exact connector, panel thickness, torque/support, spacing and insertion load |
| Controls/speaker | OPEN | Switch/encoder/PTT/lockout travel, mounting depth and speaker envelope |
| Battery bay | OPEN | Finished pack drawing, tabs, connector, swelling allowance and removal direction |

## 6. Missing evidence disposition

Supplier catalogue entries, distributor stock counts and first-pass calculations are not
production evidence. A controlled manufacturer drawing or measured test record is required
before an item moves from candidate to validated. The repository may retain candidate links
for RFQ work, but it must not present them as approved MPNs.
