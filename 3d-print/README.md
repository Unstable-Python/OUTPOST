# OUTPOST Rev B Enclosure CAD

This directory contains the editable OpenSCAD enclosure concept and the workflow used to export fit-check STL files.

## Files

- `OUTPOST_Enclosure.scad` — parametric source for the main body, rear cover, and battery-door panel.
- The GitHub Actions workflow exports three STL files as a downloadable build artifact.

## Current modeled envelope

- Main housing external target: **65 × 140 × 35 mm** (width × height × maximum depth).
- Rear cover panel: **65 × 140 × 2.4 mm**.
- Battery-door panel: approximately **44.6 × 75.3 × 2.4 mm**.

These are dimensions of the current scaled CAD geometry, not verified internal clearances or proof that selected electronics fit. The model's screen, control, antenna, USB-C, and mounting features remain placeholders pending exact component drawings and PCB geometry.

## Generate STL locally

Install OpenSCAD, then run these commands from this directory:

```sh
openscad -o OUTPOST_body.stl -D 'part="body"' OUTPOST_Enclosure.scad
openscad -o OUTPOST_rear_cover.stl -D 'part="rear_cover"' OUTPOST_Enclosure.scad
openscad -o OUTPOST_battery_door.stl -D 'part="battery_door"' OUTPOST_Enclosure.scad
```

## Fit-check print starting point

- PETG may be used for an initial fit-check prototype.
- 0.20 mm layer height, 4–5 perimeters, and 25–35% infill are starting suggestions, not validated production settings.
- Inspect the exported meshes and verify printer tolerances before assembly.

## Limitations

This is preliminary concept CAD, not a validated electronics enclosure. The repository currently contains no vendor STEP/STL component models and no finalized PCB outline or component placement. Battery, display, connector, control, RF-spacing, and internal mounting fit therefore remain unverified. No waterproofing, impact, thermal, or RF-performance rating is established by this model.
