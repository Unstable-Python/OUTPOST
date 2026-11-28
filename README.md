# OUTPOST
### Off-grid Utility & Portable Operations System Technology
**Stay Connected. Stay Prepared.**

OUTPOST is an open-source concept for a compact, modular handheld communications and situational-awareness platform. It aims to combine useful radio, navigation, and off-grid messaging capabilities while keeping subsystems independently testable and safe to operate.

> **Status: Concept / early planning.** OUTPOST is not a finished product, validated design, or guaranteed emergency communications system. Hardware, dimensions, budget, battery life, RF performance, and software feasibility remain subject to prototyping.

## Project vision

- **SDR receive-only monitoring:** tune, scan supported bands, listen, display signal information, and optionally record where lawful.
- **Frequency suggestions:** location-aware presets from a maintained database. Suggestions do not grant permission to transmit or guarantee reception.
- **Trunked-system following:** investigate compatible, unencrypted systems only. No decryption or bypassing access controls.
- **Separate VHF/UHF radio:** conventional FM transceiver subsystem for appropriately licensed amateur-radio operation.
- **Hardware transmit lockout:** receive-only mode must electrically inhibit the transmitter/PTT path, not merely hide a software button.
- **LoRa mesh:** dedicated Meshtastic-compatible radio for off-grid messaging.
- **GPS and offline maps:** position display, local maps, and regional presets.
- **Travel modes:** Automatic, Manual, and Fixed Location modes for selecting the region used by the local preset database.
- **APRS and weather:** investigate APRS and NOAA Weather Radio monitoring/alerts where coverage and decoding support exist.
- **Emergency dashboard:** useful status and information in one interface.
- **Portable design:** touchscreen, speaker/mic, rotary encoder, physical buttons, replaceable battery, USB-C PD charging, and a serviceable 3D-printed enclosure.

## Early hardware candidates

These are research candidates, not a finalized bill of materials.

| Subsystem | Candidate | Important caveat |
|---|---|---|
| Compute | Raspberry Pi Zero 2 W | 512 MB RAM; may be too limited for simultaneous SDR, maps, UI, and services. Benchmark stronger SBCs. |
| SDR receive | RTL-SDR Blog V4 | Receive-only; roughly 2.4 MHz instantaneous bandwidth in typical stable configurations, not the entire spectrum at once. |
| VHF/UHF FM | Separate SA818 VHF or UHF module | Conventional FM transceiver, not an SDR transmitter. |
| LoRa mesh | Dedicated Meshtastic-compatible module, e.g. SX1262-based | Must match regional frequency and power rules. |
| Display/GPS/audio | Small touchscreen, GNSS receiver, speaker, mic, amplifier, encoder/buttons | Select after interface, power, and enclosure testing. |
| Power | Protected battery and suitable USB-C PD charging/power path | Cell configuration, charging rate, thermal limits, and runtime are TBD. |

## Design principles

1. Keep SDR receive, VHF/UHF transmit, LoRa, GPS, audio, and power modular.
2. Default transmission to disabled; provide a hardware/electrical PTT inhibit for receive-only mode.
3. Separate and filter RF paths; validate shielding, grounding, antennas, and receiver desense.
4. Never connect transmitter output directly to the SDR input. Use a suitable dummy load for controlled transmitter testing.
5. Restrict transmission to the operator's actual authorization and applicable regulations.
6. Do not decrypt encrypted communications or bypass access controls.
7. Measure performance before claiming range, runtime, compatibility, or reliability.

## Staged development

1. Requirements, feasibility, and data-source/license research.
2. Core touchscreen UI and SDR receive prototype.
3. GPS, offline maps, and location-aware preset suggestions.
4. Dedicated LoRa mesh integration.
5. NOAA weather alert and APRS research/prototypes.
6. Separate VHF/UHF radio subsystem with verified hardware transmit inhibit.
7. Integration, RF coexistence, battery/thermal validation, enclosure, and field testing.

See [ROADMAP.md](ROADMAP.md), [HARDWARE.md](HARDWARE.md), [SAFETY.md](SAFETY.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [STATUS.md](STATUS.md). The proposed navigation, breadcrumb/off-road, consent-based location sharing, mesh store-and-forward, and public incident-map firmware requirements are documented in [OUTPOST Field Intelligence System (OFIS)](firmware/OUTPOST-FIELD-INTELLIGENCE-SYSTEM.md).

## Initial targets — unvalidated

- Current Rev B external enclosure target: 140 × 65 × 35 mm (supersedes the earlier 120 × 62 × 42 mm concept; internal fit remains unvalidated).
- Prototype budget: $150–$250.
- USB-C PD input target: up to 60 W maximum input, not a guaranteed battery charge rate.
- Form factor: slightly thicker than a compact handheld radio.

The complete feature set may exceed these size, compute, thermal, and cost targets. Validate each subsystem on a bench before designing a compact enclosure.

## Important limitations

- RTL-SDR Blog V4 is receive-only.
- Trunked-system support depends on system type, bandwidth, signal conditions, and encryption.
- Meshtastic requires dedicated compatible LoRa hardware.
- GPS-based presets do not guarantee reception, legality, or system compatibility.
- NOAA alerts depend on local coverage and successful reception/decoding.
- Battery charging requires correctly matched USB-C PD, charging, protection, and thermal-management circuitry.
- OUTPOST is experimental and must not be relied upon as a guaranteed emergency communications system.

## Contributing

Research, software prototypes, hardware testing, documentation, and design reviews are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SAFETY.md](SAFETY.md) before proposing hardware or transmit-related changes.

**OUTPOST — Off-grid Utility & Portable Operations System Technology**  
**Stay Connected. Stay Prepared.**


## Current mechanical / PCB revision

The current Rev B enclosure envelope is **140 × 65 × 35 mm** (height × width × maximum depth), with a 2.8-inch touchscreen target and rugged vertical handheld-radio form. See [Rev B enclosure envelope](3d-print/REV-B-ENCLOSURE-ENVELOPE.md), [Rev B PCB design gates](hardware/REV-B-PCB-DESIGN-GATES.md), and the [OpenSCAD enclosure concept](3d-print/OUTPOST_Enclosure.scad). The PCB is not fabrication-ready; exact components, schematic, routed layout, checks, and Gerbers remain outstanding.
