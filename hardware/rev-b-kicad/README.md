# OUTPOST Rev B KiCad working files

Copied from the connected development workstation on 2026-11-28.

## Current status — engineering hold

- The schematic is an architecture-level drawing, not a pin-level electrical schematic.
- The PCB is a scaffold only: it has no populated footprints, routing, vias, copper zones, or finished board outline.
- The architecture-page ERC reported zero violations; this is not electrical design validation.
- The existing PCB DRC audit reports an invalid/incomplete Edge.Cuts outline.
- No Gerbers, drill files, production BOM, CPL/placement file, or manufacturing release package is approved.
- Do not connect a live battery pack or submit these files for fabrication/assembly.

## Battery/BMS engineering notes

The BQ7694202PFBR and BQ771817DPJT are research candidates. The worksheet records the TI 4S cell-input mapping and datasheet-based secondary-protector topology, but does not constitute a complete BMS circuit. Cell MPN/datasheet, protection thresholds, FETs, shunt, fuses, thermistors, balance network, connector and fault interfaces remain open.

## Files

- Native KiCad project: `OUTPOST_RevB.kicad_pro`, `.kicad_sch`, `.kicad_pcb`.
- BMS: `BQ76942-4S-IMPLEMENTATION-WORKSHEET.md`, `BATTERY-BMS-DOWNSELECT-2026-11-27.md`.
- Charging: `BQ25756-4S-60W-DESIGN-CALCULATIONS.md`.
- Status/gates: `DELIVERABLE-TRACKER.md`, `DESIGN-GATES.md`, `PROJECT-CLOSEOUT-2026-11-27.md`.
- PCBWay: `PCBWAY-*.md`.

These files are engineering work in progress, not a certified or production-ready radio design.
