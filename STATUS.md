# OUTPOST Project Status

**Last updated:** 2026-11-27  
**Overall status:** Concept / early planning

## Current state

OUTPOST has a defined project identity and a preliminary feature vision. No integrated hardware prototype or production-ready software is claimed at this stage.

### Defined goals
- [x] Project name and expansion: OUTPOST — Off-grid Utility & Portable Operations System Technology.
- [x] Tagline: “Stay Connected. Stay Prepared.”
- [x] Identify major subsystems: SDR receive, separate VHF/UHF FM radio, LoRa mesh, GPS/maps, weather/APRS research, UI, and power.
- [x] Establish staged development rather than attempting a complete device at once.
- [x] Establish receive-only hardware transmit-inhibit requirement.
- [x] Identify RF isolation, battery safety, and legal operation as design constraints.

### Not yet implemented
- [ ] Finalized requirements and supported bands/modes.
- [ ] Selected and validated compute platform.
- [ ] Working touchscreen UI.
- [ ] SDR receive prototype.
- [ ] Frequency/preset database and license review.
- [ ] GPS and offline maps.
- [ ] LoRa mesh integration.
- [ ] Weather alert decoding.
- [ ] APRS implementation.
- [ ] VHF/UHF radio integration and hardware transmit inhibit.
- [ ] Battery/charging design and measured runtime.
- [ ] Integrated enclosure and field testing.

## Initial targets (unvalidated)

| Metric | Current concept target | Status |
|---|---:|---|
| Approximate enclosure | 120 × 62 × 42 mm | Aspirational |
| Prototype budget | $150–$250 | Unvalidated |
| USB-C PD input | Up to 60 W | Aspirational maximum input target |
| Form factor | Slightly thicker than a compact handheld radio | Concept only |

## Next priorities

1. Turn the concept into a requirements document with must-have and later-stage features.
2. Benchmark the Pi Zero 2 W against stronger compute options using a real SDR workload.
3. Build a receive-only SDR bench prototype before designing the enclosure.
4. Create a subsystem power budget and RF isolation plan.
5. Confirm regional LoRa requirements and frequency-database licensing.

Update this file when work is demonstrated. Do not mark an item complete based only on plans or untested code.


## Rev B order-readiness update — 2026-11-27

New planning artifacts committed:
- [x] Block-level system schematic (architecture only; not an electrical schematic).
- [x] Preliminary BOM worksheet (candidate/TBD entries; not an orderable BOM).
- [x] PCB order-readiness work plan and explicit release gates.

Still not completed:
- [ ] Exact component selection and verified manufacturer part numbers.
- [ ] Complete electrical schematic and KiCad project.
- [ ] Board outline based on actual internal mechanical dimensions.
- [ ] Routed PCB, ERC/DRC and mechanical review.
- [ ] Gerbers, drill, final BOM and CPL.

**Manufacturing status remains NOT READY TO ORDER.** Do not upload placeholder or guessed files to PCBWay.

## Firmware / one-click web update requirements — 2026-11-27

- [x] Document desired browser-based firmware update experience.
- [x] Specify signed firmware, integrity checks, board-revision matching, recovery and rollback requirements.
- [x] Add PCB requirements for USB data, boot/recovery, reset and debug access.
- [ ] Select compute SoC and bootloader architecture.
- [ ] Prototype USB bootloader protocol and browser flasher.
- [ ] Implement and test application firmware and recovery path.

The web-flasher document is a requirements specification, not a working flasher. Desktop Chromium is the initial target; iPhone/iPad browser support is not assumed until tested.
