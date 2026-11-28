# OUTPOST Rev B — BQ76942 4S implementation worksheet
Updated: 2026-11-27
Status: DESIGN INPUTS RECONCILED — NOT A RELEASED SCHEMATIC

## Scope
This worksheet converts TI's BQ76942 datasheet and BQ76942EVM User's Guide into a 4S cell-input implementation checklist. It is not a complete BMS circuit. Do not connect a live pack, fabricate, or program OTP from this worksheet.

## Selected monitor candidate
- U_BMS: Texas Instruments BQ7694202PFBR, 48-pin TQFP, I2C with CRC enabled.
- Confirm the actual purchased marking/variant and pinout against the exact datasheet before symbol/footprint release.
- REG1 default configuration and all multifunction pin assignments must be explicitly configured to match the OUTPOST MCU interface. Do not assume REG1 is a general-purpose system rail.
- CRC-enabled I2C requires firmware support and bus validation.

## Cell-stack and pin mapping
Define pack nodes from bottom to top:
- B0 = PACK_CELL_NEG / VSS reference.
- B1 = junction between physical cells 1 and 2.
- B2 = junction between physical cells 2 and 3.
- B3 = junction between physical cells 3 and 4.
- B4 = PACK_CELL_POS.

Required physical cell connections from TI BQ76942 datasheet §16.6:
| Physical cell | Stack node pair | BQ76942 pins |
|---|---|---|
| Cell 1 | B0 to B1 | VC0 to VC1 |
| Cell 2 | B1 to B2 | VC1 to VC2 |
| Cell 3 | B2 to B3 | VC2 to VC3 |
| Cell 4 (top) | B3 to B4 | VC9 to VC10 |

Cell input positions 4–9 are unused as actual cells. TI requires cells 1, 2 and 10 always be actual cells; unused inputs must not float. This mapping therefore preserves the required bottom and top cell inputs and uses cells 1/2/3/10 for the four physical cells.

## Reduced-cell termination — important EVM guidance
TI BQ76942EVM User's Guide Rev A, §4.5 and Table 4-1 (pp. 19–20) states:
- Reduce cell count by shorting unused cell inputs from next-to-top downward.
- For best transient behavior, short unused VCx pins at the capacitor/IC side and remove the unused input resistor.
- Replace the corresponding capacitor with a 0-ohm link to short the IC inputs.
- For a cell simulator, also short unused cell terminals at the terminal block to eliminate the simulated cell voltage.
- TI explicitly warns that when reducing the cell count with the top cell used, the resulting EVM BQ7718 secondary-protector configuration does not match its datasheet; the datasheet configuration is recommended for a new design.

For OUTPOST 4S, the candidate unused-position sequence is:
| Unused input position | External/simulator terminal node short | IC-side operation |
|---|---|---|
| Cell 9 | CELL9 to CELL8 | VC9-to-VC8 IC-side short per TI reduced-cell method |
| Cell 8 | CELL8 to CELL7 | VC8-to-VC7 IC-side short per TI reduced-cell method |
| Cell 7 | CELL7 to CELL6 | VC7-to-VC6 IC-side short per TI reduced-cell method |
| Cell 6 | CELL6 to CELL5 | VC6-to-VC5 IC-side short per TI reduced-cell method |
| Cell 5 | CELL5 to CELL4 | VC5-to-VC4 IC-side short per TI reduced-cell method |
| Cell 4 | CELL4 to CELL3 | VC4-to-VC3 IC-side short per TI reduced-cell method |

For each unused position, the exact resistor and capacitor reference designators must be matched to the OUTPOST schematic after the symbol/pin mapping is built. Do not populate a guessed generic chain: the terminal-side short and IC-side short are separate requirements for the EVM-style reduced-cell test setup. Confirm the final production arrangement against the BQ76942 datasheet figures, TI guidance and cell simulator before release.

VC0 must use the resistor/capacitor connection to VSS specified by the BQ76942 datasheet. BAT/VC10 top-of-stack supply and filtering must follow TI's recommended circuit. No VC pin may be left floating.

## Provisional configuration candidate
The previously derived Vcell Mode mask for actual cells 1, 2, 3 and 10 is 0x0207 (bits 9, 2, 1, 0). This is a configuration candidate only. Verify against exact TRM revision, bqStudio, exact silicon and a cell simulator. Confirm unused positions 4–9 are disabled for cell protection and that all four physical cell readings are correct. No OTP programming.

## TI EVM circuitry that is useful as a reference — not blindly copied
TI's BQ76942EVM User's Guide Rev A includes complete schematic sheets, layout and BOM:
- U1 BQ76942PFBR, 48-pin TQFP.
- Cell-sense resistor population in the EVM includes 20-ohm series resistors and 0.22-uF filter capacitors on the cell input ladder. The OUTPOST 4S adaptation must apply TI's reduced-cell instructions to unused channels; these EVM values are reference values and must be checked against current datasheet/layout recommendations.
- EVM sense resistor R24 is 1mΩ, 1% (Rohm PMR25HZPFV1L00). This is an EVM current range choice, not selected for OUTPOST. OUTPOST needs a measured load budget, sense range, power and Kelvin-layout calculation before choosing its shunt.
- EVM uses high-side protection FETs, thermistors and a fuse interface. The EVM's 10S component values/secondary protection topology are not a 4S drop-in.
- EVM secondary protection BOM uses two BQ771807DPJR devices for its 10S architecture. Do not copy this into OUTPOST.
- EVM BOM and circuit drawings are reference material only; package, voltage/current rating, sourcing and OUTPOST load/thermal conditions must be checked for every reused part.

## Secondary overvoltage protection — HOLD
BQ771817DPJT remains a research candidate only. The EVM guide specifically warns its reduced-cell top-cell configuration does not match the BQ7718 datasheet. Therefore:
1. Do not wire BQ771817 by simply copying the BQ76942EVM secondary-protector connections.
2. Independently derive the BQ771817 4S cell-sense pin assignment from its own datasheet.
3. Confirm the exact BQ771817 output type, drive requirements, fault delay, latch/reset behavior and supply conditions.
4. Derive the external NFET/chemical fuse circuit and BQ76942 FUSE-pin interface from the BQ76942 TRM.
5. Coordinate the BQ771817 threshold and temperature drift with the selected pouch cell maker's absolute maximum voltage and temperature limits.
6. Review and test the entire independent path before approval.

## Not yet selected — do not invent values
- Pouch cell exact MPN, maximum charge voltage, cutoff voltage, charge/discharge temperature, impedance, current capability and pack drawing.
- Primary COV/CUV/OV/UV delays and thresholds.
- OCC/OCD/SCD thresholds and delays.
- CHG/DSG high-side FET part numbers, gate resistors and charge-pump capacitors.
- Pack fuse, chemical fuse, interrupt rating and coordination with cells/FETs/interconnects.
- Shunt resistance, pulse/continuous dissipation and Kelvin routing.
- Balance resistor values, power rating, thermal spacing and balancing policy.
- Thermistor part number, placement, open/short diagnostics and charge/discharge temperature limits.
- Pack connector, cell-tap connector, pin sequencing, keying, touch protection and harness wire gauge.
- BQ76942 multifunction pin assignment, REG1 usage, wake/reset behavior, I2C pullups/CRC and firmware fault handling.
- Hardware TX inhibit and charger inhibit interface from BMS faults.

## Required next engineering steps
1. Obtain the controlled cell datasheet and complete pack drawing. The current Balder/EVANTEON catalogue candidates are not enough to set protection thresholds.
2. Build the exact BQ7694202PFBR symbol from the TI pin table and independently audit every pin against package pad numbers.
3. Draw the cell ladder with the 4S mapping above and TI reduced-cell IC-side short / resistor removal scheme.
4. Build the power FET, shunt, fuse and secondary-protector circuits only after load and fault-current calculations.
5. Verify BQ771817's 4S topology separately from its datasheet; no inherited EVM wiring.
6. Run KiCad electrical ERC after real symbols and nets exist; independently review the netlist.
7. Validate with a current-limited cell simulator and fault injection. No real pack during initial validation.
8. Configure volatile registers in bqStudio first. TI warns OTP programming is permanent and can make hardware incompatible after circuit changes; do not program OTP until design and configuration are fully validated.

## Primary sources
- TI BQ76942 datasheet Rev B: https://www.ti.com/lit/ds/symlink/bq76942.pdf
- TI BQ76942 TRM Rev B: https://www.ti.com/lit/ug/sluuby1b/sluuby1b.pdf
- TI BQ76942EVM User's Guide Rev A, §4.5, Table 4-1, §4.6 and §5.4 schematic/BOM: https://www.ti.com/lit/ug/sluuc32a/sluuc32a.pdf
- TI BQ76942EVM official design files landing page: https://www.ti.com/tool/BQ76942EVM

## Status
Cell-input node assignment and reduced-cell design method have been reconciled to TI's published guidance. This is meaningful design progress, but it is not a complete electrical schematic. Secondary OVP, power FETs, shunt, fuse, protection thresholds and exact pack data remain open. Manufacturing status remains HOLD.


## Secondary protector — superseding direct 4S reference
A direct 4S topology is available in TI BQ7718 datasheet Rev L §9.2 Figure 9-9. For BQ771817DPJT, TI lists 4.275 V nominal OVP, 50 mV hysteresis, 1 s delay and CMOS active-high output. Figure 9-9 shows the four cell differential inputs using V1 through V4, with V5 and V4 both tied to the top-of-stack reference; V3, V2 and V1 connect to the successive lower cell junctions; VSS connects to the bottom of Cell 1. Use this direct 4S example rather than the BQ76942EVM's 10S secondary-protector wiring.

This does not yet close the secondary-protection circuit. Verify the precise pin-level netlist and recommended RIN/CIN/RVD/CVD values, derive the CMOS active-high OUT interface to the external NFET/chemical fuse and BQ76942 FUSE pin, and coordinate the 4.275 V nominal threshold (including full temperature drift) with the actual pouch-cell maximum voltage and primary COV/charger regulation. No values or fuse circuit are approved yet.

Source: TI BQ7718 datasheet Rev L, §5, §6 and §9.2 Figure 9-9: https://www.ti.com/lit/ds/symlink/bq7718.pdf


## BQ771817 secondary protector — datasheet-level 4S network
TI BQ7718 datasheet Rev L §9.1 / Table 9-1 and §9.2 Figure 9-9 provide the following 4S implementation inputs:
- U_OVP: BQ771817DPJT, 4.275 V nominal OVP, 50 mV hysteresis, 1 s output delay, CMOS active-high output.
- Pin map (DPJ WSON-8): 1 VDD, 2 V5, 3 V4, 4 V3, 5 V2, 6 V1, 7 VSS, 8 OUT.
- Four-cell connection: VSS to B0; V1 to B1; V2 to B2; V3 to B3; V4 to B4; V5 also to B4 as shown in Figure 9-9. This leaves the V5–V4 differential unused/zero while the four real cell differentials are monitored by V4–V3, V3–V2, V2–V1 and V1–VSS.
- Each cell input RIN: 900–1100 Ω, nominal 1.0 kΩ. TI warns changing this value changes cell measurement accuracy and OVP trigger level.
- Each CIN: 0.01–0.1 µF.
- RVD: 100 Ω–1 kΩ.
- CVD: 0.1 µF nominal.
- TI layout note: place V1 and VDD RC filters close to their terminals; route VSS to CELL−.
- The BQ771817 variant uses CMOS active-high OUT; the datasheet's external pull-up resistor instruction applies to open-drain active-low variants, not this CMOS variant.

These are TI datasheet ranges/reference values for the BQ7718 input network, not final BOM release. Select exact capacitor voltage rating, dielectric, package, resistor tolerance, transient behavior and PCB layout after reviewing all cell and IC constraints. The external fuse transistor and BQ76942 FUSE pin interaction are not resolved by Figure 9-9 and must be designed from the BQ76942 TRM and the selected chemical fuse's electrical/thermal characteristics.

Source: TI BQ7718 datasheet Rev L §5 Table, §6 Table 6-1, §9.1 Table 9-1, §9.2 Figure 9-9 and §11.1: https://www.ti.com/lit/ds/symlink/bq7718.pdf


## BQ76942 FUSE / independent secondary-protector interface
TI BQ76942 TRM Rev B §6.8, Figure 6-1 gives a shared fuse-trigger interface:
- BQ76942 FUSE output and the external secondary-protector output each feed the gate-control node through separate 5.1-kΩ resistors.
- The gate-control node has a 100-kΩ pull-down to ground.
- The node drives an external NFET that actuates the chemical-fuse trigger path.
- When BQ76942 is not asserting its own FUSE output, the FUSE pin is high impedance and can detect the secondary protector's assertion.
- Enable BQ76942 Second Level Protector PF using Settings:Permanent Failure:Enabled PF B[2LVL] and Settings:Manufacturing:Mfg Status Init[PF_EN].
- BQ76942 PF_FUSE controls its own fuse-blow action. Fuse placement changes the relevant configuration: PF_FUSE when fuse is between top of stack and high-side protection FETs; PACK_FUSE when fuse is between FETs and PACK+; consult the exact TRM before choosing the physical location.
- BQ76942 FUSE assertion duration is controlled by Fuse Blow Timeout. The 2LVL monitor checks the FUSE pin once per second and requires its configured delay before generating a PF status.

For OUTPOST, this is a supported shared-trigger architecture concept, but the actual chemical fuse, trigger element, NFET, gate protection, pull-down, series resistors, fuse location, and BQ771817 output interface must be checked against both devices' electrical limits and the chosen fuse's datasheet. The BQ771817 output is CMOS active-high, matching the general logic polarity shown, but do not assume it can directly supply a fuse-trigger current; it only drives the gate-control network.

Source: TI BQ76942 TRM Rev B §5.3 and §6.8 Figure 6-1: https://www.ti.com/lit/ug/sluuby1b/sluuby1b.pdf

[executed on device: Brendan (9bb7004c-aaa4-4c75-9b77-66a9e5f30e5b)]