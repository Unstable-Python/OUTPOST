# OUTPOST Rev B Mechanical Fit Analysis

**Status:** Preliminary CAD zoning analysis. No physical fit, thermal, RF, water/dust ingress,
drop, or impact performance has been validated.

## External CAD status

The OpenSCAD model now defaults to a 180 mm wide x 100 mm high x 65 mm maximum-depth
planning envelope. The former 140 mm high x 65 mm wide x 35 mm maximum-depth target remains
available as a legacy comparison profile. The planning envelope is superseding only for CAD
zoning: it is not a board outline or fabricated enclosure specification.

## Battery packaging

The repository now evaluates a qualified flat pouch-cell pack rather than a P45B cylinder
assumption. The mechanical model temporarily reserves a 130 x 47 x 50 mm pouch cavity
envelope. That value is an inquiry/zoning estimate, not a manufacturer pack dimension.

A qualified pack assembler must supply the actual finished pack length, width, thickness,
tab envelope, connector, thermistors, fuse, restraint and swelling clearance. The battery
is not approved for field use from this analysis, and this 130 x 47 x 50 mm cavity does not
prove pack, holder, connector or removal fit.

## PCB and component evidence

The KiCad Rev B PCB currently contains no Edge.Cuts outline, footprints, copper, mounting
holes, or component placement. It therefore provides no usable PCB outline or mounting
location. The following preliminary BOM dimensions are evidence for zoning only:

- XC7Z020-CLG484 candidate CSPBGA: 19 x 19 mm package
- BK4819 bare IC candidate: 4 x 4 mm QFN32 vendor-page package
- TPS26750 candidate: 4 x 4 mm VQFN
- BQ25756 candidate: 6 x 5 mm VQFN
- BQ76952 candidate: 7 x 7 mm TQFP
- 2 m PA module candidate: 67 x 19.4 x 9.9 mm
- 70 cm PA module candidate: 67 x 19.4 x 9.9 mm

These component packages do not establish PCB position, stack height, heatsinking,
clearance, connector support, RF isolation, or complete board dimensions.

## Display and controls

The selected 2.8-inch touchscreen module is unresolved. The CAD uses a visually useful
61 mm wide x 46 mm high opening estimate and a 2.2 mm raised-bezel rail. This estimate
is not a selected module outline or active-area dimension.

The display decision must provide:

- Complete module outline
- Active-area outline
- Cover-glass/bezel stack
- FPC location, routing, bend radius and connector height
- Touch-controller stack and fastener/retainer clearance

PTT, TX-lockout, speaker, volume/encoder and tactile-control locations remain placeholders.
No switch actuation height or connector actuation travel is modeled.

## USB-C and antenna interfaces

The USB-C opening is a 18 x 10 mm estimated envelope for CAD visualization. The receptacle
part number, shell height, PCB location, insertion depth, cable-overmold clearance and strain
relief are unresolved.

Antenna connector positions and types are not modeled. The RF design must establish separate
antenna assignments, connector types, panel thickness, wrench clearance and solder-joint
mechanical support before connector cutouts are finalized.

## Mounting and service access

The rear-cover screw pattern is a removable concept only. There is no PCB-derived mounting
pattern and no verified boss height or screw engagement. Board bosses must be relocated after
the Edge.Cuts outline and component courtyards exist.

The rear cover and battery door are independent exports. Neither demonstrates battery
insertion, connector engagement, board-fastener access, or a safe service sequence.

## Unresolved dimensions

1. Qualified finished 4S pouch-pack envelope, holder, connector and removal direction
2. Exact 2.8-inch display module, active area, FPC and stack
3. USB-C receptacle model, mounting height and overmold clearance
4. Antenna port parts, panel spacing and mechanical support
5. Switch, encoder, PTT and TX-lockout travel and mounting depths
6. PCB outline, component heights, courtyards and mounting holes
7. Speaker, grille and audio hardware envelope
8. Fastener, boss, hinge/latch/retention and gasket details
9. PA, charger and processor thermal interface geometry

## Remaining mechanical tasks

1. Obtain actual display, battery-pack, connector and control drawings.
2. Derive the PCB outline from internal cavity, mounting, connector and component envelopes.
3. Replace all estimated apertures and boss geometry with selected-component geometry.
4. Define a battery removal direction and mechanical retention that do not load the connector.
5. Add PCB boss and keep-out modules only after Edge.Cuts and component placement exist.
6. Export and fit-check revised parts with the actual routed PCB and vendor mechanical models.
7. Print a fit-check prototype and verify clearances, controls, connector access and assembly order.
8. Reassess the external envelope after selected components and assembly method are known.
