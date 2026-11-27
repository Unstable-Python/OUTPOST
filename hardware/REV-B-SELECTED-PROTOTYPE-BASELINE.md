# OUTPOST Rev B — Selected Prototype Baseline

**Date:** 2026-11-27  
**Decision status:** selected engineering baseline for schematic capture. These choices replace the open-ended shortlist; any part still marked candidate is not approved for a production order until the stated evidence is complete.

## 1. Mechanical and battery decision

The earlier 140 × 65 × 35 mm envelope is superseded for Rev B. It does not leave credible volume for the requested 2.8-inch display, integrated high-speed SDR/FPGA board, RF shielding/heat spreading and a useful 72-hour battery.

**Selected packaging target: 160 × 80 × 55 mm external**, rugged handheld-radio enclosure. This is a planning envelope, not a frozen CAD outline. The internal cavity, display stack, connectors, antenna ports, battery door, thermal spreader and PCB dimensions must be measured/modelled before PCB outline lock.

**Selected battery topology: 4S2P Molicel INR-21700-P45B cells**, eight cells total:
- Nominal pack: 14.4 V, 9.0 Ah, 129.6 Wh.
- Full-charge voltage: 16.8 V.
- Each cell: 4.5 Ah typical, 3.6 V nominal, 45 A continuous rating, max 21.55 mm diameter × 70.15 mm height.
- The 4S2P pack must be a professionally assembled, matched, fused/protected removable pack with 4S cell monitoring, balancing, temperature sensing and a correctly rated connector. Do not solder directly to bare cell cans.
- The pack geometry is approximately four cells across by two cells thick (about 86 × 43 mm cross-section), with cell axes along the 70 mm enclosure width; the 55 mm enclosure thickness and 80 mm width are selected to leave tolerance for cell insulation, interconnects, a display/PCB stack and a removable battery door. A complete CAD fit check is mandatory.

At 80% usable depth of discharge and 90% conversion efficiency, the rough usable energy is 93 Wh. That supports 72 hours only if the measured average battery-side load is no more than about **1.29 W**. This is a hard energy limit, not a promised runtime. The Zynq/AD9361 receiver cannot be assumed to remain fully active for 72 hours. The firmware must aggressively duty-cycle the SDR, display and high-power processing for a realistic 72-hour field profile. If the user expects continuous SDR monitoring, the 72-hour requirement conflicts with the handheld envelope and must be re-scoped after measurement.

Cell manufacturer source: https://www.molicel.com/product/inr-21700-p45b/

## 2. Compute, SDR and memory

**Selected compute MPN candidate: AMD XC7Z020-1CLG484C.**
- Exact orderable device/package candidate.
- Zynq-7000 dual Cortex-A9 + Artix-7 fabric, 484-CSPBGA, 19 × 19 mm.
- DigiKey lists it Active but currently 0 stock and 52-week standard lead time; do not commit the whole schedule to one source.
- Before layout: exact AMD pinout, speed grade, power rails/sequencing, PS DDR pinout, bank voltage and footprint review; actual AD9361 + HF ADC HDL build, timing closure and XPE power estimate.

**Wideband SDR: Analog Devices AD9361BBCZ.**
- Selected for receive path 70 MHz–6 GHz, sequential tuning.
- The integrated TX ports are not used for the amateur PA chain in this revision; the dedicated narrowband FM transceiver is separate.
- The AD9361 is a low-level RF transceiver, not a 15 W transmitter.
- Requires complete reference-clock, RF filtering, matching, calibration, isolation, power and HDL/software design.

**HF ADC: Analog Devices AD9230BCPZ-250.**
- Selected prototype ADC candidate for the 100 kHz–below-70 MHz path.
- 12-bit, 250 MSPS, LVDS; 434 mW in LVDS SDR mode at 250 MSPS per ADI.
- Requires a complete low-noise HF front end, anti-alias filtering, attenuation/protection, clock, LVDS capture and FPGA decimation. A 250 MSPS ADC alone is not an HF receiver.

**Memory: 2 × Micron MT41K256M16TW-107 XIT:P.**
- Two 4-Gbit x16 DDR3L devices provide 8 Gbit / 1 GB total and a 32-bit interface.
- Industrial-temperature grade is preferred over the commercial 0–95°C version for rugged field equipment.
- Micron lists this family/grade as Production; exact speed-bin timing, CLG484 controller configuration, VREF/VTT, layout and source stock must be validated.

## 3. VHF/UHF analog FM radio

**Selected transceiver IC candidate: RDA1846S**, one bare IC on the main PCB.
- It is designed as a handheld-radio narrowband analog FM transceiver and covers 134–174 MHz and 400–500 MHz (confirm exact variant datasheet and supported frequency range before layout).
- Includes PLL/VCO, FM audio processing, CTCSS/CDCSS functions and a low-level RF output (around +8 dBm); it is not a 15 W PA.
- Use it for conventional FM voice only; do not use ADF7021 as a substitute because ADI marks ADF7021 not recommended for new designs and its modulation is FSK/3FSK/4FSK/MSK, not a complete analog FM voice radio.
- RDA1846S supply-chain risk is high: obtain the original manufacturer's current datasheet, traceable samples, package/land pattern and written lifecycle/orderability confirmation. Do not buy from broker-only inventory or use counterfeit-risk stock for the released BOM.

## 4. VHF/UHF PA

**Preferred PA vendor candidate: Qorvo QPD1000A.**
- Product page lists 30–1215 MHz coverage, 28 V drain, input-matched GaN, 6 × 5 mm package and a 15 W P3dB class.
- This is not evidence of 15 W output at 144 MHz or 440 MHz. Public headline load-pull figures include 1 GHz and cannot be extrapolated to our bands.
- The part is not approved until Qorvo supplies complete datasheet, load-pull/gain/efficiency/stability data at 144–148 and 420–450 MHz, recommended bias/driver and thermal data.
- The 4S battery requires a dedicated 28 V high-power boost rail. The boost converter, driver stage, output matching, switched harmonic filters, coupler/detector, T/R switching, reverse-power protection and heat spreader remain to be designed.
- The PA must be hardware-disabled on reset, brownout, update, fault and thermal trip.

If Qorvo cannot provide target-band data, do not substitute a guessed transistor. Re-evaluate two band-specific PA stages from a vendor with documented 2 m and 70 cm reference designs.

## 5. LoRa and GNSS

**LoRa: Semtech SX1262IMLTRT**, bare IC on main PCB, US 902–928 MHz implementation. Use the +22 dBm capability only where legal and with final antenna/airtime settings. Matching, harmonic filtering, TCXO/clock, RF switch, layout and coexistence remain required.

**GNSS: Quectel LC76GAB**, soldered GNSS receiver module on the main PCB. It supports multi-constellation GNSS; use a dedicated antenna feed, filtering and TX isolation. The GNSS module is a soldered component, not a plug-in daughterboard.

## 6. USB-C PD and battery charging

**USB-C PD controller: TI TPS26750ASRSMR.** Active PD 3.2 EPR controller. Configure as a sink for the desired 60 W input contract (20 V × 3 A); do not advertise or request EPR above the board's designed rating.

**Battery charger: TI BQ25756RRVR.** Active 1–14 cell buck-boost charge controller, I2C controlled, 36-pin VQFN. Configure for 4S Li-ion (16.8 V max) with conservative charge current based on the pack manufacturer's limits and enclosure thermal constraints.

The PD controller and charger are distinct devices. The pack still requires independent 4S protection, balancing, current/temperature sensing, fusing and a safe removable connector. The charger is not a substitute for a pack BMS.

## 7. Firmware and safe defaults

- Hardware TX lockout physically interrupts PA enable/PTT independent of software.
- Reset, brownout, watchdog, thermal fault, bootloader/recovery and firmware update default to TX disabled.
- Default boot profile is receive-only.
- Browser firmware update initially targets desktop Chromium-based browsers over USB; signed images, board revision checks, integrity verification, A/B rollback and recovery are required.
- Regulatory database must be region-aware and fail closed when required data is unavailable or stale. Firmware does not grant license privileges.

## 8. Explicitly rejected or deferred

- XC7Z035: deferred unless actual HDL/timing evidence proves XC7Z020 insufficient.
- XC7Z020-CLG400: rejected as primary because the chosen 1 GB / 32-bit DDR reference favors CLG484.
- ADF7021: rejected for voice radio; not recommended for new designs and not an analog FM voice transceiver.
- ADF9361 TX ports for amateur voice: not used; preserve a distinct analog FM radio chain.
- QPD1014A: rejected as first PA candidate due 50 V rail and no better band-specific evidence.
- 60 W battery charging: rejected; 60 W is the USB-C input capability, not a cell charge-rate setting.
- 140 × 65 × 35 mm external envelope: superseded by 160 × 80 × 55 mm planning envelope to accommodate the battery and RF/thermal stack.

## 9. Release status and immediate design sequence

This decision record selects the best available architecture from current evidence. It is **not** a released electrical design. The next engineering sequence is:
1. Obtain traceable RDA1846S samples/datasheet and QPD1000A target-band PA data; reject either if vendor evidence is inadequate.
2. Build a battery pack mechanical model and internal enclosure CAD around 4S2P P45B; verify actual volume, removable door and thermal separation.
3. Complete Zynq CLG484 pin assignment, DDR3L controller timing and AD9361 + AD9230 HDL build.
4. Create power-tree schematic including 28 V PA boost, 4S charger, 4S BMS interface and measured peak-current limits.
5. Capture KiCad schematics with exact datasheet pin maps and verified footprints.
6. Route and run ERC/DRC, SI/PI/RF/thermal review, mechanical fit and bench bring-up.
7. Generate fabrication outputs only after independent design review.

**Manufacturing remains HOLD until the complete native KiCad project and validated manufacturing outputs exist.**
