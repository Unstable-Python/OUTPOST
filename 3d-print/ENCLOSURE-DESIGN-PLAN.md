# OUTPOST Rev B — Enclosure Design Work Package

**Status: concept CAD only; dimensions and fit are not validated.**  
**Purpose:** Develop the printable enclosure in parallel with the single-board electronics design. The enclosure and PCB must be co-designed; neither is ready for fabrication.

## 1. Design approach

Use a parametric OpenSCAD model as the initial editable mechanical source. Keep major dimensions, wall thicknesses, corner radii, display position, controls, connector positions, antenna ports, bosses, and battery compartment as named parameters. Export separate STL files for printable parts and retain the source CAD in the repository.

The current CAD planning envelope is **180 × 100 × 65 mm** (width × height × maximum depth). This supersedes the legacy 140 × 65 × 35 mm target because repository documentation identifies an evaluated 4S2P Molicel P45B pack geometry that must be accommodated and reviewed. The 180 × 100 × 65 mm size is still a planning envelope, not a frozen size or proof that all electronics fit. The earlier target remains selectable in OpenSCAD only for comparison.

## 2. Intended construction

- Rugged handheld form inspired by the user's Baofeng UV-5RX, with rounded protective corners and a grippy outer profile.
- Front display opening sized around the accepted 2.8-inch touchscreen target; exact active area, module outline, FPC exit, and bezel dimensions must come from the selected display datasheet.
- Minimal front controls, with tactile physical controls sufficient for essential operation if the touchscreen fails.
- Side-mounted PTT and independent TX lockout controls, using replaceable boots or membranes.
- Three top antenna connector positions as provisional placeholders. Final connector types, spacing, and RF subsystem assignments require antenna and RF-layout decisions.
- Bottom USB-C opening with clearance for the connector shell and common cable overmolds.
- Removable rear cover and a separately serviceable removable-battery door. Battery cavity remains provisional until a real cell/pack is selected.
- Internal PCB standoffs/bosses aligned to the actual routed PCB, not assumed from the current mock-up.
- Replaceable wear components where practical: PTT boot, button caps, encoder knobs, display protector, antenna hardware, and rear/battery covers.

## 3. Mechanical design constraints

- Measure and model wall thicknesses, internal cavity, corner radii, fasteners, boss positions, display stack height, battery clearance, connector keep-outs, cable bend radii, and assembly access.
- Keep RF antenna structures and high-power PA heat paths away from battery cells and user-contact surfaces as required by RF and thermal analysis.
- Include strain relief and mechanical support for USB-C and antenna connectors; do not let cable or antenna insertion loads be carried only by solder joints.
- Provide sealing geometry only after the chosen gasket/material/process is known. Do not claim an IP rating from the current design.
- Avoid trapping heat around the 20 W RF PA, charger, or processor. Venting, chassis coupling, heat spreaders, and permitted surface temperatures must be evaluated against water/dust protection goals.
- Design for the selected print process, material, nozzle, tolerances, layer orientation, and fastening method. Printed prototypes are for fit and ergonomic validation, not assumed production-equivalent strength or RF performance.

## 4. Required CAD parts

1. Main front housing / structural shell.
2. Rear service cover.
3. Removable battery door and retention feature.
4. Display bezel or protector retainer.
5. Replaceable button caps and control boots as separate parts where appropriate.
6. Optional internal nonconductive antenna supports or cable guides, if the final RF design needs them.

## 5. Co-design sequence with the PCB

1. Select candidate display, USB-C receptacle, antenna connectors, switches/encoders, battery format, and fasteners using real datasheets/drawings.
2. Establish provisional component envelopes and keep-outs.
3. Define the PCB outline and mounting pattern from the internal cavity and component heights.
4. Place board connectors and controls to match housing apertures; verify access and cable/connector clearances.
5. Reserve RF isolation and PA/charger thermal paths.
6. Check battery insertion/removal, service access, and assembly order.
7. Export fit-check STLs and a mechanical drawing; inspect clearances and print a prototype.
8. Revise after physical fit, drop/handling, thermal, and water/dust-ingress tests.

## 6. Prototype acceptance checks

- Display visibility, bezel fit, touch access, and protection.
- Button, encoder, PTT, and TX-lockout operation with gloves and with the screen disabled.
- USB-C cable fit and connector strain relief.
- Antenna connector wrench/finger access and mechanical load support.
- Battery insertion, removal, retention, and safe clearance.
- PCB standoff alignment, screw access, and no component collisions.
- Grip, balance, weight, corner protection, and usability.
- Thermal rise during representative charging and transmit duty cycles.
- Enclosure integrity and water/dust testing only after sealing details are engineered.

## 7. Current limitations and blockers

The existing `3d-print/OUTPOST_Enclosure.scad` is now a parametric zoning and fit-check concept. It does not establish internal dimensions, final PCB outline, selected battery fit, display fit, RF performance, thermal adequacy, sealing, or impact resistance. No enclosure should be described as print-ready until it is checked against the selected components and assembled PCB.

Unknown dimensions remain explicitly TBD. The next useful inputs are actual component drawings/datasheets and a provisional battery format; the board and housing can be iterated together before the first print.


## Rev B envelope supersession

The current planning external envelope is **180 mm wide × 100 mm high × 65 mm maximum deep**. The Rev B OpenSCAD model exposes this default and retains the legacy 140 × 65 × 35 mm target as a selectable profile. Neither profile establishes internal cavity, battery, display, PCB, RF, thermal, or sealing fit. See `3d-print/REV-B-ENCLOSURE-ENVELOPE.md`.
