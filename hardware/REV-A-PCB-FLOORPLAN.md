# OUTPOST Rev A — PCB Floorplan and Schematic Work Package

**Status: preliminary engineering layout; not fabrication-ready.**  
**Purpose:** Turn the system architecture into a concrete PCB design plan before committing to exact footprints and routing.

## 1. Mechanical envelope reference

The current OpenSCAD concept enclosure is 70 × 145 × 34 mm. It is explicitly a fit mock-up, not electronics-ready or waterproof. It contains four internal mounting bosses near the corners, a front display aperture, four front control wells, side PTT and transmit-lockout apertures, three top antenna pass-throughs, and a bottom USB-C opening.

Do not assume a 70 × 145 mm PCB. The usable PCB outline must be derived from the measured internal cavity, wall thickness, boss diameters, screw access, display depth, battery volume, connector keep-outs, and assembly sequence. The present case has no verified PCB outline or component-height envelope.

## 2. Proposed board partitioning

Use one integrated mainboard wherever electrical, RF, thermal, and mechanical constraints permit. Do not use loose development boards in the production assembly. RF-critical sections may be shielded subassemblies only where measurement or component availability justifies them.

| Zone | Intended contents | Placement constraints |
|---|---|---|
| Compute / digital | Embedded compute SOM, storage, system controller, USB interfaces | Keep high-speed clocks and switching noise away from sensitive RF and audio sections |
| SDR receive | Tuner, ADC/demodulator, clock, RF input protection, switched preselection/filter banks | Isolated RF region; controlled-impedance routing; shield-can footprint; separate HF and VHF/UHF/microwave paths as needed |
| VHF/UHF radio | Dedicated transceiver and PA/front-end, filters, matching, antenna switch | Thermal path, RF shielding, short RF paths, separate antenna feed |
| LoRa | SX126x-class radio, matching network, filter, antenna feed | Separate RF region and antenna feed; US 902–928 MHz configuration subject to compliance review |
| GNSS | GNSS receiver and antenna interface | Keep clear of noisy digital and transmitter sections |
| Power | USB-C PD sink, charger/power path, battery protection/monitoring, regulators | Separate noisy/high-current paths from RF/audio; thermal and safety clearances |
| Audio | Codec, microphone input, speaker amplifier, accessory interface | Keep away from switching converters and RF power stages |
| User controls | PTT input, hardware TX inhibit, rotary encoders, buttons, LEDs | Align with replaceable mechanical caps, boots, shafts, and case apertures |
| Display / expansion | Display FPC, debug, programming, expansion connectors | Connector orientation and cable bend radius must match enclosure |

## 3. Mechanical interface map

The enclosure currently suggests these external interfaces, all pending measurement and confirmation:

- Front: display aperture and four tactile control wells.
- Side: PTT and TX-lockout apertures.
- Top: three antenna pass-throughs. Assign each connector to a specific RF subsystem only after antenna and RF architecture are frozen.
- Bottom: USB-C opening.
- Rear: removable rear cover and battery-door concept.

Use board-mounted switches/encoders where practical. Exterior knobs and rubber caps must be replaceable without soldering. PTT must actuate a board-level switch through a sealed, replaceable boot or membrane. A separate hardware transmit-inhibit control must disable the transmitter electrically.

## 4. Design decisions that must be frozen before routing

These are blocking inputs, not details to guess:

1. **SDR coverage and bandwidth:** proposed receive-only design goal is 100 kHz–6 GHz, using multiple switched RF front-end paths if necessary. This is a coverage target, not a promise of uniform sensitivity, simultaneous reception, or decoding at every frequency. Confirm the desired lower and upper limits after RF architecture and enclosure feasibility review.
2. **VHF/UHF transmit:** exact supported amateur bands, output power, duty cycle, and thermal limit.
3. **Compute:** exact SOM or processor, RAM/storage, Linux support, and connector/footprint availability.
4. **Battery:** chemistry, cell count, capacity, replaceable-pack dimensions, maximum charge current, and runtime target.
5. **Display:** exact module, dimensions, resolution, interface, connector, and touch controller.
6. **Antenna system:** which three top ports are assigned to SDR, VHF/UHF, and LoRa; built-in antenna construction and RF switching strategy.
7. **Audio:** speaker impedance/power, microphone type, headset/accessory connector.
8. **Manufacturing:** PCB layer count and stack-up after RF review; component sourcing and PCBWay assembly availability at BOM freeze.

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

## 5. Schematic and layout sequence

1. Create hierarchical schematics for power, compute, SDR, VHF/UHF, LoRa, GNSS, audio, controls, display, and expansion.
2. Select exact parts from manufacturer datasheets and verify lifecycle, footprint, pinout, voltage, current, and assembly availability.
3. Define power-tree budgets and protection before selecting regulators or routing high-current paths.
4. Complete RF partitioning, impedance requirements, filtering, shielding, antenna switching, and test access.
5. Reconcile board outline and connector locations against measured enclosure CAD.
6. Assign footprints and create placement constraints and keep-outs.
7. Route critical power, clocks, differential interfaces, and RF nets using the selected stack-up.
8. Run ERC, DRC, power-integrity review, RF layout review, thermal review, and mechanical fit review.
9. Generate Gerbers, drill files, BOM with manufacturer part numbers, CPL/centroid, assembly drawings, and fabrication notes.
10. Order a prototype run; perform bring-up and conducted RF tests before field use or a production order.

## 6. Not yet safe to send to PCBWay

This work package does not contain a validated schematic, routable PCB layout, or manufacturing outputs. A PCBWay order must wait until exact components and footprints are selected, all electrical nets are defined, the layout is routed and reviewed, and the manufacturing files pass checks. In particular, do not guess the SDR tuner/ADC, VHF/UHF transceiver/PA, battery charger, or RF switch footprints.

## 7. Prototype acceptance tests

- Mechanical fit, screw alignment, connector access, display alignment, button feel, and battery insertion/removal.
- Power-on, shutdown, charging, battery protection, and measured runtime.
- Hardware TX inhibit under boot, reset, software crash, and fault conditions.
- SDR receive performance and receiver desense during other subsystem operation.
- VHF/UHF conducted output, harmonics/spurs, thermal rise, and antenna matching into suitable test equipment.
- LoRa regional configuration, output, receive performance, and antenna matching.
- GNSS acquisition and operation without network access.
- Audio noise, feedback, and intelligibility.
- Replaceability of PTT boot, knobs, membranes, and other wear parts without desoldering.

**Engineering rule:** If a required value is unknown, mark it TBD and block the affected circuit. Do not silently invent a value just to make the schematic appear complete.
