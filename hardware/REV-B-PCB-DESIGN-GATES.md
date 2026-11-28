# OUTPOST Rev B — PCB Design Status and PCBWay Gate

**Status: architecture / placement planning only. NOT a fabrication-ready PCB.**

## Mechanical target

The superseding CAD planning profile is **180 mm wide × 100 mm high × 65 mm maximum depth**. The legacy 140 × 65 × 35 mm profile is retained only as historical comparison geometry. Neither profile is the PCB outline or a validated battery-compatible enclosure. The PCB outline must be derived from the measured internal cavity, wall thickness, mounting bosses, qualified battery pack, display, connectors, antenna hardware and service clearances.

## Preserved project requirements

- Exactly **one integrated PCB** for the electronic subsystems; no daughterboards or plug-in radio modules without explicit approval.
- 2.8-inch touchscreen target and physical controls for essential operation if the screen fails.
- Receive-only SDR path, separate VHF/UHF transceiver/PA path, and dedicated LoRa RF path.
- Distinct RF paths, shielding, filtering, grounding and antenna interfaces; never connect transmitter output directly to the SDR input.
- Hardware transmit inhibit with a safe disabled state at boot, reset and fault.
- GNSS, audio, display/control interfaces, USB-C PD/data and battery protection/power management.
- Existing architecture targets such as 100 kHz–6 GHz receive coverage, 15 W maximum transmit target and 60 W USB-C PD input remain engineering targets only; none is validated by this document.

## Why the PCB is not ready for PCBWay

A manufacturable board requires exact component part numbers and datasheets, verified footprints, a complete schematic/netlist, power-tree calculations, RF partitioning, impedance/stack-up decisions, routed copper, mechanical fit review, ERC/DRC review and generated manufacturing files. These are not yet complete.

Critical unresolved selections include:
- SDR tuner/receiver architecture and the separate HF path needed if the 100 kHz lower target is retained.
- Exact VHF/UHF transceiver and PA design, supported bands, output power, duty cycle and thermal strategy.
- Compute SoC and memory/storage.
- LoRa IC and US-region RF matching/filter network.
- GNSS, audio codec/amplifier, display/touch controller and control interfaces.
- Battery chemistry/cell configuration, charger, USB-C PD controller and protection devices.
- RF switches, filters, matching components, antenna connectors and shield-can dimensions.

Guessing these would create a board that may not work, may not fit, and could waste the user's PCBWay order.

## PCBWay deliverables checklist

Before requesting fabrication/assembly pricing, produce and review:
1. KiCad project and complete schematic.
2. Routed PCB with board outline and mechanical holes.
3. Gerber layers and plated/non-plated drill files.
4. BOM with manufacturer part numbers and approved sourcing options.
5. CPL/centroid placement file for assembly.
6. Assembly drawing, stack-up, copper weight, finish and fabrication notes.
7. ERC/DRC reports and mechanical fit review.
8. Bring-up, power, RF, transmit-inhibit and thermal test plan.

PCBWay's online quote page accepts Gerber uploads for board fabrication and supports assembly quoting when BOM/CPL files are supplied. An online quote is not meaningful until those files describe the actual design.

## Current disposition

- [x] Record the superseding 180 × 100 × 65 mm CAD planning profile and retain the 140 × 65 × 35 mm profile only as historical comparison geometry.
- [x] Preserve the one-PCB requirement and existing subsystem architecture.
- [ ] Freeze exact components and datasheet footprints.
- [ ] Complete schematic and power/RF reviews.
- [ ] Complete routed PCB and ERC/DRC.
- [ ] Verify board-to-enclosure fit.
- [ ] Generate Gerbers, drill, BOM and CPL.
- [ ] Submit files to PCBWay for an actual quote.

**Do not order a PCB from the current floorplan or this status document.**


## User-confirmed Rev B correction — 2026-11-27

The maximum VHF/UHF transmit target is **15 W**, not 20 W. Lower 5 W and 10 W modes are desired where supported. All PA selection, battery-current and thermal calculations must use the 15 W RF output target and the actual band-specific PA efficiency/duty cycle.

The current compute evaluation primary is XC7Z020 CLG400; XC7Z035 is a fallback only if measured HDL resource/timing requirements demand it. See [compute down-select and power feasibility](REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md).
