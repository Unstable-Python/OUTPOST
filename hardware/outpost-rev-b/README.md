# OUTPOST Rev B — Atopile project shell

**Status:** native Atopile/KiCad tooling shell only; not an electrical schematic or PCB.

This project was created with Atopile 0.2.69 and generated a native KiCad layout project.
Atopile's build completed successfully and produced an empty netlist, BOM and layout
module map. It does not contain selected components, nets, a release board outline,
stack-up or manufacturing package.

## Current outputs

- `elec/src/outpost-rev-b.ato` — minimal GND-only module shell
- `elec/layout/default/outpost-rev-b.kicad_pcb` — generated 40 × 40 mm template layout
- `ato.yaml` — default build entry
- `build/` — generated build artifacts (ignored by Git)

## Release hold

Do not interpret the generated KiCad project or a zero-violation DRC result as electrical
validation. The template layout has no placed components and no OUTPOST PCB outline.

Before this shell can become a board:

1. Select controlled, exact MPNs and manufacturer footprints.
2. Capture the complete power, battery/BMS/charger, RF, compute, memory, USB, LoRa,
   GNSS, display, control and hardware-safety netlists.
3. Derive Edge.Cuts, stack-up and component placement from measured enclosure/component
   drawings.
4. Run clean Atopile build, LibrePCB/KiCad ERC/DRC and independent layout review.
5. Generate and validate Gerbers, drill, BOM, CPL and fabrication/assembly data.
6. Complete staged and measured RF/battery/thermal/safety bench validation.