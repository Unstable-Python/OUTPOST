# OUTPOST Rev B — battery and BMS engineering down-select
Date: 2026-11-27
Status: PRELIMINARY DOWN-SELECT — NO CELL/PACK OR BMS CIRCUIT APPROVED FOR BUILD

## 1. Recommended direction
- Retain 4S1P conventional Li-ion polymer pouch pack as the lead architecture.
- Pack system target: 14.8 V nominal, 16.8 V maximum only if the chosen cell maker confirms 4.20 V/cell, 8 Ah minimum; 8–10 Ah preferred.
- Supplier inquiry capability: at least 12 A continuous and 20 A for 10 seconds at stated temperature and voltage conditions. This is a qualification request, not a final radio current limit.
- Preferred BMS monitor candidate changes from BQ76952 to TI BQ7694202PFBR (I2C with CRC enabled; REG1 defaults enabled at 3.3 V). This is a design candidate, not a released MPN. Confirm firmware CRC support and REG1 use/disable configuration before freezing variant.

## 2. Why BQ76942 is preferred over BQ76952 for this 4S design
TI identifies BQ76942 as a 3S–10S Li-ion/Li-polymer/LiFePO4 monitor/protector with high-side NFET drivers, cell balancing, current/temperature/voltage protections, a chemical-fuse drive and 48-pin TQFP package. It is specifically optimized for packs up to 10S. The BQ76952 supports 3S–16S but is unnecessarily broad for this 4S product.
- BQ76942 datasheet Rev B: https://www.ti.com/lit/ds/symlink/bq76942.pdf
- TI BQ76942 product page: https://www.ti.com/product/BQ76942
- TI comparison table in datasheet §5: BQ76942 variants include base I2C, I2C with CRC (BQ7694202), and SPI variants. BQ7694202 has CRC enabled and REG1 default enabled at 3.3 V.
- DigiKey listing for BQ7694202PFBR showed $5.13 each at quantity 1 and stock on the retrieved listing; stock counts differ between distributor pages and must be rechecked at checkout. https://www.digikey.com/en/products/detail/texas-instruments/BQ7694202PFBR/14123981
- TI part details: https://www.ti.com/product/BQ76942/part-details/BQ7694202PFBR

Selection rationale: for a 4S-only pack, BQ76942's 10-cell input ladder reduces unused channels and still supplies the needed protection and balancing functions. The CRC-enabled I2C variant is preferred for communications integrity in a noisy radio product, provided firmware support is implemented and tested. Do not use REG1 as the main radio supply; its default state is a variant/configuration detail to resolve.

## 3. Preliminary 4S cell-input topology derived from TI BQ76942 datasheet
TI datasheet §16.6 states cell inputs 1, 2 and 10 must always connect to actual cells. It allows unused cell inputs 3–9 to be shorted to an adjacent VC input, or used for interconnect measurement with the recommended R/C network. For the intended four-cell stack, the resulting topology concept is:
- Physical cell 1: VC1 to VC0.
- Physical cell 2: VC2 to VC1.
- Physical cell 3: VC3 to VC2.
- Physical cell 4 (top cell): VC10 to VC9.
- Unused cell positions 4–9: terminate VC4 through VC9 to the common node between physical cells 3 and 4 by the datasheet-approved adjacent-input short arrangement. Do not leave any VC input floating.
- VC0 must use the specified resistor/capacitor connection to VSS.
- The input resistor/capacitor topology, IC-side versus terminal-side shorts, cell simulator wiring, input protection, layout and attach sequencing must follow the datasheet and TI guidance. This note describes the electrical node assignment, not a production schematic or a license to omit the recommended RC network.

Sources:
- BQ76942 datasheet Rev B §10.1.2 and §16.6: https://www.ti.com/lit/ds/symlink/bq76942.pdf
- TI article on BQ769x2 cell inputs/interconnect measurement: https://www.ti.com/document-viewer/lit/html/SSZT315

## 4. BMS work still required before schematic release
1. Verify the exact VC4–VC9 adjacent-short implementation and RC values against the TI layout recommendations; review the complete netlist independently.
2. Set Vcell Mode so only physical cells 1, 2, 3 and 10 are enabled for cell protections; verify exact configuration fields/bit assignments in the BQ76942 TRM and firmware tool. Do not infer bit values from this note.
3. Select independent secondary overvoltage protection appropriate to a 4S 4.20-V/cell pack. The monitor's integrated FUSE drive does not by itself establish a complete independent secondary-protection circuit. Do not copy the BQ76952EVM's 16S BQ7718 arrangement.
4. Select chemical fuse, pack fuse, high-side CHG/DSG FETs, gate resistors, charge-pump capacitor, shunt, Kelvin layout, balancing resistors, thermistors, connectors and cell-tap harness from actual cell/pack limits and fault-current analysis.
5. Define cell OV/UV, pack charge/discharge overcurrent, short-circuit, charge/discharge temperature, open-wire and sensor-fault thresholds from the cell maker's controlled datasheet and validate all trips.
6. Implement hardware TX inhibit independent of the MCU. BMS fault must remove TX enable/PA bias and suspend charging through separate hardware paths.
7. Validate startup, reset, broken sense wire, cell simulator, fault injection, charger interaction and back-to-back FET behavior before connecting a real pack.

## 5. Pouch-cell candidate comparison
### Lead inquiry — Balder C1143125HP-8000
Catalogue listing: 3.7 V nominal, 8 Ah, 11.1 × 43 × 126 mm, 8C continuous / 15C pulse, 2.75 V cutoff. Four cells stacked through thickness produce 44.4 × 43 × 126 mm bare-cell envelope. Catalogue C-rate is not accepted as a verified pack rating; controlled cell datasheet, original manufacturer identity, charge voltage, test conditions, DCIR, temperature, cycle life, swelling and safety documents are missing.
Source: https://www.balderpower.com/custom-li-polymer-battery-packs-factory/

### Secondary geometry/capacity inquiry — EVANTEON LP-CELL115
Current catalogue entry: 3.7 V, 11.5 Ah, 126 × 43 × 9.8 mm, 5C continuous / 7C pulse ≤3 s; catalogue page explicitly says charge and cutoff limits need confirmation. Four-cell stack would be approximately 39.2 × 43 × 126 mm bare. This could improve capacity and stack thickness, but it is not electrically qualified and must not be charged at 4.20 V/cell by assumption.
Source: https://evanteon.com/catalog/cells/?article=EBH-001&family=high-capacity-pouch-cells&intent=technical-review

### Additional catalogue cross-check — Sopowers SPC1143125HP-8000
Catalogue entry: 3.7 V, 8 Ah, 10.7 × 43 × 126 mm, 8C continuous / 15C burst. Four-cell stack approximately 42.8 × 43 × 126 mm bare. No controlled datasheet/UN38.3 pack evidence reviewed; inquiry only.
Source: https://www.sopowers.com/

## 6. Mechanical fit implications
The 75 mm assembled enclosure study has an approximate gross straight-wall cavity of 59.8 × 134.8 × 70 mm before bosses, seals, local features, tolerance, connectors and wiring.
- Balder bare stack (126 × 43 × 44.4 mm) is directionally compatible with the gross envelope if length is placed along the 134.8 mm axis, width along 59.8 mm and stack thickness along 70 mm.
- A 130 × 47 × 50 mm finished-pack inquiry envelope is a useful target for supplier design discussion only. It leaves little length margin and must include tabs, BMS, fuse, thermistors, connector and swelling restraint.
- Even if the pack alone fits the gross cavity, it occupies most of the plan area. PCB/display/PA thermal architecture may need layered or partitioned packaging. No mechanical fit pass is claimed.
- No pouch cell may be compressed, folded, pierced, soldered directly, or placed against the PA thermal spine. Pack builder must specify permitted restraint and swelling clearance.

## 7. RFQ actions / external contact status
BATTERY-PACK-RFQ.md is updated to request:
- Balder C1143125HP-8000 or equivalent and EVANTEON LP-CELL115 as separate technical inquiry options.
- Exact chemistry, max charge voltage, cutoff, CC/CV profile, DCIR, discharge curves, thermal rise, swelling, cycle life, test conditions, UN38.3, safety documentation and traceability.
- Complete finished 4S1P pack drawing, including cell tabs, BMS/fuse, thermistors, balance lead, connector and restraint.
- Pack-level 12 A continuous / 20 A for 10 seconds evidence or a documented lower capability.
- Sample price, NRE, MOQ, lead time and shipping to Indiana.
No supplier has been contacted; no email sent; no order placed.

## 8. Decision
Preferred BMS candidate: BQ7694202PFBR, pending CRC firmware and 4S circuit review.
Preferred pack architecture: custom 4S1P conventional 3.7-V nominal pouch pack, 8 Ah minimum.
Preferred cell inquiry lead: Balder C1143125HP-8000; EVANTEON LP-CELL115 is a second technical inquiry because charge/cutoff data are not published in the current catalogue entry.
No cell, pack, secondary protector, FET, fuse, shunt, BMS circuit, enclosure depth or manufacturing output is approved for production. Continue engineering only; do not buy or energize.


## 4S Vcell Mode configuration derivation — preliminary, not production firmware
TI BQ76942 TRM Rev. B §13.3.2.19, Table 13-16 defines Vcell Mode bits: bit 0=Cell 1, bit 1=Cell 2, bit 2=Cell 3, ..., bit 9=Cell 10. A set bit enables that cell's protection; cleared bits disable protections for unused/interconnect positions. The TRM also notes the special default value 0x0000 treats all inputs as cell connections. TI's 8-cell example in SLUA991A uses a nonzero mask with bits set for the actual cells.

For the proposed 4S node assignment (actual cells 1, 2, 3 and 10), the arithmetic candidate mask is:
- Cell 10: bit 9 = 0x0200
- Cell 3: bit 2 = 0x0004
- Cell 2: bit 1 = 0x0002
- Cell 1: bit 0 = 0x0001
- Sum: 0x0207

This is a derived configuration candidate, not an approved production value. Confirm it in BQStudio against the exact silicon/firmware revision, confirm unused cell positions 4–9 are physically terminated as specified, read back all four intended cell voltages on a cell simulator, confirm unused channels do not trigger cell protections, and validate the full protection behavior before pack connection. Do not program OTP or connect a live pouch pack based only on this note.

TI references:
- BQ76942 TRM Rev. B, §13.3.2.19 / Table 13-16: https://www.ti.com/lit/ug/sluuby1b/sluuby1b.pdf
- TI Easy Configuration app note SLUA991A, §2.2 and 8-cell GG example: https://www.ti.com/lit/pdf/slua991


## Secondary cell-overvoltage protector down-select — preliminary
Preferred secondary OVP candidate: TI BQ771817DPJT.
- BQ7718 family supports 2S–5S Li-ion cell stacks and monitors each cell independently.
- BQ771817 threshold: 4.275 V nominal, 50 mV hysteresis, 1 s output delay, CMOS active-high output. This is a secondary emergency trip, not the normal charger regulation point.
- TI specifies ±10 mV OVP accuracy at 25°C; published threshold drift is wider at temperature extremes (for example up to −54 mV at 110°C). At the 110°C drift limit the nominal 4.275 V threshold could be approximately 4.221 V. Confirm the selected pouch cell's absolute maximum and allowed temperature range before using this threshold. The primary BQ76942 COV threshold and charger CV setting must be lower and coordinated to avoid nuisance trips while still protecting the cell.
- The BQ76942 TRM §6.8 / Figure 6-1 explicitly shows the FUSE pin interfacing with a separate secondary protector and external NFET/chemical fuse. The FUSE pin can detect a secondary protector asserting the fuse path. This provides a supported architecture for BQ76942 + BQ7718 + fuse; exact cell-tap, output, transistor, resistor, diode, fuse and configuration details still need to be captured from both datasheets and reviewed.
- Preferred prototype orderable package: BQ771817DPJT (8-pin WSON, small tape/reel). DigiKey listing showed 460 in stock at $1.68 each in the retrieved snapshot; inventory and tariff/lead time must be rechecked before any purchase. https://www.digikey.com/en/products/detail/texas-instruments/BQ771817DPJT/7101308
- TI datasheet Rev. L comparison table and limits: https://www.ti.com/lit/ds/symlink/bq7718.pdf
- TI BQ76942 TRM FUSE integration: https://www.ti.com/lit/ug/sluuby1b/sluuby1b.pdf

Status: preferred secondary-protector candidate only. Do not capture or order until the cell-maker maximum voltage/temperature limits are known, the BQ7718 cell-count wiring is verified, primary/secondary trip coordination is calculated, and fuse interrupt rating/energy is selected. BQ771817 is not a complete BMS by itself.


## TI BQ76942EVM reduced-cell implementation reconciliation — 2026-11-27
The official BQ76942EVM User's Guide Rev A §4.5 / Table 4-1 has now been reviewed. It confirms:
- The BQ76942 must use the top and bottom cells; unused inputs are reduced from next-to-top downward.
- For best reduced-cell transient behavior, unused VCx pins are shorted at the capacitor/IC side and the unused input resistor is removed; the corresponding capacitor is replaced by a 0-ohm link.
- For cell-simulator use, unused cell input terminals must also be shorted to eliminate simulated cell voltage.
- TI warns that reducing cell count while retaining the top cell causes the EVM's BQ7718 secondary-protector configuration not to match its datasheet; a new design should follow the secondary protector's datasheet.

For OUTPOST 4S, the working BQ76942 cell map remains physical cells 1/2/3/10 (VC1-VC0, VC2-VC1, VC3-VC2, VC10-VC9). The unused ladder positions 4–9 must be treated using the above reduced-cell method, with exact resistor/capacitor reference designators assigned only after the pin-level schematic is created and checked.

**Important secondary-protector hold:** BQ771817DPJT must NOT be connected by copying the BQ76942EVM BQ7718 wiring. Its 4S input configuration and external fuse drive must be derived independently from its own datasheet and the BQ76942 TRM. The BQ771817 remains a candidate only.

New detailed worksheet: BQ76942-4S-IMPLEMENTATION-WORKSHEET.md.
Source: TI BQ76942EVM User's Guide Rev A, §4.5, Table 4-1, §4.6 and §5.4: https://www.ti.com/lit/ug/sluuc32a/sluuc32a.pdf


## Secondary protector correction — direct TI 4S topology found (2026-11-27)
The earlier concern that BQ771817 could not be used in a 4S pack was too broad. TI BQ7718 datasheet Rev L §9.2 Figure 9-9 explicitly provides a 4-series-cell application schematic. The BQ771817 is therefore a viable candidate for the 4S architecture, but its exact external circuit and fuse interface still require detailed review.

For the BQ771817DPJT variant, TI's comparison table lists 4.275 V nominal OVP, 50 mV hysteresis, 1 s delay and CMOS active-high output. The 4S application drawing shows V5 and V4 tied to the top-of-stack reference; V3 senses the Cell 4/Cell 3 junction; V2 senses Cell 3/Cell 2; V1 senses Cell 2/Cell 1; VSS references Cell 1 negative. The cell input resistors/capacitors and VDD resistor/capacitor filter must be dimensioned/placed per the datasheet and layout guidance. This is a direct 4S BQ7718 topology, distinct from copying the 10S EVM's two-protector wiring.

This corrects the previous note: do not copy the EVM's 10S secondary protector wiring, but use the explicit 4S Figure 9-9 if the BQ771817 is selected. Still unresolved: exact RIN/CIN/RVD/CVD values, output transistor/chemical-fuse path, BQ76942 FUSE-pin interaction, threshold/temperature coordination with the chosen pouch cell, and fault injection. BQ771817 remains preferred candidate, not production-approved.

Source: TI BQ7718 datasheet Rev L §5, §6 and §9.2 Figure 9-9: https://www.ti.com/lit/ds/symlink/bq7718.pdf

[executed on device: Brendan (9bb7004c-aaa4-4c75-9b77-66a9e5f30e5b)]