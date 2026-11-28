# OUTPOST Rev B — LibrePCB CAD Switch

**Status:** tool migration decision.

Atopile 0.2.69 is also installed as a code-first native KiCad build tool. It has created
`hardware/outpost-rev-b` as an empty project shell; the shell builds, but has no
components, electrical nets or release board geometry.

LibrePCB 2.1.1 replaces KiCad for the next native OUTPOST Rev B electrical capture.
KiCad files and reports remain historical evidence only and must not be treated as a
completed electrical or manufacturing package.

## LibrePCB workflow

- Create the native LibrePCB project, library and assembly variants.
- Capture exact symbols, component symbols, packages/footprints and MPN attributes.
- Capture USB-C/PD/charger, 4S battery/BMS, TX inhibit, PA supply, RF, compute,
  DDR/boot, LoRa, GNSS, audio, display and controls.
- Configure net classes, DRC settings, stack-up and fabrication output jobs.
- Run LibrePCB ERC and DRC with no unexplained approvals or ignored release checks.
- Export schematics, BOM, assembly/PnP, Gerber/Excellon fabrication data and reports.
- Independent electrical/RF/battery/safety and DFM/DFA review remains required.

## KiCad disposition

Existing KiCad files show an architecture-only schematic and empty PCB scaffold. Their
ERC/DRC reports are not production evidence. They may remain in the repository as
superseded historical files, but no PCBWay release should depend on their contents.

## Stop rule

Do not create guessed LibrePCB symbols, footprints, nets or values. Controlled manufacturer
datasheets, package drawings and 3D models are required before component capture. Bench
measurements remain required before RF, battery, thermal or TX-safety release.
