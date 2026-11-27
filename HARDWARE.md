# OUTPOST Hardware Architecture

**Status: preliminary research only. Historical candidates below are superseded where they conflict with Rev B. No parts list in this document is a validated final design.**

## Architecture overview

OUTPOST should be designed as independent subsystems connected through documented interfaces:

- Compute and user interface
- SDR receive chain
- Separate VHF/UHF conventional FM transceiver
- Dedicated LoRa mesh radio
- GPS receiver and offline storage
- Audio input/output and physical controls
- Battery, charging, and power distribution

The receiver, transmitter, and LoRa radio must not be treated as one shared RF device. Their antennas, filters, power rails, and physical placement require an RF integration plan.

## Candidate components

| Function | Candidate | Validation needed |
|---|---|---|
| Compute | Raspberry Pi Zero 2 W | Benchmark concurrent SDR, UI, map, and mesh workloads; compare stronger SBCs. |
| SDR receive | RTL-SDR Blog V4 | Confirm supported software, antenna/filter plan, USB stability, heat, and local signal environment. |
| FM radio | SA818 VHF or UHF variant | Confirm exact band variant, interface, RF output, filtering, legal configuration, and thermal behavior. |
| LoRa | Meshtastic-supported SX1262-based module | Confirm regional frequency plan, power limits, antenna, firmware, and host interface. |
| Display | Small touchscreen, initially ~2.4 in | Confirm driver support, touch usability, brightness, and power draw. |
| GPS | Compatible GNSS receiver | Confirm antenna placement, acquisition time, and operation without network access. |
| Audio | Speaker, microphone, amplifier | Confirm levels, noise, feedback, and audio routing. |
| Power | Protected battery and USB-C PD charger/power path | Select cells and circuitry only after load, charge, protection, and thermal analysis. |

## RF separation and coexistence

- Keep SDR receive, VHF/UHF transmit, and LoRa RF paths separate.
- Use appropriate filters, shielding, grounding, antenna separation, and controlled routing.
- Evaluate receiver desense and intermodulation while other radios are active.
- Do not connect transmitter output directly to an SDR input.
- Conduct initial transmitter testing into an appropriately rated dummy load with suitable test equipment.
- Do not assume simultaneous transmit and receive will work; validate each combination independently.

## Compute and bandwidth

The RTL-SDR Blog V4 is a receive-only SDR with roughly 2.4 MHz of stable instantaneous bandwidth in typical configurations. It does not digitize the entire radio spectrum simultaneously. The system must tune or scan within supported bandwidth and processing limits.

The Raspberry Pi Zero 2 W has 512 MB RAM and a 1 GHz quad-core processor. It is a low-cost candidate for early experiments, but may not support the complete workload at once. Benchmark before committing; a stronger single-board computer may be necessary.

## Power and charging

The 60 W USB-C Power Delivery figure is an aspirational maximum input target, not a promised battery charge rate. USB-C PD negotiation, charger topology, battery chemistry, cell configuration, protection, temperature sensing, thermal limits, and system load all determine actual behavior. Do not connect a battery directly to a USB-C input.

Required design work:
- Establish peak and average current for each subsystem.
- Define safe battery chemistry and series/parallel configuration.
- Select a compatible protected battery-management and charging solution.
- Include over-current, over-voltage, under-voltage, short-circuit, and temperature protection as appropriate.
- Validate thermal performance during charging and simultaneous radio use.
- Measure real runtime under defined test scenarios.

## Mechanical design

The initial enclosure target of approximately 120 × 62 × 42 mm is only a concept reference. Final dimensions depend on battery, antennas/connectors, display, controls, RF shielding, heat dissipation, and service access. Design the enclosure only after bench prototypes establish component placement and thermal/RF constraints.

### Modular controls and field repairability

OUTPOST should use a serviceable enclosure with replaceable exterior mechanical parts. Frequently handled parts must be replaceable independently rather than requiring replacement of the complete radio or mainboard.

Design requirements:
- Make the push-to-talk (PTT) button cover, volume knob, channel-selector knob, power-button cover, and other frequently used rubber or plastic control pieces individually replaceable.
- Use mechanically retained button caps, rubber boots, membranes, or gaskets that can be removed and replaced without desoldering the mainboard.
- Mount electrical tactile switches and rotary encoders on the mainboard or on a documented, replaceable control interface. Knobs and external button covers should mechanically actuate those components.
- Use consistent fasteners and repeatable mounting features wherever practical, with service access that does not require destroying the enclosure.
- Design seals and button boots to protect against dust, moisture, and impact; validate the finished enclosure rather than assuming a rubber cover alone makes it weatherproof.
- Make the display protector/bezel, enclosure halves, and external antenna connector hardware serviceable where practical.
- Publish dimensions, drawings, material guidance, and part identifiers for replacement exterior parts so they can be reproduced or sourced separately.
- Avoid making routine replacement of a worn rubber cover, knob, or button require replacing the PCB, display, or entire housing.

The goal is field repairability: a user should be able to replace a worn or damaged exterior control part with basic tools and a separately available replacement part. The mainboard remains the integrated electronics assembly; modular mechanical parts must not compromise its electrical, RF, sealing, or structural requirements.

## Prototype validation checklist
- [ ] Verify each module independently before integration.
- [ ] Record current draw in idle, receive, transmit-test, GPS, display, and mesh modes.
- [ ] Measure temperatures during sustained operation and charging.
- [ ] Verify USB and serial interfaces under load.
- [ ] Test receiver sensitivity/desense with other subsystems active.
- [ ] Verify hardware transmit inhibit electrically, including startup and fault cases.
- [ ] Document antenna and filter configurations.
- [ ] Record exact part numbers, revisions, firmware, and test results.
- [ ] Verify exterior buttons, rubber boots, knobs, and seals can be replaced without desoldering or replacing the mainboard.
- [ ] Test replacement parts for retention, tactile feel, wear, impact resistance, and dust/moisture sealing.


## Rev B enclosure envelope

The current external target is **140 mm high × 65 mm wide × 35 mm maximum deep**, superseding the earlier 120 × 62 × 42 mm concept. This is an external packaging target only; it does not establish internal cavity dimensions, battery fit, PCB outline, RF clearance, thermal adequacy, or ingress protection. See `3d-print/REV-B-ENCLOSURE-ENVELOPE.md` and `hardware/REV-B-PCB-DESIGN-GATES.md`.


## Rev B superseding architecture notice

The early Raspberry Pi Zero 2 W, RTL-SDR Blog V4 and SA818 entries above are historical bench-prototype candidates only. They are not approved for the Rev B integrated PCB. The current Rev B requirement is one integrated main PCB with soldered-down compute, SDR, separate VHF/UHF transmitter, LoRa, GNSS, power and user-interface circuitry; no plug-in radio or compute modules without explicit user approval.

Current first-prototype baseline:
- Receive: sequential tuning from 100 kHz to 6 GHz using separate HF and 70 MHz–6 GHz wideband paths.
- Transmit: separate US amateur VHF/UHF path, initially scoped to 144–148 MHz and 420–450 MHz; 15 W maximum target with lower 5 W/10 W modes desired. Regional/legal restrictions and per-band RF design remain mandatory.
- Compute: XC7Z020-CLG484 preferred package candidate; XC7Z035 fallback only if HDL resource/timing evidence requires it.
- LoRa: SX1262 bare-IC candidate for US 902–928 MHz, not a module.
- Display: 2.8-inch touchscreen target.
- Power: removable Li-ion pack, 72-hour normal field-use target, USB-C PD input up to 60 W.

The controlling Rev B decisions are in [hardware/REV-B-REQUIREMENTS-FREEZE.md](hardware/REV-B-REQUIREMENTS-FREEZE.md). Do not use the historical module list as the Rev B BOM.
