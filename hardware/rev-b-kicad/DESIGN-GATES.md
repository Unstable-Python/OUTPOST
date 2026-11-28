# OUTPOST Rev B — Native KiCad build status

Date: 2026-11-27  
Revision: B0 capture scaffold  
Status: **engineering hold; not for fabrication**

## What exists in this folder
- Native KiCad project container (.kicad_pro).
- Native schematic document (.kicad_sch), intentionally empty until verified electrical symbols and pin-level circuits are ready.
- Native PCB document (.kicad_pcb), intentionally has no Edge.Cuts outline, components, copper or routing.
- The KiCad 10.0 installation was located at C:\Program Files\KiCad\10.0.

## Design baseline retained
- One integrated main PCB; no plug-in compute/radio modules.
- 100 kHz–below 70 MHz HF receive path and 70 MHz–6 GHz AD9361 receive path, sequential tuning.
- Separate VHF/UHF analog FM transmitter, 144–148 MHz and 420–450 MHz US baseline; 15 W maximum target.
- SX1262 LoRa, US 902–928 MHz; GNSS; audio; 2.8-inch touchscreen and physical controls.
- 4S2P Molicel P45B battery is an evaluation topology only; 72-hour normal field use is a measured target, not a guarantee.
- USB-C PD input up to 20 V / 3 A (60 W source contract); charger current is separately limited.
- Hardware TX inhibit must be independent of software and fail disabled.

## Critical conflict resolved for the capture plan
The early Qorvo QPD1000A / 28 V PA proposal is superseded by the later Rev B circuit decision: separate Mitsubishi RA30H1317M1-501 (2 m) and RA30H3847M1-501 (70 cm) PA modules with a regulated 12.5 V rail. This selection still needs exact 15 W operating-point characterization, vendor sourcing and thermal validation. The two 67 mm modules are a major mechanical/thermal constraint.

## Blockers before electrical schematic lock
1. Obtain Beken's controlled BK4819 datasheet, package drawing, reference schematic and written performance confirmation.
2. Confirm Mitsubishi module suffixes, current sourcing, VGG behavior and exact 15 W curves.
3. Confirm driver PHA-13HLN+ performance at 146 and 435 MHz and its recommended layout.
4. Complete 12.5 V LM5176 converter component calculations and thermal/current limits.
5. Complete BQ76952 protection FETs, sense network, connector pinout, fuse and secondary protection.
6. Verify BQ25756/TPS26750 application circuits and all component ratings/tolerances.
7. Confirm XC7Z020 package/pinout, power sequencing, DDR interface and complete boot/storage design.
8. Verify AD9361 and AD9230 reference clocks, interfaces, front ends and pin-compatible land patterns.
9. Select exact GNSS, audio, display/touch and RF switch/filter parts.
10. Prove the 180 x 100 x 65 mm provisional enclosure can fit cells, two PA modules, display stack, PCB, thermal spreader and connectors.

## Routing and manufacturing release gates
- Manufacturer-derived symbols, footprints and pin maps for every placed part.
- Completed electrical nets and ERC with all errors resolved.
- Board outline derived from measured internal enclosure geometry, not external case dimensions.
- RF partition, impedance stack-up, controlled return paths, power density and thermal review.
- Routed PCB and DRC with all violations resolved or formally waived.
- Footprint courtyard/pad/3D-model checks and enclosure fit.
- Bench validation of charger, BMS, TX lockout, RF output, harmonics, desense and thermal behavior.
- Gerbers, drill, BOM, CPL, assembly drawings and fab notes only after these gates pass.

**Do not send this scaffold to PCBWay.** No fabrication outputs are intentionally included.


## Superseding correction — 2026-11-27
The earlier 4S2P Molicel P45B evaluation topology and 180 x 100 x 65 mm provisional enclosure text are stale and are not current selections. User-selected direction is flat pouch cells, 4S nominal 14.8 V, 8 Ah target, with 55/60 mm studies superseded by a 75 mm clearance study. No battery is approved. See BATTERY-GEOMETRY-AND-DOWNSELECT.md. The EEMENTOR LP8159156 4S1P pack listing is 37 x 59 x 172 mm and is rejected for the 65 x 140 x 75 mm enclosure envelope. Balder C1143125HP-8000 is a geometry lead only, pending original manufacturer datasheet/drawing and full pack quote. The BQ76952 4S cell-input topology remains a hard blocker; see BQ76952-4S-DESIGN-REVIEW.md. The current schematic remains architecture-only and PCB remains empty; do not fabricate.


## BMS candidate update — 2026-11-27
BQ7694202PFBR is now the preferred 4S monitor candidate, replacing BQ76952PFBR. The 4S cell-input topology concept is documented in BATTERY-BMS-DOWNSELECT-2026-11-27.md. The native schematic's BMS architecture block has been updated. No electrical circuit or PCB has been captured; all component values and protection circuits remain on hold.

[executed on device: Brendan (9bb7004c-aaa4-4c75-9b77-66a9e5f30e5b)]