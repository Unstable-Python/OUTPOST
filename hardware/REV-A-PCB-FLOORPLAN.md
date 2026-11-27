# OUTPOST Rev A — PCB Floorplan and Schematic Work Package

**Status: preliminary engineering layout; not fabrication-ready.**  
**Purpose:** Turn the system architecture into a concrete PCB design plan before committing to exact footprints and routing.

## 1. Mechanical envelope reference

The current OpenSCAD concept enclosure is 70 × 145 × 34 mm. It is explicitly a fit mock-up, not electronics-ready or waterproof. It contains four internal mounting bosses near the corners, a front display aperture, four front control wells, side PTT and transmit-lockout apertures, three top antenna pass-throughs, and a bottom USB-C opening.

Do not assume a 70 × 145 mm PCB. The usable PCB outline must be derived from the measured internal cavity, wall thickness, boss diameters, screw access, display depth, battery volume, connector keep-outs, and assembly sequence. The present case has no verified PCB outline or component-height envelope.

## 2. Proposed board partitioning

**User requirement: exactly one PCB.** All compute, SDR, VHF/UHF, LoRa, GNSS, audio, power, display/control interfaces, and charging circuitry must be placed on one integrated main PCB. No separate daughterboards or radio modules are permitted in the intended design. RF shield cans, board-level connectors, and replaceable non-PCB mechanical parts are acceptable; they do not constitute additional PCBs. If a selected component is only available as a module/board, it must not be adopted without explicit approval.

| Zone | Intended contents | Placement constraints |
|---|---|---|
| Compute / digital | Embedded compute processor or soldered-down compute IC, storage, system controller, USB interfaces | Keep high-speed clocks and switching noise away from sensitive RF and audio sections |
| SDR receive | Tuner, ADC/demodulator, clock, RF input protection, switched preselection/filter banks | Isolated RF region; controlled-impedance routing; shield-can footprint; separate HF and VHF/UHF/microwave paths as needed |
| VHF/UHF radio | Dedicated transceiver and PA/front-end, filters, matching, antenna switch | Thermal path, RF shielding, short RF paths, separate antenna feed; high-current supply path |
| LoRa | SX126x-class radio IC, matching network, filter, antenna feed | Separate RF region and antenna feed; US 902–928 MHz configuration subject to compliance review |
| GNSS | GNSS receiver IC and antenna interface | Keep clear of noisy digital and transmitter sections |
| Power | USB-C PD sink, charger/power path, battery protection/monitoring, regulators | Separate noisy/high-current paths from RF/audio; thermal and safety clearances |
| Audio | Codec, microphone input, speaker amplifier, accessory interface | Keep away from switching converters and RF power stages |
| User controls | PTT input, hardware TX inhibit, rotary encoders, buttons, LEDs | Align with replaceable mechanical caps, boots, shafts, and case apertures |
| Display / expansion | Display FPC, debug, programming, expansion connectors | Connector orientation and cable bend radius must match enclosure |

## 3. Mechanical interface map

The enclosure currently suggests these external interfaces, all pending measurement and confirmation:

- Front: 2.8-inch touchscreen target and physical control wells.
- Side: PTT and TX-lockout apertures.
- Top: three antenna pass-throughs. Assign each connector to a specific RF subsystem only after antenna and RF architecture are frozen.
- Bottom: USB-C opening designed for 60 W USB Power Delivery input and USB data connection to a host computer.
- Rear: removable rear cover and battery-door concept; maximize removable battery capacity within the validated enclosure and thermal envelope.

Use board-mounted switches/encoders where practical. Exterior knobs and rubber caps must be replaceable without soldering. PTT must actuate a board-level switch through a sealed, replaceable boot or membrane. A separate hardware transmit-inhibit control must disable the transmitter electrically.

## 4. Design decisions that must be frozen before routing

These are blocking inputs, not details to guess:

1. **SDR coverage and bandwidth:** frozen first-prototype receive tuning goal is 100 kHz–6 GHz using separate HF (100 kHz–below 70 MHz) and wideband (70 MHz–6 GHz) paths. Tuning is sequential, not simultaneous full-span digitization. This is not a promise of uniform sensitivity or decoding at every frequency.
2. **VHF/UHF transmit:** the current first-prototype US transmit baseline is 144–148 MHz and 420–450 MHz, with a 15 W maximum RF output target and 5 W/10 W lower-power modes where supported. Treat 15 W as the desired maximum conducted output target, subject to band-specific RF design, thermal testing, battery current capability, antenna/matching, and legal authorization. Continuous 15 W operation in this compact enclosure is not yet established; duty-cycle and thermal derating must be specified and tested. The initial US band scope is frozen as 144–148 MHz and 420–450 MHz; the 420–430 MHz segment requires geographic lockouts and rule handling. Per-band duty cycle, emissions, mismatch behavior and thermal limits remain TBD.
3. **Compute:** select a processor/SoC that can support Linux, SDR processing, UI, offline maps, GNSS, and LoRa while fitting the single-PCB requirement. No plug-in compute module unless explicitly approved.
4. **Battery:** user requests the largest practical removable battery that fits the final internal envelope. Battery chemistry, cell configuration, dimensions, capacity, protection, maximum discharge current, and runtime remain TBD. Size the pack and power path for the transmitter's peak current as well as compute and receiver loads. Battery capacity cannot be maximized independently of PA heat, enclosure volume, safe cell spacing, and weight.
5. **Charging and USB data:** user requires **60 W USB-C Power Delivery input capability, with no lower-power design substitution**, and wants the same USB-C port to carry data to a computer. Design the port as a combined USB-C PD sink and USB data interface, with CC/PD negotiation, suitable USB data routing/ESD protection, and a host-accessible data interface. A 60 W input profile can be 20 V × 3 A, subject to source, cable, PD negotiation, and thermal constraints. The power path must manage charging current based on cell specifications and temperature; 60 W at the connector does not mean 60 W continuously reaches the battery.
   - Provide USB data access for channel import/export, backups, firmware/software updates, and file transfer.
   - Provide a documented host protocol/API for OUTPOST channel management, plus standard file formats such as CSV where practical.
   - **CHIRP compatibility is a software/protocol requirement, not automatic from having USB data.** CHIRP supports specific radio models and drivers; OUTPOST will need a dedicated CHIRP driver or a deliberately implemented compatible programming protocol, followed by testing with the CHIRP project. Do not claim native CHIRP support until a driver/protocol exists and is accepted/works in supported CHIRP builds.
   - Preserve built-in channel management even if a user never installs CHIRP. The USB link should enumerate reliably on common desktop operating systems; exact USB class/interface (for example, CDC serial plus a file-transfer interface) remains a design decision.
   - Support safe import validation, channel limits, backups/rollback, and explicit confirmation before writing radio memories or changing transmit-related settings.
6. **Display:** 2.8-inch touchscreen target accepted; exact module, dimensions, resolution, interface, connector, and touch controller TBD.
7. **Antenna system:** which three top ports are assigned to SDR, VHF/UHF, and LoRa; built-in antenna construction and RF switching strategy remain TBD.
8. **Audio:** speaker impedance/power, microphone type, headset/accessory connector remain TBD.
9. **Manufacturing:** PCB layer count and stack-up after RF review; component sourcing and PCBWay assembly availability at BOM freeze.

### SDR coverage engineering note

The 100 kHz–6 GHz target is likely to require more than one receiver/front-end path. For example, Analog Devices specifies 70 MHz–6 GHz receive coverage for its AD9361, so that class of RFIC alone does not cover the proposed HF range below 70 MHz. A separate HF-capable path, switching/filtering, and careful RF protection would be needed. The published tuning range of an IC also does not guarantee that a finished board has good sensitivity or linearity across that entire range; the matching networks, filters, antennas, layout, and strong-signal environment matter.

The SDR is receive-only by design. Its tuning range must not expand or enable the separate VHF/UHF transmitter. Frequency coverage also does not guarantee that every signal is unencrypted, decodable, or lawful to monitor in every circumstance.

### Scan and hold behavior

The receiver software shall provide both manual tuning and automatic activity scanning. Scanning operates over a user-configured scan list or frequency range with an explicit tuning step, dwell time, and squelch/signal-detection threshold; it must not blindly sweep every frequency from 100 kHz to 6 GHz at an impractically fine resolution.

Proposed user behavior:
- **Scan:** visit each configured channel/frequency in sequence and pause briefly to check for activity.
- **Activity stop:** when signal strength/audio activity exceeds the configured threshold for the required detection time, stop on that frequency and open the audio.
- **Resume:** when the signal drops below threshold, wait a configurable resume delay, then continue scanning. Provide a setting to remain parked instead.
- **Hold:** a short press or control action while scanning locks onto the current frequency; scanning remains stopped until resumed.
- **Priority channel:** optionally check a selected priority channel periodically while scanning.
- **Skip/edit:** allow users to skip noisy channels and save named scan lists.

The user interface must clearly show SCAN, HOLD, detected activity, current frequency, and the active scan list. A physical control should be able to start/stop scanning and hold on the current frequency without relying on the touchscreen. The scan engine is primarily software; the SDR hardware must expose usable signal-strength/activity information and support fast, stable retuning. Detection thresholds and dwell/resume timings remain configurable and must be validated with real signals.

## 5. Power and thermal architecture gates

The 15 W transmitter and 60 W charging requirement materially affect the board and enclosure. They must not be treated as independent low-power features.

- Establish separate peak and average power budgets for receive, compute, LoRa, GNSS, audio, transmit, and charging.
- Determine PA efficiency and worst-case DC input current at each supported transmit band and output level.
- Provide a dedicated high-current PA supply path, appropriate copper width/planes, decoupling, protection, and temperature sensing.
- Model and test PA heat dissipation, charger heat, processor heat, and battery temperature in the actual enclosure.
- Prevent charging and high-power transmit from exceeding cell, connector, PCB, or enclosure temperature limits. Define safe behavior such as reducing charge current or inhibiting transmit when required.
- Validate battery discharge current and runtime at realistic transmit duty cycles. A 60 W charger does not mean the battery can safely supply 60 W to the PA or that 15 W RF output is sustainable continuously.
- The design must remain one PCB; thermal spreaders, chassis coupling, and shield cans may be mechanical/thermal parts, not separate circuit boards.

## 6. Schematic and layout sequence

1. Create hierarchical schematics for power, compute, SDR, VHF/UHF, LoRa, GNSS, audio, controls, display, USB-C/PD/data, and expansion.
2. Select exact parts from manufacturer datasheets and verify lifecycle, footprint, pinout, voltage, current, and assembly availability.
3. Define power-tree budgets and protection before selecting regulators or routing high-current paths.
4. Complete RF partitioning, impedance requirements, filtering, shielding, antenna switching, and test access.
5. Reconcile board outline and connector locations against measured enclosure CAD.
6. Assign footprints and create placement constraints and keep-outs.
7. Route critical power, clocks, differential interfaces, USB, and RF nets using the selected stack-up.
8. Run ERC, DRC, power-integrity review, RF layout review, thermal review, and mechanical fit review.
9. Generate Gerbers, drill files, BOM with manufacturer part numbers, CPL/centroid, assembly drawings, and fabrication notes.
10. Order a prototype run; perform bring-up and conducted RF tests before field use or a production order.

## 7. Not yet safe to send to PCBWay

This work package does not contain a validated schematic, routable PCB layout, or manufacturing outputs. A PCBWay order must wait until exact components and footprints are selected, all electrical nets are defined, the layout is routed and reviewed, and the manufacturing files pass checks. In particular, do not guess the SDR tuner/ADC, VHF/UHF transceiver/PA, battery charger, or RF switch footprints.

## 8. Prototype acceptance tests

- Mechanical fit, screw alignment, connector access, display alignment, button feel, and battery insertion/removal.
- Power-on, shutdown, charging, battery protection, and measured runtime.
- Hardware TX inhibit under boot, reset, software crash, and fault conditions.
- SDR receive performance and receiver desense during other subsystem operation.
- VHF/UHF conducted output, harmonics/spurs, thermal rise, and antenna matching into suitable test equipment.
- LoRa regional configuration, output, receive performance, and antenna matching.
- GNSS acquisition and operation without network access.
- Audio noise, feedback, and intelligibility.
- Replaceability of PTT boot, knobs, membranes, and other wear parts without desoldering.
- Full 60 W USB-PD input and charging thermal test using a compliant source/cable and a representative battery pack.
- 15 W RF output, supply-current, thermal-rise, and duty-cycle tests on every intended transmit band.
- USB-C host data enumeration, reliable channel/file transfers, firmware update recovery, and simultaneous PD/data operation.
- CHIRP driver/protocol integration test, if compatibility is implemented.

**Engineering rule:** If a required value is unknown, mark it TBD and block the affected circuit. Do not silently invent a value just to make the schematic appear complete.


## 9. GPS-aware regional channel profiles

OUTPOST shall support location-aware channel planning so the user can enter a ZIP code to prepare a local profile, then use GNSS to update the active monitoring profile while traveling.

### User workflow
- **ZIP-code setup:** accept a ZIP code or named location, resolve it to an approximate geographic area, and offer the user a preview of the regional channel profile before saving it. ZIP code is an initial search area, not a precise position or a guarantee that every listed channel is receivable there.
- **Regional downloads:** allow users to download offline geographic packages for selected counties, cities, travel corridors, or larger regions. Packages may include map tiles, channel/frequency records, service labels, source/provenance, geographic applicability, and database version/expiry metadata.
- **GPS-based transitions:** while traveling, compare the GNSS position against the geographic applicability of saved profiles. When entering a new region (for example, driving from the Warsaw area toward Plymouth, Indiana), automatically load or recommend that region's monitoring scan list and show which profile is active.
- **No-network operation:** once downloaded, regional profiles and map data must remain usable without cellular or Wi-Fi connectivity. If no matching offline package exists, retain the last valid profile and clearly indicate that regional data is unavailable or stale.
- **User control:** provide automatic, manual, and locked-profile modes. Let the user preview changes, pin favorites, exclude channels, and restore the previous profile. Do not interrupt an active reception or user-initiated hold without a clear setting.
- **Safe behavior:** GPS-driven profile changes may alter receive/scan lists only. They must never enable transmit, change the hardware TX-inhibit state, authorize a frequency, or silently change transmit parameters. Transmit remains governed by explicit user mode selection, hardware inhibit, radio configuration, and applicable licensing/regulatory rules.

### Location and channel data requirements
- Store channel records with frequency, modulation/mode where known, bandwidth/tone parameters where applicable, service/category, source, last-verified date, and geographic coverage metadata. Unknown fields must remain unknown rather than being guessed.
- Distinguish a transmitter/site location from its service coverage area; do not assume a channel is receivable everywhere within a county or ZIP code.
- Support overlapping regions and deduplicate identical records while preserving source attribution and differing site-specific parameters.
- Use lawful, documented data sources and respect their licensing, redistribution, and attribution terms. Provide a way to refresh packages when connected and display data age.
- Include configurable location-boundary hysteresis and minimum dwell time to prevent rapid profile switching near county or coverage boundaries. Log profile transitions and provide a manual override.
- Do not imply that a database entry guarantees reception, that all listed communications are unencrypted, or that monitoring is lawful in every context.

### Verification
Test ZIP-code lookup, package download and integrity checks, offline map/channel access, GNSS loss and recovery, regional boundary transitions while driving, overlapping profiles, stale-data warnings, manual override, and confirmation that GPS profile switching cannot enable or configure transmission.


## Rev B mechanical envelope update

The external enclosure target is now **140 mm high × 65 mm wide × 35 mm maximum deep**. This supersedes the previous enclosure references in this Rev A floorplan. The PCB outline must still be derived from measured internal geometry and actual selected component footprints; do not use the enclosure's outside dimensions as a board outline. The one-integrated-PCB requirement and all unresolved component/RF/power design gates remain in force. See `hardware/REV-B-PCB-DESIGN-GATES.md` and `3d-print/REV-B-ENCLOSURE-ENVELOPE.md`.


## Rev B requirements freeze correction — 2026-11-27

This Rev A planning document is retained for historical floorplanning context. Its former 20 W transmit references are superseded: the current maximum target is 15 W, with 5 W and 10 W modes where supported. The first US transmit frequency baseline is 144–148 MHz and 420–450 MHz, subject to regional restrictions and operator authorization. The 100 kHz–6 GHz receive goal means sequential tuning across separate HF and wideband paths, not simultaneous capture of the entire span.

The current requirements baseline is [REV-B-REQUIREMENTS-FREEZE.md](REV-B-REQUIREMENTS-FREEZE.md). This document remains non-fabrication-ready; actual PCB geometry must be derived from measured internal enclosure dimensions.
