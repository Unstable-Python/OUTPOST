# OUTPOST Rev B Enclosure CAD

This directory contains the editable OpenSCAD planning model and the workflow used to export fit-check STL files.

## Files

- `OUTPOST_Enclosure.scad` - parameterized source for the main body, rear cover, and battery-door panel.
- The GitHub Actions workflow exports three STL files as a downloadable build artifact.

## Current modeled envelope

- Default planning envelope: **180 × 100 × 65 mm** (width × height × maximum depth).
- The earlier **65 × 140 × 35 mm** target remains selectable with `-D 'envelope="legacy"'`.
- Rear cover panel: **180 × 100 × 2.4 mm** in the default planning envelope.
- Battery-door panel: **140 × 57 × 2.4 mm** by an unresolved pouch-pack cavity estimate. These dimensions are not pack-approved.

The planning envelope supersedes the legacy target because the evaluated battery/PA/display
stack cannot be established in the smaller target. These values are not verified
internal clearances or proof that selected electronics fit.

The display, USB-C, PTT, TX-lockout, rear fastener, PCB bosses and battery cavity features
remain placeholders until exact drawings are available. The battery cavity is a clearly named
provisional 130 × 47 × 50 mm envelope in the OpenSCAD source; it is not a qualified pack model.

## Generate STL locally

Install OpenSCAD, then run these commands from this directory:

```sh
openscad -o OUTPOST_body.stl -D 'part="body"' -D 'envelope="planning"' OUTPOST_Enclosure.scad
openscad -o OUTPOST_rear_cover.stl -D 'part="rear_cover"' -D 'envelope="planning"' OUTPOST_Enclosure.scad
openscad -o OUTPOST_battery_door.stl -D 'part="battery_door"' -D 'envelope="planning"' OUTPOST_Enclosure.scad
```

## Fit-check print starting point

- PETG may be used for an initial fit-check prototype.
- 0.20 mm layer height, 4–5 perimeters, and 25–35% infill are starting suggestions, not validated production settings.
- Inspect the exported meshes and verify printer tolerances before assembly.

## Limitations

This is preliminary concept CAD, not a validated electronics enclosure. The repository currently contains no vendor STEP/STL component models and no finalized PCB outline or component placement. Battery, display, connector, control, RF-spacing, and internal mounting fit therefore remain unverified. No waterproofing, impact, thermal, or RF-performance rating is established by this model.
