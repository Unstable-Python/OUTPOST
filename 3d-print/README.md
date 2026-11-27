# OUTPOST 3D-Printable Enclosure — v0.1

This directory contains the first printable physical mock-up for the OUTPOST handheld radio project.

## Files
- `OUTPOST_Enclosure.scad` — editable OpenSCAD source. Select the part by changing the final `part` variable to `"body"`, `"rear_cover"`, or `"battery_door"`.
- Generated STL files are built by the repository workflow and attached as a downloadable GitHub Actions artifact.

## Preliminary dimensions
- Main housing: 70 × 145 × 34 mm
- Rear cover: 70 × 145 × 2.4 mm
- Battery door panel: 48 × 78 × 2.4 mm

## Generate STL locally
Install OpenSCAD, then run these commands from this directory:

```sh
openscad -o OUTPOST_body.stl -D 'part="body"' OUTPOST_Enclosure.scad
openscad -o OUTPOST_rear_cover.stl -D 'part="rear_cover"' OUTPOST_Enclosure.scad
openscad -o OUTPOST_battery_door.stl -D 'part="battery_door"' OUTPOST_Enclosure.scad
```

## Suggested prototype print
- PETG for initial fit checks
- 0.20 mm layer height
- 4–5 perimeters
- 25–35% infill
- Print the body with its front face on the build plate and rear cavity facing upward
- Print the cover and battery door flat

## Important limitations
This is a preliminary fit and ergonomics mock-up, not a validated electronics enclosure. The cutouts are illustrative; component dimensions, connector types, antenna clearances, fasteners, and internal mounting must be verified before assembly. It is not waterproof, impact-rated, or RF-tested. Do not use it as a finished radio enclosure or transmit through an unvalidated RF installation.
