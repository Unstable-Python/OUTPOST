# OUTPOST Rev A — Full-System PCB Architecture

**Status:** Architecture baseline / not yet fabrication-ready  
**Project:** OUTPOST — Off-grid Utility & Portable Operations System Technology  
**Mechanical reference:** Existing concept enclosure is 70 × 145 × 34 mm. This is a packaging target only; internal clearances and mounting geometry must be re-measured before PCB layout.

## Design intent

Rev A is intended to be a single custom motherboard, manufactured and assembled by PCBWay, with all major electronic subsystems mounted directly to the PCB. The printed enclosure should accept the assembled board and separately connected user-interface and electromechanical parts. This document is a design baseline, not a claim that the hardware has been electrically validated.

## Required integrated subsystems

1. Embedded Linux compute module or compact SOM for the main UI, SDR applications, mapping, GPS services, logging, and system coordination.
2. Receive-only wideband SDR chain on the motherboard: tuner, ADC/demodulator, clocking, RF input protection, filtering, and controlled RF routing. Select exact tuner/ADC after frequency coverage and simultaneous bandwidth are specified.
3. Dual-band VHF/UHF amateur transceiver subsystem, with a dedicated RF transceiver and suitable PA/front-end, filtering, matching, and antenna switching. Exact band plan, output power, and thermal budget must be validated.
4. 915 MHz US-region LoRa subsystem using a supported SX126x-class radio and suitable RF matching/filtering.
5. Compact GNSS receiver and antenna interface.
6. APRS support through the VHF/UHF radio, GNSS, and audio/data path; validate modem implementation and radio compatibility.
7. Audio codec, microphone input, speaker amplifier, speaker output, and accessory audio interface.
8. Display FPC connector, physical buttons, rotary encoder, status indicators, and tactile PTT input.
9. Battery monitoring, protected battery connection, USB-C PD sink/charging architecture, power-path management, and regulated rails.
10. Hardware transmit-inhibit circuit. Receive-only mode must electrically inhibit the transmitter independently of application software. Include a safe default state on reset, boot failure, or controller fault.
11. Debug/programming headers or test pads for compute, MCU, RF control, power rails, and manufacturing test.

## RF and safety partitioning

- SDR receive, VHF/UHF transceiver, and LoRa must have distinct RF signal paths and antenna ports.
- Do not connect transmitter output to the SDR input. Provide isolation, filtering, grounding, shielding provisions, and a defined antenna-switching strategy.
- Use a hardware interlock to prevent unintended PTT. Software controls may request transmit but cannot override the physical transmit-inhibit state.
- Default transmitter state is disabled during power-up, reset, firmware update, and fault conditions.
- Include RF test points or connectorized test access suitable for conducted testing into a dummy load.
- Validate conducted emissions, receiver desense, harmonics/spurs, thermal rise, and antenna matching before field use.
- Amateur transmit functions must be limited by operator privileges, configured region, and applicable regulations. No cellular, public-safety, or other unauthorized transmit capability is implied.

## Mechanical and manufacturing requirements

- Design PCB outline and mounting holes only after the enclosure CAD is measured and reconciled with connector, display, battery, antenna, and button locations.
- Prefer SMT components and integrated ICs over plug-in development boards.
- Keep antennas, RF connectors, display, battery, speaker, microphone, and any high-current connections as deliberate mechanical interfaces.
- Add fiducials, tooling/assembly clearances, polarity marks, reference designators, test pads, and accessible programming points.
- Choose PCB layer count, stack-up, copper weight, impedance-controlled RF traces, surface finish, and via strategy with PCBWay based on the selected RF components and layout.
- Generate Gerbers, drill files, board outline, BOM with manufacturer part numbers, CPL/centroid file, assembly drawing, and fabrication notes only after the design passes ERC/DRC and engineering review.

## Power architecture

- Define battery chemistry, cell count, capacity, maximum charge current, system peak current, and thermal limits before selecting the charger or USB-C PD controller.
- USB-C PD input power is negotiated and managed; it is not connected directly to the cells.
- Separate noisy/high-current transmitter and digital rails from sensitive RF and audio rails using an engineered power tree.
- Include battery temperature sensing, over-current/over-voltage/under-voltage protection, and safe shutdown behavior.

## Design gates before PCBWay order

1. Freeze target receive frequency range, instantaneous bandwidth, modulation/software requirements, and SDR performance.
2. Freeze VHF/UHF bands, legal transmit power target, duty cycle, and thermal limits.
3. Freeze LoRa region (US 902–928 MHz), antenna, and regulatory configuration.
4. Select compute SOM and confirm Linux driver/software compatibility.
5. Select GNSS, audio, power-management, display, and RF components with manufacturer datasheets.
6. Measure the enclosure and confirm all mechanical interfaces.
7. Complete schematic, power-tree analysis, RF partitioning, and component availability review.
8. Complete ERC/DRC, impedance/stack-up review, assembly review, and test-plan review.
9. Order a prototype run and validate before calling the board plug-and-play.

## Current known risks

- A fully integrated SDR and dual-band transmitter in a handheld enclosure is an RF coexistence challenge; desense and transmitter leakage must be measured.
- Compute-module selection, heat dissipation, battery capacity, and PCB area may force a larger enclosure or a two-board arrangement.
- Exact receiver frequency coverage and instantaneous bandwidth are not yet frozen.
- Exact VHF/UHF RF architecture and transmit power are not yet frozen.
- PCBWay assembly availability and lifecycle for every selected component must be checked at BOM freeze.
- The existing enclosure is a preliminary print and is not yet a validated fit for electronics.

## Definition of done

Rev A is ready to submit to PCBWay only when the schematic and layout are complete, all parts are orderable, fabrication and assembly outputs are generated, mechanical fit is checked, ERC/DRC are clean or documented, and a test plan exists. It is not considered plug-and-play until a prototype has passed bring-up, RF, power, thermal, and enclosure-fit testing.
