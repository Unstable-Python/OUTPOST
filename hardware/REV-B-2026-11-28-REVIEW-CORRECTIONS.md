# OUTPOST Rev B — 2026-11-28 Review Corrections

**Status:** dated technical disposition based on repository review.
**Safety rule:** no production threshold, fuse, BMS, charger, lockout or RF limit is changed
without controlled manufacturer evidence and bench validation.

## 1. KiCad baseline

The native `.kicad_sch` and `.kicad_pcb` files remain architecture-only planning artifacts.
They contain no electrical symbols/nets, placed footprints, copper, or Edge.Cuts outline.

KiCad 10.0.8 results are:

- ERC: 0 violations in the architecture-only schematic
- DRC: 1 `invalid_outline` violation
- ERC has 4 ignored check types
- DRC has 5 ignored check types

The ERC/DRC results are not electrical validation or manufacturing evidence.

The PCBWay release checker now fails if ERC or DRC report ignored checks, unresolved
violations, no Edge.Cuts outline, no footprints, no routed copper, or missing BOM/CPL,
fabrication, stack-up, Gerber, or drill data.

## 2. Runtime and power

The 118–148 Wh 4S target is about 1.64–2.06 W average over 72 hours. This is not a
runtime claim. A real state-by-state power table and measured representative field-use
duty cycle are required before pack capacity, enclosure depth or PCB architecture can
be frozen.

The Zynq-7020, AD9361, AD9230, RF receive and normal UI loads require measured state
currents. They cannot be assumed compatible with 72 hours from arithmetic alone.

## 3. Mechanical fit

The 130 × 47 × 50 mm pouch-pack zoning value is not an approved pack drawing. The
earlier P45B cylinder assumptions are historical only.

The final pouch pack, display/FPC, PCB stack, connector shells, PA modules, heat spreader
and service clearance require manufacturer drawings and a measured assembly stack.
No current 180 × 100 × 65 mm planning profile or the 140 × 65 × 35 mm comparison profile
is a validated enclosure or PCB outline.

## 4. Stack-up and layout

The PCB currently declares only F.Cu and B.Cu. It is not a six-layer Zynq/DDR/RF board.

The preliminary six-layer, 2 oz/outer-copper discussion must not be frozen until:

- the exact Zynq package/pinout and DDR interface are known;
- high-speed stack-up and trace/return paths are defined;
- RF and power densities are allocated;
- impedance targets and PCBWay stack-up capability are confirmed.

A 2 oz outer-copper requirement must be reconciled with BGA pad, solder-mask and
manufacturing capability. It is not an approved stack-up.

## 5. Battery and charger review gates

The BQ76942/BQ76952 and BQ771817 entries in historical logs are candidate evidence,
not a frozen production circuit. The exact cell maximum voltage, primary/secondary
protection coordination, fuse architecture, FET SOA, pack fault current and operating
temperature remain unresolved.

The BQ25756 values remain first-pass calculations only. Before capture or procurement:

- verify TI constants against the exact revision;
- coordinate ACOV, ACUV and hot-plug transient margins;
- validate the FB and charge-current targets on a controlled 4S simulation;
- define charger behavior when BMS CHG/DSG protection opens;
- verify the complete power path under concurrent radio load.

No OVP threshold, FB divider, charger limit or BMS trip is changed by this document.

## 6. TX inhibit

The TX-inhibit implementation remains a requirement and test plan, not a native
hardwired circuit or measured bench result. It must remain normally-off and independent
of firmware. No lockout threshold or gate behavior is changed until the native
schematic and fault-injection evidence exist.

## 7. Revision and procurement consistency

Historical revisions and candidate-cost subtotals do not supersede the current deliverable
tracker. The current rules are:

- the native schematic is B1 architecture-only;
- the native PCB is B0 planning scaffold;
- the 4S candidate map is 1/2/3/10, pending exact schematic review;
- pouch-cell geometry supersedes P45B/P50B cylinder geometry;
- the 180 × 100 × 65 mm profile is a superseding CAD study;
- 140 × 65 × 35, 55, 60 and 75 mm values are historical or study-only dimensions;
- candidate part subtotals are not reconciled build costs.

New procurement or CAD work must cite the latest current section and not infer that an
append-only historical note is a current release decision.

## 8. Repository hygiene

The repository ignores KiCad per-user and transient files, including:

- `*.kicad_prl`
- `*.kicad_pro.lck`
- `*.lck`
- `*-backups/`

Lock, backup and per-user files must not be committed.
