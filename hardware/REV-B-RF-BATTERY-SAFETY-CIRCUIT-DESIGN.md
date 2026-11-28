# OUTPOST Rev B — RF, Battery and Hardware Safety Circuit Design

**Date:** 2026-11-27  
**Status:** circuit architecture and design constraints; not a released schematic.  
**Applies to:** Rev B single integrated main PCB, removable 4S2P battery, separate HF / wideband receive chains and VHF/UHF FM transmitter.

This document replaces vague “add protection” notes with explicit circuit partitions, fault behavior, interfaces and verification gates. Component values, footprints and exact pin connections must come from the current manufacturer datasheets and reference designs. No guessed RF matching values or battery protection thresholds are authorized.

## 1. Top-level architecture and separation

Use four electrically and physically separated RF domains:
1. HF receive: 100 kHz to below 70 MHz.
2. Wideband receive: 70 MHz to 6 GHz through AD9361.
3. VHF/UHF analog FM transmit: 144–148 MHz and 420–450 MHz baseline.
4. LoRa: US 902–928 MHz through SX1262.

Do not use one broadband antenna switch to connect every chain. Use separate antenna ports / internal antennas where packaging allows. If the enclosure requires shared antennas, the final switch topology must be explicitly designed for frequency isolation, power handling and fail-safe states. The 15 W PA output must never have a conductive path to either SDR receiver input or the LoRa RF input. See `REV-B-TX-MAINBOARD-INTEGRATION.md` for proposed TX net names and sequencing, and `REV-B-RF-BENCH-VALIDATION-PLAN.md` for the staged bench test plan.

Place the VHF/UHF PA, output matching/filter network and antenna connector at one board edge, with a continuous thermal spreader to the enclosure. Keep the AD9361, HF ADC/front end, GNSS and LoRa sections away from the PA drain node, boost converter switch node, antenna feed and digital clock harmonics. Partition grounds by placement/current return and join them according to RF/PCB stack-up review; do not split a high-speed ground plane casually.

## 2. VHF/UHF transmitter and RF protection

### 2.1 Signal chain

Beken BK4819 candidate (full datasheet/pinout/reference output network and authorized supply still required)
→ band-specific low-power selection and calibrated attenuation/level control
→ one selected Mini-Circuits PHA-13HLN+ driver (separate 2 m and 70 cm devices; +8 V)
→ one selected Mitsubishi RA30H1317M1 (2 m) or RA30H3847M1 (70 cm) PA module (12.5 V drain, controlled VGG)
→ independent band-specific harmonic filter
→ high-power band selector (if one shared antenna is retained)
→ forward/reflected directional coupler and detector
→ fail-safe high-power T/R switch
→ antenna port.

The driver down-select is provisional: exact gain/P1dB at 144–148 and 420–450 MHz must be confirmed. The band selector and T/R switch are separate functions. Do not merge PA outputs or switch RF while PA drive/drain is active.

Selected PA devices: Mitsubishi Electric RA30H1317M1-501 for 135–175 MHz (2 m) and RA30H3847M1-501 for 378–470 MHz (70 cm). Both are manufacturer-documented 30 W modules at 12.5 V and cover the OUTPOST target bands. They will be operated at a controlled 15 W target; that operating point must be measured and validated. Datasheets: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h1317m1.pdf and https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h3847m1.pdf.

### 2.2 Required PA supply and fault controls

- 4S battery (12.0–16.8 V) feeds a dedicated LM5176-based four-switch buck-boost candidate for the 12.5 V PA drain rail. Provisional design envelope is 75 W / 6 A output and 8 A battery input path; external power components and current-trip values remain open pending measured 15 W PA current/efficiency. See `REV-B-12V5-PA-POWER-SUPPLY.md`.
- Converter must be finalized from measured PA drain current at the controlled 15 W operating point and required duty cycle, including startup and mismatch margin. Do not size from the modules' 30 W rating alone.
- PA drain supply has a normally-off high-side load switch / eFuse, input fuse, current sense and hardware overcurrent trip.
- Provide a separate +8 V driver rail for the selected PHA-13HLN+ and controlled VGG/bias for the selected Mitsubishi PA. PA module VGG gate-bias and VDD drain sequencing must follow each Mitsubishi datasheet; hardware must default VGG to the off state and remove RF drive before PA shutdown.
- A PA overtemperature sensor is mounted at the transistor thermal land / heat spreader. An independent comparator or safety supervisor removes PA enable on overtemperature; firmware telemetry is secondary.
- Forward/reflected power detector trips on excessive VSWR/reflected power. Its threshold must be derived from the PA safe-operating-area and coupler calibration, not an arbitrary value.
- A watchdog-controlled PA_EN is AND-gated with physical TX_LOCKOUT, thermal-safe, supply-good, valid-band, valid-frequency and T/R-state signals. Default pull-downs force PA off when any controller is unpowered or disconnected.
- Hardware sequencing prevents RF drive before PA drain/bias is valid and removes RF drive before drain/bias shutdown.
- The T/R device must default to receive when unpowered. Hardware timing must prevent hot-switching under RF power.
- The output filter must be band-switched and validated for harmonics/spurs in both bands at every allowed power setting. Do not rely on firmware-only harmonic suppression.
- Add RF-rated ESD protection at external antenna ports only after insertion loss/capacitance are checked through 6 GHz where applicable. A generic TVS diode can destroy high-frequency receiver performance.

### 2.3 TX inhibit truth table

| Condition | PA_EN | RF drive | Antenna path |
|---|---:|---:|---|
| Power off / reset / brownout | 0 | 0 | RX |
| Physical lockout asserted | 0 | 0 | RX |
| Boot / recovery / firmware update | 0 | 0 | RX |
| Watchdog missing / supervisor fault | 0 | 0 | RX |
| Thermal / overcurrent / high VSWR trip | 0 | 0 | RX |
| Band/frequency privilege check not valid | 0 | 0 | RX |
| All hardware and software permits valid, PTT active | 1 | permitted | TX |
| PTT released | 0 | 0 | RX |

Physical TX_LOCKOUT is a latching or maintained physical control in series with the hardware enable path. It cannot be overridden by the touchscreen, software profile, bootloader or USB update. A separate PTT control remains required. A “license mode” is only a UI convenience; it is not legal authorization.

### 2.4 Receiver front-end protection

Each receive port has its own DC block (where appropriate), RF-rated ESD path, input limiter, switchable attenuation and preselection. Use low-capacitance protection and validate S-parameters; no generic TVS part is selected yet.

- HF path: antenna → low-frequency surge/ESD network → switchable HF preselector → calibrated attenuator → overload limiter → optional bypassable low-noise gain stage → HF ADC anti-alias filter/driver → AD9230.
- Wideband path: antenna → low-capacitance ESD → broadband limiter → switched preselector/filter bank → attenuator → optional bypassable LNA → AD9361 RX input.
- Receiver protection must be tested for both small-signal insertion loss/noise figure and large-signal survivability. An LNA must be bypassable or protected when strong signals are present.
- Provide a hardware RX mute / overload indicator. Software gain control cannot replace front-end attenuation.
- Keep the transmitter output physically and electrically isolated from both receive inputs. Add a hardware interlock so the receive path is disconnected or protected before TX is enabled; verify isolation at 144 MHz and 440 MHz under full output power.

## 3. Battery architecture — 4S2P removable pack

### 3.1 Cell and energy choice

Selected cell candidate: Molicel INR-21700-P45B, eight cells in 4S2P:
- 4 series groups; each group contains two matched cells in parallel.
- Nominal pack voltage 14.4 V; maximum charge voltage 16.8 V.
- Nominal capacity 9.0 Ah; nominal energy 129.6 Wh.
- Cell vendor lists 4.5 Ah typical, 45 A maximum discharge, 21.6 mm maximum diameter and 70.2 mm maximum height.
- Raw cell pack is roughly 86.4 × 43.2 mm cross-section by 70.2 mm cell length when arranged 4-wide × 2-thick. This is a geometric estimate only. The enclosure and battery bay must be CAD-checked with insulation, holders, interconnects, clearances and connector.

The prior 160 × 80 × 55 mm envelope is not a verified fit for this pack. Increase the planning envelope to **180 × 100 × 65 mm external** until the mechanical model proves a smaller package. Do not shrink the case or order the PCB before CAD fit is complete.

At 80% usable energy and 90% conversion efficiency, estimated usable system energy is about 93 Wh. For 72 hours, the battery-side average load must be no more than approximately 1.29 W. This is a stringent target. Continuous AD9361 operation, continuous display or frequent high-power transmission will exceed it. Firmware must support low-power standby, scheduled scan/receive windows, display sleep and duty-cycled GNSS/LoRa. Validate runtime using a representative field-use profile and measured current.

### 3.2 Cell interconnect and pack safety

- Use new, authentic, same-lot cells with matched state of charge, capacity and DC resistance. Reject damaged, dented, corroded or mismatched cells.
- Cell interconnects are welded nickel/copper designed for peak current and fault clearing; do not solder directly to cell cans.
- Each parallel pair is treated as one monitored series group. Cells within each pair must be matched and permanently paralleled with appropriate interconnect design.
- Provide a pack-level fuse close to the cell positive output, sized to interrupt prospective short-circuit current and coordinated with wiring, connector and protection FETs.
- Provide cell insulation rings, fishpaper barriers, abrasion protection, strain relief, mechanical compression control and temperature sensing. No cell can may contact the enclosure or PCB.
- Removable pack connector is keyed, touch-safe, rated for worst-case continuous and pulse current, and has sequenced contacts if required. Cell-tap pins are recessed and protected from shorts.
- Battery pack assembly and safety qualification must be performed by a qualified battery-pack manufacturer. No hand-built pack is authorized for field use.

### 3.3 BMS circuit

Use TI BQ76952 as the 4S cell monitor/protector candidate, implemented on the main PCB to preserve the single-board radio requirement. The removable pack exposes B+, B-, and the four series-group sense nodes through a keyed, recessed connector. This is a high-risk connector: design short-circuit protection and connector insertion/removal behavior before PCB capture.

Required circuit blocks:
- BQ76952 cell-sense inputs with TI-recommended per-cell RC filters and input protection.
- High-side charge/discharge back-to-back N-channel MOSFET bank controlled by CHG/DSG, sized from measured system peak current, RDS(on), safe operating area and thermal rise.
- Dedicated current shunt with Kelvin SRP/SRN routing; set overcurrent and short-circuit thresholds from measured load and pack limits.
- At least two battery temperature sensors: cell-pack thermistor and power-FET/PCB thermistor. Charger TS is independently connected to the pack temperature sensor per TI guidance.
- Cell balancing resistors/transistors sized from thermal calculations; balance only under validated voltage/temperature conditions.
- Independent secondary overvoltage/overtemperature protection and a one-time fuse path for catastrophic protection failure, following TI BQ76952 reference implementation. Do not assume the monitor IC alone is sufficient.
- Hardware charge and discharge cutoff; host MCU can request sleep but cannot force FETs on after a protection fault.
- Safe precharge/predischarge path for large system capacitance and charger connection.
- Pack-present, charge-enable and battery-fault signals to the system supervisor.
- Configuration image must set 4S cell count, Li-ion chemistry, cell OV/UV, charge/discharge overcurrent, short-circuit, temperature, balancing and permanent-failure behavior using cell datasheet and system validation. Do not copy 16S example thresholds.
- BMS communications loss, corrupted configuration, open sense wire or implausible cell reading must disable charge and high-power TX and raise a latched fault.

Do not place the BMS in the pack and again on the main board without an explicit architecture review. Current baseline is main-board BQ76952 plus protected removable cell assembly, with the pack fuse and cell-level passive safety physically adjacent to the cells.

## 4. USB-C PD, charging and system power path

**BQ25756 first-pass 4S charger values are now calculated and recorded in `REV-B-CIRCUIT-IMPLEMENTATION-DECISIONS.md`.** The current design point is 20 V USB-PD input, 250 kHz switching, 2 A pack charge limit, and 2.5 A input hardware limit. First-pass parts/values: R_ICHG 26.1 kΩ, R_ILIM_HIZ 21.0 kΩ with 2 mΩ R_AC_SNS, 5 mΩ R_BAT_SNS, 249 kΩ / 25.1 kΩ FB divider, 1.000 MΩ / 6.98 kΩ / 58.3 kΩ ACUV/ACOV divider, four AONS66614 FETs, and IHLP76767GZ-01 10 µH inductor. Use at least 80 µF effective input and output capacitance after derating. These are schematic-capture starting values and still require tolerance, thermal, transient and layout validation.


Use TPS26750 as the USB-C PD controller and BQ25756 as the 4S buck-boost charger controller, subject to full schematic review against TI reference design. TI documents the TPS26750 as PD controller with managed power-path control and charger coordination; it is not the battery charger itself. BQ25756 supports 4S Li-ion and up to 70 V input.

- Request a 20 V / 3 A (60 W) sink contract for the initial USB-C input profile. Do not assume every adapter/cable supports it.
- USB-C connector VBUS requires correctly rated ESD/surge protection, input fuse/current limit, reverse-current blocking and thermal design.
- Route negotiated VBUS through the PD-controlled power path to the charger/system input. Do not connect VBUS directly to cells.
- BQ25756 implements the buck-boost charge power stage with four external MOSFETs, inductor, current-sense resistor, input/output capacitors and thermistor network exactly per the current TI datasheet/design calculator. Values must be calculated from 20 V input, 4S battery range, target charge current, ripple, saturation and thermal limits.
- Initial firmware charge-current limit target: **2 A pack current** pending pack vendor approval and thermal testing. This is a conservative engineering starting point, not final cell limit or a hardwired value. Hardware resistor/current-limit and BMS cutoff remain protective.
- The charger must stop charging on battery overvoltage, overtemperature, missing/invalid thermistor, BMS fault, pack removal, input overvoltage or charger fault.
- Separate system rail from battery charge path with a power-path controller/ideal-diode arrangement so radio load transients do not destabilize charging or backfeed USB-C.
- The 12.5 V PA buck-boost rail is independent of low-noise SDR/FPGA rails. PA converter switching must be disabled during RX where practical and physically located/filtered away from sensitive RF.
- 60 W is maximum negotiated input power, not battery charging power. Charge rate is limited by pack temperature, cell manufacturer specification, connector, FETs, charger thermal design and concurrent system load.

## 5. Hardware TX safety interlock

Implement a hardware safety chain independent of the main CPU:
- Physical TX_LOCKOUT switch directly gates a dedicated safety supervisor / logic gate.
- Hardware watchdog output must be toggling within a valid window.
- Power-good rails, PA thermal comparator, PA current trip, VSWR/reflected-power trip and BMS battery-fault line are wired into a fail-safe AND chain.
- PTT request is accepted only if every permit input is valid.
- Any open wire, missing supply, unpowered supervisor or asserted fault resolves to PA disabled.
- The supervisor output drives both the RF drive mute and PA supply enable; it is not merely a GPIO to the SoC.
- Add a physical receive-only lockout indication driven from the actual hardware gate state, not the UI state.
- Firmware update/recovery connector state must also assert TX inhibit. USB data presence alone must not arm or enable TX.
- Provide test points for lockout, PTT, watchdog, PA enable, bias-good, drain-good, thermal trip and VSWR trip.

## 6. Required design verification before order

### Battery and charging
- Verify all 4 cell-group voltages and balancing behavior across full charge/discharge.
- Test open-wire, shorted sense, reversed connector, pack insertion/removal, charger unplug, brownout, charger fault, BMS communications loss and MCU reset.
- Verify charge cutoff, discharge cutoff, overcurrent, short-circuit, overtemperature, secondary protector and fuse operation.
- Measure MOSFET, shunt, connector, cell and charger temperatures at maximum continuous and transient load.
- Verify USB-C PD negotiation, 20 V/3 A contract, cable/adapter fallback, reverse-current protection and charge/system load sharing.
- Pack manufacturer must supply UN 38.3 test summary and applicable safety documentation; transport and end-product compliance remain separate.

### RF and TX safety
- Measure TX/RX isolation with full TX output and all switch states.
- Verify antenna mismatch/reflected-power trip, PA overcurrent, overtemperature, watchdog loss, lockout, brownout and update mode all remove RF drive and PA power.
- Measure output power, gain, efficiency, harmonics, spurious emissions, occupied bandwidth and thermal behavior at 144–148 and 420–450 MHz, for each power setting and duty cycle.
- Validate filter rejection and receive desense on HF, AD9361 and LoRa while transmitting.
- Verify ESD protection does not compromise sensitivity, noise figure or 6 GHz insertion loss.
- Test receiver overload recovery and limiter survival with controlled RF test equipment.

### Manufacturing
- No Gerbers, CPL or assembly order until the exact IC pinouts, footprints, external MOSFETs, charger passives, RF matches and protection networks are captured in KiCad and independently reviewed.
- ERC/DRC, impedance/stack-up review, thermal review, mechanical fit, assembly polarity review and test-point coverage are mandatory.
- First board is a lab prototype. It is not approved for human-worn/field use until battery and RF safety tests pass.

## 7. Primary references

- TI BQ76952 product and datasheet: https://www.ti.com/product/BQ76952 and https://www.ti.com/lit/ds/symlink/bq76952.pdf
- TI BQ76952 technical reference manual (secondary protector / fuse behavior): https://www.ti.com/lit/ug/sluuby2b/sluuby2b.pdf
- TI BQ25756 product and datasheet: https://www.ti.com/product/BQ25756 and https://www.ti.com/lit/ds/symlink/bq25756.pdf
- TI TPS26750 product and datasheet: https://www.ti.com/product/TPS26750 and https://www.ti.com/lit/ds/symlink/tps26750.pdf
- Molicel P45B cell specifications: https://www.molicel.com/product/inr-21700-p45b/
- Mitsubishi RA30H1317M1 datasheet: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h1317m1.pdf
- Mitsubishi RA30H3847M1 datasheet: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h3847m1.pdf
- FCC Part 97 frequency allocations and sharing rules: https://www.ecfr.gov/current/title-47/section-97.301 and https://www.ecfr.gov/current/title-47/section-97.303

Implementation requirements, fail-safe truth-table behavior, sequencing and the test matrix are detailed in `REV-B-HARDWARE-TX-INHIBIT-IMPLEMENTATION.md`.

**Release decision:** circuit architecture is defined; the electrical schematic, exact passives/FETs/fuses, RF matches, thermal design, mechanical fit and test evidence are not. Manufacturing remains HOLD.
