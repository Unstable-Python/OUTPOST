# OUTPOST Rev B — Native KiCad Capture Readiness and Release Gate

**Date:** 2026-11-27  
**Status:** capture inputs improved; no native schematic or PCB files have been generated or validated.

## 1. Work completed toward native capture

- BK4819 Rev.1.0 datasheet copy reviewed and QFN32 pin table transcribed into `REV-B-BK4819-PINMAP.csv`.
- BK4819 RF port guidance, 26 MHz reference and three-wire SPI interface documented in `REV-B-BK4819-DATASHEET-REVIEW.md`.
- Mitsubishi RA30H1317M1 and RA30H3847M1 package terminals, 12.5 V drain, VGG bias, 50-ohm test conditions and typical 15 W curve estimates documented.
- Main-board TX net names and hardware safety sequencing defined in `REV-B-TX-MAINBOARD-INTEGRATION.md`.
- Main-board sheet partition and power/RF architecture are recorded in `REV-B-BLOCK-SCHEMATIC.md`.
- Preliminary BOM and circuit decisions updated with current candidates and unresolved components.

## 2. Why a complete native KiCad design is not being fabricated from these documents

The current execution environment has no `kicad-cli`, `eeschema` or SKiDL installation. An attempted package-manager refresh timed out. There is consequently no available native schematic parser/ERC or PCB DRC engine in this environment.

More importantly, several safety-critical component-level inputs remain unresolved:
- BK4819 manufacturer-controlled package drawing, reference layout and register/initialization material.
- Exact footprints and land patterns for Mitsubishi PA modules, RF driver, high-power switches, filters, couplers, connectors and power-stage components.
- LM5176 external FET/inductor/compensation calculations and layout constraints.
- BQ76952 cell protection external parts and connector pinout.
- Exact Zynq package/pin mapping, DDR routing constraints, power sequencing and verified boot memory.
- AD9361/AD9230 reference clock, RF front-end and LVDS interface component implementation.
- Full thermal/mechanical stack and connector/antenna placement.

Creating a placeholder `.kicad_sch` or `.kicad_pcb` and calling it a complete design would be misleading and unsafe. No placeholder is presented as a fabrication deliverable.

## 3. Required next native-CAD workflow

1. Create the KiCad project and hierarchical sheet set from `REV-B-BLOCK-SCHEMATIC.md`.
2. Build and review the BK4819 symbol from `REV-B-BK4819-PINMAP.csv`; confirm the package and exposed-pad details with Beken before footprint release.
3. Build symbols/footprints from manufacturer land patterns, not generic package guesses.
4. Capture and peer-review the battery/BMS, USB-C PD/charger, power tree, RF TX, receive paths, Zynq/DDR and safety supervisor sheets.
5. Run ERC, resolve every error and document intentional no-connects/power flags.
6. Place components and route with RF, high-current and digital return domains planned explicitly.
7. Run DRC, impedance/stack-up checks, thermal/current-density checks and independent review.
8. Generate Gerbers, drill, BOM, CPL, assembly drawings and fabrication notes only after all gates pass.

## 4. Release status

**Manufacturing HOLD — NOT READY TO ORDER.**

This file records the work completed and the exact blockers. It does not claim that a native KiCad schematic, PCB, ERC/DRC or manufacturing package exists.
