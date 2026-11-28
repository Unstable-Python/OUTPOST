# OUTPOST Rev B — Deliverable tracker
Updated: 2026-11-27

| Deliverable | State | Notes |
|---|---|---|
| Native KiCad project | Created | KiCad 10.0.8 project container exists |
| Native KiCad schematic | Architecture page added | Native file parses and exports SVG; architecture-only, no electrical symbols or nets |
| Native KiCad PCB | Planning scaffold only | No outline, components, copper or routes |
| Safety gate / fail-safe plan | Written | Battery, RF, power, thermal, mechanical and release gates |
| Ordered implementation record | Written | Captures verified architecture, current datasheet revisions, and explicit blockers |
| BQ76942 4S protection | Preferred candidate; circuit blocked | 4S cells 1/2/3/10 concept identified; RC, secondary protector, FET/shunt/fuse and pack limits unresolved |
| BQ25756 + USB-C PD | Controller pairing confirmed; circuit blocked | 20 V / 3 A target; latest BQ25756 Rev A reviewed; PD config and power stage not captured |
| Independent TX lockout | Safety behavior specified; implementation blocked | Logical permit, fail-safe outputs, sequencing and bench test matrix documented in `../REV-B-HARDWARE-TX-INHIBIT-IMPLEMENTATION.md`; no supervisor MPN, threshold, gate circuit or PCB layout captured |
| LM5176 PA supply | Controller candidate only | 12.5 V / 6 A capacity envelope; external power stage not calculated |
| Mitsubishi PA interfaces | Candidate devices documented | 15 W is unverified; no approved drive/bias sequencing or thermal design |
| Custom symbols | Not started | Requires approved pin mapping / package checks |
| Custom footprints | Not started | Requires manufacturer land patterns and package verification |
| Electrical schematic capture | Not complete | Architecture page is not a connected electrical schematic |
| PCB placement and routing | Blocked | Board outline and RF/thermal/mechanical fit unresolved |
| ERC | Architecture-only baseline: 0 violations | 2026-11-28 KiCad 10.0.8 result: no violations because no electrical symbols or nets exist; not an electrical ERC result |
| DRC | Baseline: 1 malformed-outline violation | 2026-11-28 KiCad 10.0.8 result: board has no Edge.Cuts outline; not a routed PCB DRC result |
| Gerber / drill | Not generated | No real board geometry or routed copper |
| BOM / value validation | Not run | No approved placed-component BOM |
| CPL / assembly drawings | Not generated | No placed assembly |
| Manufacturing release | HOLD — NOT SAFE TO ORDER | Do not energize or submit for PCBWay production |

## Safe execution order
1. BQ76942 4S protection: close cell-tap mapping, FET/shunt/fuse/secondary-protector choices and pack fault-current limits.
2. BQ25756 + USB-C PD: freeze PD profile/configuration, protection and buck-boost power stage.
3. Independent hardware TX lockout: implement normally-off hardware permit and fault shutdown.
4. LM5176 PA supply: calculate and review the complete four-switch power stage.
5. Mitsubishi PA interfaces/thermal: verify manufacturer sequence, 15 W bench point, thermal interface and trips.
6. Integrate all verified circuits into the native KiCad schematic, then symbol/footprint audit, PCB layout, ERC/DRC and prototype tests.

The native schematic currently contains only a clearly labeled architecture page. No circuit is represented as complete. The empty-scaffold ERC/DRC baseline is not electrical or manufacturing validation.


ERC update: KiCad 10.0.8 CLI reports 0 violations on the architecture-only schematic page. This confirms only that the graphical schematic file parses; it is not a circuit ERC result because no electrical symbols or nets are present.

The controlled release gate matrix is `../REV-B-RELEASE-GATE-MATRIX.md`. It separates frozen requirements, candidates, evidence-required items and independently validated gates. A candidate or passing empty parser check does not reduce the manufacturing HOLD.

The controlled source-gap register is `../REV-B-CONTROLLED-COMPONENT-SOURCE-GAPS.md`. It identifies the vendor/document evidence still required for every major component family.

The future native ECAD workflow is LibrePCB 2.1.1; see
`../REV-B-LIBREPCB-CAD-SWITCH.md`. Existing KiCad files remain historical architecture
only and are not a completed electrical or manufacturing package.

## 2026-11-28 review corrections

The superseding review disposition is `../REV-B-2026-11-28-REVIEW-CORRECTIONS.md`.
It records that ERC/DRC ignore lists and the missing PCB outline invalidate any claim of
electrical or manufacturing readiness. It also separates the historical P45B/P50B/BMS
notes from the current pouch-cell and BQ76942 candidate record. No append-only historical
entry supersedes the current tracker table or the review-correction hold.


Battery cell down-select: Molicel INR-21700-P50B, 8 cells in 4S2P, is the preferred electrical candidate (5.0 Ah typical, 4.85 Ah minimum per cell; 14.4 V nominal / 16.8 V max; 10.0 Ah typical / 9.7 Ah minimum pack). **Mechanical fit is blocked:** eight P50B cells do not fit the current 140 × 65 × 35 mm enclosure envelope with safe insulation/pack construction. Do not freeze into CAD or purchase; revise battery bay or use a qualified custom pouch pack. Cell selection remains conditional on pack-builder review and traceable sourcing.


## Battery architecture decision — flat pouch cells (2026-11-27)

User decision: use flat lithium-polymer pouch cells instead of the previously shortlisted Molicel INR-21700-P50B cylindrical cells. The P50B selection is superseded as the pack architecture choice; retain it only as a historical electrical benchmark, not the current mechanical direction.

Current architecture target: custom 4S pouch-cell pack, nominal 14.8 V (assuming conventional 3.7 V nominal cells), 16.8 V full charge (4.2 V/cell), target capacity 8–10 Ah, approximately 118–148 Wh. These are system targets, not a frozen cell or pack specification.

Do not select a generic retail pouch battery or freeze a cell MPN based only on advertised capacity/C-rate. Before cell down-select, obtain a manufacturer datasheet and mechanical drawing confirming chemistry, rated/minimum capacity, continuous and pulse discharge at specified temperatures, charge limits, impedance, dimensions including seal/tab clearances, cycle life, swelling allowance, safety certifications and UN38.3 documentation. Verify that the chosen cell can supply the radio's measured peak and average loads with margin. The 15 W RF PA load and converter losses require a measured system power budget before final current limits.

Mechanical action: redesign the battery bay around a qualified pouch-cell arrangement with rigid support, puncture/abrasion protection, controlled expansion clearance, insulated tabs/busbars, temperature sensing, and physical separation from the PA/heatsink. Re-evaluate the 140 x 65 x 35 mm enclosure envelope; do not claim fit until a dimensioned pack drawing and internal stack-up are checked.

Protection: retain BQ76952 4S protection concept plus independent secondary protection, cell-level monitoring/balancing, pack fuse, thermistors and hardware TX inhibit. Recalculate thresholds, sense components, fuse and interconnect ratings from the selected cell manufacturer's limits and measured system load. Pack to be designed/assembled by a qualified battery-pack manufacturer; no direct soldering to pouch-cell tabs unless the cell maker explicitly specifies an approved process.

Status: ARCHITECTURE SELECTED — CELL MPN / PACK GEOMETRY / CURRENT LIMITS / ENCLOSURE FIT NOT YET VERIFIED. No battery order or manufacturing release authorized.


## BQ76952 4S pouch-pack protection — verified architecture note (2026-11-27)

The selected battery architecture is now a 4-series Li-ion polymer pouch pack (likely 2P after cell selection). BQ76952 remains a candidate monitor/protector; TI specifies the device for 3S–16S Li-ion, Li-polymer and LiFePO4 packs.

Important 4S cell-input topology finding from TI BQ76952 datasheet Rev. B and BQ76952EVM User's Guide Rev. A:
- TI says the bottom cell (cell 1), cell 2, and top cell (cell 16) must always be connected to the BQ76952.
- TI's reduced-cell guidance says to retain top and bottom cells and reduce cell count by shorting unused cell inputs from the next-to-top down.
- Therefore, for a 4S implementation, the intended reduced-cell topology is not simply VC1–VC4 with all upper inputs left floating. Use cells 1–3 on VC1–VC0, VC2–VC1, VC3–VC2, and the fourth/top cell on VC16–VC15; unused intermediate cell input positions are terminated by adjacent-input shorts following TI's prescribed reduced-cell method. The exact terminal-side, series-resistor, capacitor, and IC-side short details must be copied from the applicable TI reduced-cell table/figure and verified against the selected layout before schematic capture.
- Configure Settings:Configuration:Vcell Mode so only the four actual cell positions are enabled (cell 1, cell 2, cell 3 and cell 16); unused cell positions must have their cell protection mode disabled. The final configuration word must be checked against the TRM bit definitions and tested with a cell simulator before connecting a real pack.
- All VC pins must be connected to an actual cell through the specified RC network, to an interconnect measurement through the specified RC network, or shorted to an adjacent VC pin; do not leave unused VC pins floating.
- VC0 must be connected through its series resistor and capacitor arrangement to VSS as shown by TI. Respect TI's cell-attach sequencing and absolute maximum constraints.

Primary source documents:
- TI BQ76952 datasheet Rev. B: https://www.ti.com/lit/ds/symlink/bq76952.pdf
- TI BQ76952 Technical Reference Manual Rev. B: https://www.ti.com/lit/ug/sluuby2b/sluuby2b.pdf
- TI BQ76952EVM User's Guide Rev. A, section 4.5 / Table 4-1: https://www.ti.com/lit/ug/sluuc33a/sluuc33a.pdf
- TI product page states 3S–16S support and integrated high-side NFET drivers, protection suite and up to nine external thermistors: https://www.ti.com/product/BQ76952

Design status: architecture-level verification only. Do not assign component values, capture the production schematic, or claim a validated 4S implementation until the full reduced-cell schematic topology, FET/charge-pump arrangement, fuse/secondary protection, shunt, RC filters, thermistors, cell balancing, and firmware configuration are reviewed against TI source documents and validated on a current-limited cell simulator. Final trip thresholds and current-sense resistor depend on selected pouch-cell datasheet and measured system current profile.


## Pouch-cell research and RFQ disposition (2026-11-27)

Preliminary supplier-catalogue candidate for inquiry: Balder C1143125HP-8000, listed 3.7 V, 8 Ah, 11.1 × 43 × 126 mm, 8C continuous / 15C pulse, 2.75 V cutoff. Four cells in a simple 4S1P stack imply 44.4 mm nominal cell thickness before insulation, interconnects, restraint, BMS and housing. This cannot fit the 35 mm external enclosure thickness as a simple stack. These are supplier catalogue figures, not an approved manufacturer datasheet; request original cell maker identity, controlled datasheet, drawings, impedance, charge/thermal limits, cycle-life and safety evidence before consideration.

Secondary catalogue candidate: Balder C1043125HP-7000, listed 7 Ah, 11 × 43 × 127 mm, 8C continuous / 15C pulse. Four-cell stack is about 44 mm before pack construction and misses the 8 Ah target.

Manufacturer-documented low-rate comparison: Honcell HCP-606090 is 3.7 V, 4 Ah minimum, max 6.0 mm new / 6.48 mm after cycling, 60 × 90 mm, 1C max continuous (4 A) and 1.5C pulse for 3–4 ms. Two parallel cells per series group would nominally produce 8 Ah, but aggregate 8 A continuous is below the provisional 12 A pack-level supplier inquiry requirement and eight stacked cells would be about 48 mm at delivery before construction. Not selected for OUTPOST under current power targets.

Engineering conclusion: investigate a custom 4S1P high-rate pouch pack first, 8 Ah minimum, with a requested supplier capability of at least 12 A continuous and 20 A for 10 seconds at specified temperature conditions. This is an RFQ requirement, not a frozen radio current limit. A 4S2P pack remains an alternate only if the vendor's complete drawing proves fit and current sharing. The old 4S2P assumption is not mandatory.

A supplier RFQ was created at BATTERY-PACK-RFQ.md with voltage, capacity, current, thermal, safety, documentation and mechanical requirements. It asks for a current-envelope quote and a revised-envelope alternative. No vendor was contacted and no purchase was made.

Sources reviewed:
- Balder Power high-rate pouch catalogue: https://www.balderpower.com/custom-li-polymer-battery-packs-factory/ (models and catalogue claims; primary cell datasheets still required).
- Honcell HCP-606090 datasheet: https://www.honcell.com/Public/Uploads/uploadfile/files/20240628/DATASHEETHCP6060903.7V4000mAhCELL2024.pdf

Status: SHORTLIST / SUPPLIER RFQ PREPARED — NO CELL MPN APPROVED. Enclosure fit remains open; do not freeze the 140 × 65 × 35 mm envelope or release a battery design.

## BQ76952 reduced-cell note correction / schematic hold
The earlier ordered-record line suggesting a simple VC0–VC4 sequential 4-cell hookup is not approved for schematic capture. TI's BQ76952EVM guide says the top and bottom cells must be used and unused cell inputs are shorted from next-to-top downward; it also distinguishes terminal-side shorts from IC-side capacitor/zero-ohm changes and warns the secondary BQ7718 configuration may not match its datasheet in the reduced-cell EVM example. The exact 4S mapping and secondary-protector architecture must be derived from the BQ76952 datasheet/TRM plus the chosen secondary protector's datasheet and reviewed as a complete circuit. No VC pin mapping or resistor/capacitor values are frozen by this note.


## Procurement and cost-control baseline (2026-11-27)
- Created PROCURE​MENT-COST-MASTER.md (filename: PROCUREMENT-COST-MASTER.md) with sourcing rules, known price observations, quote-only items, PCBWay quote requirements, and release gates.
- Initial verified price observations: Mini-Circuits PHA-13HLN+ at DigiKey $16.35 qty 1 / $15.21 qty 50; direct Mini-Circuits price $13.08 qty 20; Mitsubishi RA30H3847M1-501 at RF Parts $48.91 each (special order, listed 14-week delivery).
- PCBWay advertises bare PCB prototypes from $5/10 pcs and PCBA promotion from $29 for 1–20 pcs; these are promotional starting prices, not a quote for this design. PCBWay requires Gerbers, BOM and CPL for a real quote; assembly quote does not include PCB fabrication or parts until review.
- PCBWay supports turnkey, consigned and combo sourcing and says substitutions require customer approval. PCBWay online order terms include an export-control and weapon-related certification. Obtain written eligibility confirmation for this civilian communications radio before upload/payment; do not falsely certify.
- No complete production BOM or Gerbers/CPL exist; no purchase is authorized. Price all remaining components only after MPN selection and engineering verification. No vendor has yet been contacted for project-specific quotations.


## Procurement refresh and PCBWay pre-qualification (2026-11-27)
- Refreshed distributor pricing for candidate controllers and RF modules; detailed prices, quantities, stock snapshots, source URLs and caveats are in PROCUREMENT-COST-MASTER.md.
- Candidate-only priced subtotal for seven line assumptions (BQ76952, BQ25756, TPS26750, LM5176, two PHA-13HLN+ drivers, one VHF and one UHF Mitsubishi PA module) is $163.56 per radio. This excludes the great majority of the BOM, battery, PCB, assembly, enclosure, shipping, taxes and test; it is not a complete build cost.
- Battery pack sources found for quote inquiry only: EEMENTOR ENERGY 4S1P 14.8V 8Ah listing is price-on-request; MaxAmps 8Ah 4S listing provides dimensions but price was not exposed. Neither is approved or qualified.
- Created PCBWAY-PREQUALIFICATION-REQUEST.md as an unsent draft asking PCBWay to determine eligibility for a civilian handheld communications radio with VHF/UHF transmitter circuitry and to quote PCB fabrication, PCBA, testing and box build separately.
- PCBWay online order flow requires end-use/export-control certification; do not upload design files or certify eligibility until its compliance team provides written guidance. Its PCBA price does not include PCB fabrication or components; actual quote requires full files.
- No external supplier has been contacted and no email has been sent. No money spent, no purchase orders placed.
- Production remains HOLD: no electrical schematic, no placed/routed PCB, no BOM/CPL/Gerbers, no validated battery pack, and no completed safety verification.

## Step 4 — Mechanical and electrical integration (2026-11-27)
- Created STEP-4-MECHANICAL-ELECTRICAL-INTEGRATION.md covering all four substeps: clearances, RF/antenna isolation, thermal integration, and battery access/serviceability.
- Audited the current OpenSCAD concept and enclosure envelope. Approximate internal straight-wall envelope is only about 60.2 × 135 mm before bosses, display stack, connector bodies, wiring and tolerance allowances; no PCB mounting pattern or component envelopes are integrated.
- Confirmed the inquiry-only 4S pouch candidate's nominal 44.4 mm four-cell stack cannot fit the current 35 mm external depth. No cell or pack approved.
- Recorded two PA module envelopes and required heatsink/spreader attachment; 15 W thermal values remain typical-curve estimates, not validated.
- Top antenna apertures remain placeholders; spacing/tool clearance and RF isolation are not approved.
- Step 4 concept analysis complete; physical/dimensioned integration remains blocked by exact battery/display/connector/PCB drawings and enclosure-depth decision. No print-ready CAD or safety/thermal/RF validation claimed.

## Enclosure depth study authorization (2026-11-27)
- User approved investigating greater depth than the former 35 mm external target.
- Primary envelope study: 65 × 140 × 60 mm assembled; comparison: 65 × 140 × 55 mm assembled.
- Created two separate OpenSCAD study files under OUTPOST-source/3d-print; original 35 mm visual concept preserved.
- Study files account for a provisional 2.4 mm rear-cover overlay (main shell depths 57.6 / 52.6 mm).
- CAD application/CLI availability was not confirmed in the remote workstation check, so no STL render or geometry validation is claimed.
- Dimensions remain provisional pending dimensioned battery pack, PCB, display, PA thermal spine, antenna connector and enclosure interface.


## Step 4 superseding dimensional closeout — 2026-11-27
- Four Step 4 substeps (clearance, RF isolation, thermal integration, battery serviceability) have been analyzed in STEP-4-DIMENSIONED-INTEGRATION-CLOSEOUT.md.
- First-pass arithmetic shows the 55 mm shell offers about 50 mm gross cavity depth and 60 mm about 55 mm, before bosses/local details. A 44.4 mm nominal 4S pouch stack leaves only about 5.6 / 10.6 mm respectively for all other depth-direction needs. The battery candidate is catalogue-only and not approved.
- The 60 mm concept is not a fit pass. A 75 mm assembled-depth clearance study was added; it is still not a fit pass and must be checked against an approved pack drawing, display stack, PCB component heights and PA heat spreader.
- Created ORDER-LAUNCH-INDEX.md consolidating purchase paths and current partial prices. It is explicitly not a released BOM or authorization to buy.
- The user's approval to investigate >35 mm and compare 55/60 mm is active; the earlier note that approval for deeper-than-35-mm work was still outstanding is superseded. Final enclosure depth remains unapproved/unfrozen.
- OpenSCAD rendering and geometry validation remain unperformed because OpenSCAD was not detected on the workstation. No STL, print-ready file, physical fit or safety validation is claimed.
- Overall Step 4 status: substep analysis/documentation complete; dimensioned component fit and verification remain open.


## 2026-11-27 battery and electrical review update
- EEMENTOR's published LP8159156 4S1P pack is listed as 37 x 59 x 172 mm before enclosure; 172 mm length and near-full 59 mm width make it incompatible with the current 65 x 140 x 75 mm external case. Rejected for this envelope pending a materially different custom arrangement.
- Balder C1143125HP-8000 remains the geometric lead only: catalogue 11.1 x 43 x 126 mm per cell; four stacked cells nominally 44.4 x 43 x 126 mm before pack construction. It lacks primary controlled cell documentation and cannot be called approved or physically fit.
- Added BATTERY-GEOMETRY-AND-DOWNSELECT.md with source comparisons and supplier qualification requirements.
- Added BQ76952-4S-DESIGN-REVIEW.md. TI explicitly requires actual cell connections for cells 1, 2 and 16 and termination of all unused VC pins. Do not wire VC0–VC4 and leave VC5–VC16 open; exact TI 4S reduced-cell map still needs authoritative confirmation before schematic capture.
- Added ELECTRICAL-DESIGN-EXECUTION-PLAN.md to sequence BMS, PD/charger, independent TX safety, PA supply, RF chain and one-board integration.
- No vendor contacted, no order placed, no pin-level circuits or manufacturing outputs released.

- BQ25756 current Rev A equation audit completed: corrected 26.1kΩ ICHG estimate to 1.916A and 21kΩ ILIM_HIZ estimate to 2.381A at 5mΩ battery / 2mΩ input shunts. See BQ25756-4S-60W-DESIGN-CALCULATIONS.md. Charger remains a calculation-only work package.

- Live KiCad CLI audit 20:36: ERC 0 on architecture-only page (not an electrical circuit); PCB DRC 1 invalid-outline violation because Edge.Cuts has no edges; 0 unconnected pads/footprint errors because board has no footprints. Full report: drc-nextstep-audit.txt. OpenSCAD unavailable; no render/STL validation.


## Final consistency pass — 2026-11-27
- Created PROJECT-CLOSEOUT-2026-11-27.md as the single handoff/status page. It supersedes older summary statements where they conflict with later decisions or audits.
- BQ76952 4S clarification: TI's EVM guide says top and bottom cells must be used, unused cell inputs are shorted from next-to-top downward, and for best reduced-cell transient behavior the unused VCx inputs are shorted at the capacitor/IC side with unused input resistors removed; terminal-side shorts are also shown for the evaluation setup. TI explicitly warns the reduced-cell EVM arrangement changes the secondary BQ7718 protector configuration relative to its datasheet. Thus this does NOT approve a production 4S schematic: the secondary protector must be redesigned/verified for the chosen 4S topology, and the full network/configuration still requires schematic review and cell-simulator validation. Source: TI BQ76952EVM User's Guide Rev. A, §4.5, Table 4-1 and following note: https://www.ti.com/lit/ug/sluuc33a/sluuc33a.pdf
- Earlier tracker prose that sounded like a frozen 4S VC pin map is superseded. No BQ76952 pin-level topology, component values, secondary protector, or firmware configuration is approved for production capture.
- Current CAD status remains: architecture-only schematic; empty PCB; architecture-page CLI ERC is not electrical validation; PCB DRC has malformed-outline violation; no Gerbers/BOM/CPL/STL or fit validation.
- Overall project status remains ENGINEERING HOLD — NOT COMPLETE / NOT FOR FABRICATION / DO NOT ENERGIZE.


## Battery/BMS down-select update — 2026-11-27
- New technical down-select record: BATTERY-BMS-DOWNSELECT-2026-11-27.md.
- BMS preference changes from BQ76952 to TI BQ7694202PFBR: 3S–10S, I2C with CRC enabled and REG1 default 3.3V. BQ76942 is better matched to the 4S-only pack than the 16S-capable BQ76952; this is a preferred candidate, not a released part.
- BQ76942 datasheet §16.6 requires actual cells 1, 2 and 10; the intended 4S topology concept uses physical cells 1/2/3/10 (VC1-VC0, VC2-VC1, VC3-VC2, VC10-VC9) and terminates unused inputs 4–9 by adjacent VC shorts. VC0 R/C to VSS remains required. Verify the complete RC/short layout and Vcell Mode config from TI TRM before capture.
- Secondary overvoltage protection, fuse coordination, CHG/DSG FETs, shunt, balance resistors, thermistors and trip thresholds remain unresolved; no production schematic approved.
- Battery candidates expanded: Balder C1143125HP-8000 remains 8Ah geometry lead; EVANTEON LP-CELL115 is 11.5Ah but charge/cutoff limits need confirmation; Sopowers SPC1143125HP-8000 is an additional catalogue cross-check. None has been qualified or purchased.
- No supplier contacted, no email sent, no purchase made. Engineering hold remains.


- BQ76942 TRM configuration review added: for actual cells 1/2/3/10, derived Vcell Mode candidate mask is 0x0207 (bits 9, 2, 1, 0). Must verify in BQStudio/cell simulator; not an OTP or production setting. See BATTERY-BMS-DOWNSELECT-2026-11-27.md.
- Created BATTERY-SUPPLIER-EMAIL-DRAFT.md for an unsent technical RFQ; no vendor contact or email has been made.


- Secondary OVP down-select: TI BQ771817DPJT is the preferred 4S backup protector candidate (4.275V nominal, 50mV hysteresis, 1s delay, CMOS active-high). BQ76942 TRM §6.8/Fig 6-1 shows external secondary-protector integration to FUSE/chemical fuse. Temperature drift and cell maximum voltage must be coordinated; not approved for capture/order. See BATTERY-BMS-DOWNSELECT-2026-11-27.md.


## BQ76942 implementation progress — 2026-11-27
- Reviewed official TI BQ76942EVM User's Guide Rev A, including reduced-cell configuration Table 4-1, cell-connection sequencing, schematic and BOM.
- Created BQ76942-4S-IMPLEMENTATION-WORKSHEET.md with explicit 4S node mapping (physical cells 1/2/3/10), unused input reduction plan, configuration candidate, reference BOM notes and open design gates.
- Important: TI explicitly warns that the EVM's BQ7718 secondary-protector configuration does not match its datasheet when reducing cell count with the top cell retained. BQ771817DPJT cannot be copied from the EVM; derive its 4S wiring independently from its own datasheet. Candidate remains on hold.
- No KiCad electrical symbols/nets have yet been captured. No pack thresholds, shunt, FET, fuse or protection circuit values are approved. Do not connect a live pack or submit manufacturing files.


- Secondary OVP research correction: TI BQ7718 datasheet Rev L §9.2 Figure 9-9 explicitly gives a direct 4S application. BQ771817DPJT variant is 4.275 V nominal, 50 mV hysteresis, 1 s delay, CMOS active-high. Use this 4S topology, not the EVM's 10S dual-protector wiring. Output-to-fuse circuit and threshold coordination remain unresolved. See BQ76942-4S-IMPLEMENTATION-WORKSHEET.md.
