# OUTPOST Rev B — Enclosure Envelope

**Status: preliminary mechanical baseline; not print-ready.**
**The 180 × 100 × 65 mm envelope supersedes the earlier 140 × 65 × 35 mm target for CAD zoning.**

## External envelope

- Planning height: **100 mm**
- Planning width: **180 mm**
- Maximum planning depth: **65 mm**
- The legacy 140 × 65 × 35 mm target is retained only as a selectable comparison profile.
- Form: vertical handheld radio, familiar standard-radio proportions, rugged/tactical exterior inspired by the Baofeng UV-5RX without copying its styling.
- Display target: 2.8-inch touchscreen, protected by a raised bezel.
- Controls: minimal front controls plus physical controls usable if the touchscreen fails; side PTT and independent transmit-lockout control.
- Construction: front shell, internal structural chassis, rear service cover, removable battery door, replaceable control caps/boots and display protector.
- Exterior: dark textured impact-resistant polymer as the initial material direction; final material/process and impact performance TBD.

## Internal zoning concept

1. Upper zone: antenna connector hardware and separated RF sections, with shielding/keep-outs between SDR receive, VHF/UHF transmit, and LoRa.
2. Middle zone: the single integrated main PCB, display FPC, controls and audio interfaces.
3. Lower/rear zone: removable battery pack, protection/monitoring and power path, subject to thermal and safe-cell-spacing analysis.
4. Side walls: mechanically supported PTT, TX lockout, volume/encoder controls and replaceable sealed boots.
5. Rear: service access for battery and board fasteners.

These are packaging zones, not frozen component locations. The actual stack must be proven with datasheet-level component envelopes and RF/thermal review.

## Mechanical design rules

- Do not assume the PCB is 65 × 140 mm. Measure wall thickness, corner radii, boss positions, internal clearances, display stack, battery volume, connector keep-outs and cable bend radii first.
- Design around **one integrated PCB**, consistent with the existing project requirement. Do not introduce daughterboards or radio modules without explicit approval.
- Board-mounted switches/encoders must align with replaceable external caps, knobs and boots. Routine replacement must not require desoldering.
- Provide mechanical support for USB-C and antenna connectors so insertion loads do not reach solder joints alone.
- Reserve RF isolation and PA/charger/processor thermal paths. Do not place battery cells against unreviewed hot components.
- A gasket or boot does not establish an IP rating. Dust/water resistance must be tested on a finished assembly.
- Keep the enclosure serviceable with repeatable fasteners and separately replaceable wear parts.

## CAD status

The existing OpenSCAD file is a visual/fit concept only. Its prior 70 × 145 × 34 mm geometry is not an electronics-ready housing. Rev B must be checked against selected components and the routed PCB before printing a fit prototype. No claim of waterproofing, drop rating, battery fit, antenna performance or PCB fit is made.

## Required next measurements

- Exact display module outline, active area, FPC exit and stack height.
- Battery pack chemistry, dimensions, protection and peak discharge current.
- Connector part numbers and mounting drawings.
- Control/encoder dimensions and mechanical actuation heights.
- Component heights and PCB mounting pattern.
- Internal thermal paths, RF keep-outs and antenna spacing.

## Acceptance checks

- Confirm or revise the 180 × 100 × 65 mm planning envelope against a qualified pack and assembled component stack.
- Check screen visibility, bezel protection and touch access.
- Operate essential controls with the display disabled.
- Verify battery removal, connector access, strain relief and service access.
- Verify PCB mounting and component clearance in CAD and a printed prototype.
- Test temperature, impact, and ingress resistance before making performance claims.
