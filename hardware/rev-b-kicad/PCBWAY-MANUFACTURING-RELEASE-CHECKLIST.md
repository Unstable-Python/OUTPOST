# PCBWay manufacturing package — release checklist
Updated: 2026-11-27
Status: NOT READY FOR PCBWay PRODUCTION QUOTE

## Current CAD audit
- KiCad 10.0.8 project exists at OUTPOST-RevB-KiCad.
- Native schematic is an architecture-only drawing; it contains no electrical symbols, pin-level circuits or nets.
- Native PCB is a 2,107-byte scaffold with zero footprints, tracks, vias or copper zones.
- Board outline is absent. Existing DRC reports malformed outline on Edge.Cuts.
- OpenSCAD is not installed/detected on the connected workstation; no STL or STEP export has been generated.
- Consequently, exporting Gerbers/drills now would produce empty/non-manufacturable data and must not be represented as a quote-ready design.

## Required files and release gates
| PCBWay deliverable | Required source | Current state | Gate |
|---|---|---|---|
| Gerber X2 / RS-274X | Routed KiCad PCB | BLOCKED | Complete electrical design, board outline, routing, copper zones, silkscreen, solder mask and fabrication notes |
| NC drill files | Routed KiCad PCB | BLOCKED | Complete plated/non-plated hole definitions and drill audit |
| Stack-up / impedance notes | RF layout + fabricator stack-up | BLOCKED | RF impedance targets, material, layer stack and PCBWay approval |
| BOM | Approved schematic + placed PCB | BLOCKED | Every fitted part has verified MPN, package, quantity, sourcing and alternates policy |
| CPL / centroid | Placed PCB | BLOCKED | All assembly footprints, rotations, side and origin verified |
| Assembly drawings | Final PCB + BOM/CPL | BLOCKED | Reference/value, polarity, connector, special assembly and hand-solder notes |
| Electrical test data | Validated design/test plan | BLOCKED | ERC/DRC, netlist, power/short checks and prototype validation |
| Enclosure STL/STEP | Final mechanical CAD | BLOCKED | Component-level packaging, fit, fasteners, battery retention and thermal/RF clearances validated |
| Box-build instructions | Final mechanical/electrical assembly | BLOCKED | Harness, seals, controls, antenna and battery assembly defined |

## Engineering work still required
1. Complete BQ76942 primary battery protection and BQ771817 secondary OVP circuit, including fuse, FETs, shunt, cell tap RC network, thermistors and verified thresholds.
2. Complete BQ25756 charger and USB-C PD input protection/power stage.
3. Complete independent hardware TX lockout and fault shutdown.
4. Complete LM5176 PA supply and verify thermal/current margins.
5. Complete RF driver, PA switching/bias sequencing, filtering, matching, shielding and thermal interfaces.
6. Freeze exact display, connector, control, battery-pack and component mechanical drawings.
7. Capture one integrated schematic, assign audited symbols/footprints, and route the single PCB.
8. Run electrical ERC and PCB DRC; resolve all errors and review critical warnings.
9. Generate Gerbers, drill, BOM, CPL and assembly drawings from the same released revision.
10. Validate prototypes before any production release.

## PCBWay compliance gate
The PCBWay quote form shown by the user requires a certification concerning ITAR, EAR and weapon-related items. The radio includes VHF/UHF transmitting circuitry. Obtain PCBWay's written eligibility guidance before checking that certification, uploading detailed technical data, or paying. Do not make an unsupported export-control classification or certify on assumption.

## Preliminary quote targets only
- Prototype quantity: 5 and 10 boards.
- Single integrated rigid PCB.
- Six layers, FR-4 TG170–180, 1.6 mm, 2 oz copper, black solder mask, white silkscreen, ENIG are initial discussion targets only. Final stack-up, thickness, copper weight, impedance and layer count must follow actual routed design and PCBWay's review.
- Request turnkey PCBA and no component substitutions without written approval.
- Ask PCBWay to quote PCB, stencil, assembly, component sourcing, inspection/test, packaging and shipping as separate line items.

## Release rule
Do not submit this project for production or claim that a Gerber/BOM/CPL package is complete until all gates above are closed. The current KiCad scaffold is retained intentionally rather than filled with guessed footprints, nets or fake routing.

## Automated fail-closed preflight

Run `python3 tools/check_pcbway_release.py` before any PCBWay upload. The checker
currently fails intentionally on the architecture-only schematic and empty PCB. It also
requires:

- KiCad ERC and DRC reports with no unresolved violations;
- exact BOM and CPL files;
- fabrication and stack-up documents;
- a real Edge.Cuts outline, placed footprints and routed copper;
- Gerber and drill files.
- no entries in ERC `ignored_checks`;
- no entries in DRC `ignored_checks`;

A passing result creates `hardware/rev-b-kicad/OUTPOST_RevB-SHA256.json`. Passing the
checker does not replace independent electrical/RF/battery/mechanical review or bench
validation. A GitHub Actions workflow runs the checker on pushes and pull requests.
