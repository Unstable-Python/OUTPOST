# OUTPOST Rev B — Requirements Freeze and Architecture Decisions

**Date:** 2026-11-27  
**Scope:** first US prototype baseline  
**Status:** design baseline for schematic work; RF, thermal, regulatory and mechanical validation remain open.

## 1. Receive architecture — frozen behavior

The user-facing requirement “100 kHz–6 GHz receive” means **sequential tuning across the supported range**, not simultaneous digitization of the entire spectrum.

The first prototype has two receiver paths on the same integrated PCB:
- HF path: 100 kHz to below 70 MHz.
- Wideband SDR path: 70 MHz to 6 GHz using the AD9361 candidate, subject to front-end/filter coverage and measured performance.

Only one selected channel/path is required to produce the active audio/IQ stream at a time in Rev B. The UI may support scan lists and automatic scan, but scan is a sequence of tuned channels; it is not a promise of continuous full-span capture. Multi-channel simultaneous receive is deferred unless later resource, power and thermal evidence justifies it.

The nominal split at 70 MHz is an architecture boundary, not a guaranteed seamless RF transition. Filter overlap, switching, calibration, sensitivity and blocker performance must be measured.

## 2. US VHF/UHF transmit baseline

For the first US prototype, the separate conventional amateur-radio transmit subsystem is scoped to:
- 2 metres: 144–148 MHz.
- 70 centimetres: 420–450 MHz, subject to all geographic and service restrictions.

The maximum conducted RF output target is **15 W**, with selectable 5 W and 10 W lower-power settings where the final PA supports them. Output power is a target, not a verified capability. PA selection, band-specific efficiency, harmonic filtering, thermal duty cycle, antenna mismatch and supply current must be validated.

The 420–430 MHz segment has additional geographic restrictions in the US, including the Line A limitation. Firmware must use a maintained regulatory/region data set and fail closed when location or rule data is unavailable or stale. GPS location is advisory input to the rules engine, not a legal authorization. Operator license privileges, control operator responsibility, identification, emission and band-plan rules remain applicable. The radio must not assume every frequency in the broad allocation is available for every user or emission.

The transmitter remains a separate chain from the AD9361 SDR receiver. The AD9361 is not the 15 W PA. No TX path may connect to an SDR receive input.

## 3. Receive-only / TX inhibit behavior

- Power-up, reset, brownout, boot failure, firmware update/recovery, watchdog fault and thermal fault default to TX disabled.
- A physical TX-lockout control shall interrupt the hardware PA/transceiver enable/PTT path independently of application software.
- The normal PTT path must be gated by the physical lockout, a safe-state supervisor, valid configuration and any required hardware fault inputs.
- A UI “receive-only” profile is an additional control, not a substitute for the physical interlock.
- Hardware behavior must be verified electrically before any RF output test.

## 4. Integrated PCB constraint

Rev B uses one integrated main PCB. Compute, HF receiver, wideband SDR, VHF/UHF transmitter, LoRa, GNSS, audio, display/control interfaces, charging and power-management ICs are placed on that board. No radio modules, compute modules, daughterboards or mezzanine PCBs are permitted without a new explicit user decision.

RF shield cans, antennas, battery cells/pack, display glass/FPC, external connectors and non-PCB mechanical parts are not daughterboards. The battery pack should not add a separate internal circuit board unless the safety architecture cannot be met on the main PCB; if that becomes necessary, document it as a constraint conflict before design adoption.

The single-board requirement is a packaging constraint, not evidence that RF isolation, thermal limits, component placement or PCB routing are already feasible. Those remain release gates.

## 5. Display, controls, power and runtime

- Display target: 2.8-inch touchscreen.
- Essential physical controls must remain usable with the touchscreen failed or disabled.
- Rugged handheld-radio form factor. The superseding mechanical CAD planning profile is 180 × 100 × 65 mm; the legacy 140 × 65 × 35 mm profile remains comparison geometry only. The final external depth and PCB outline are unfrozen until the qualified battery pack and component stack are known.
- Removable rechargeable lithium-ion battery pack.
- 72-hour normal field-use target with intermittent transmission, not continuous TX.
- USB-C PD input target up to 60 W. The negotiated source input rating is separate from the battery's safe charge rate.
- Exact display, battery, charger, regulators, pack geometry and enclosure fit remain unselected/unverified.

## 6. LoRa / GNSS

- LoRa first-prototype region: US 902–928 MHz configuration, subject to applicable FCC Part 15 / device requirements and the selected PHY/airtime/power settings.
- SX1262 remains a bare-IC candidate, not a module; its matching, filter, reference clock, TCXO requirements, antenna feed, RF layout and coexistence must be designed.
- GNSS is receive-only positioning/timing. Antenna/LNA/filter and isolation from TX/SDR remain open.

## 7. Engineering release status

These requirements are now sufficiently specific to start detailed schematic partitioning. They do **not** close these verification tasks:
- Prove one-PCB RF isolation, placement, routing and thermal feasibility.
- Select exact RF ICs, PAs, filters, switches, clocks, passives and connectors.
- Prove compute HDL utilization/timing and power.
- Complete the 72-hour measured/defensible power budget and battery design.
- Measure RF sensitivity, blocking, spurs, harmonics, TX power and thermal duty cycle.
- Freeze internal enclosure dimensions and PCB outline.
- Complete KiCad schematic, ERC, PCB layout, DRC, footprint checks and manufacturing outputs.

## 8. Authoritative references

- FCC 47 CFR §97.301 authorized amateur frequency bands (Region 2 includes 144–148 MHz and 420–450 MHz): https://www.ecfr.gov/current/title-47/section-97.301
- FCC 47 CFR §97.303 sharing requirements and geographic restrictions: https://www.ecfr.gov/current/title-47/section-97.303
- FCC US footnote US270 for 420–450 MHz restrictions: https://docs.fcc.gov/public/attachments/DA-23-241A1_Rcd.pdf
- AD9361 datasheet (RX 70 MHz–6 GHz; TX 47 MHz–6 GHz): https://www.analog.com/media/en/technical-documentation/data-sheets/ad9361.pdf
- AD9230 product page: https://www.analog.com/en/products/ad9230.html

**Release status remains HOLD.** A requirements freeze does not constitute a tested transmitter, validated receiver, verified battery or fabrication-ready design.
