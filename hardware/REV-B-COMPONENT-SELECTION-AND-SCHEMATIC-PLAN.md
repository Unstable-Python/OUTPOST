# OUTPOST Rev B — Component Selection and Schematic Entry Plan

**Status: engineering selection baseline; no schematic or fabrication files released.**
**Mechanical envelope:** 180 mm wide × 100 mm high × 65 mm maximum depth is the superseding CAD planning profile. The 140 × 65 × 35 mm profile is historical comparison geometry only.
**Board requirement:** one integrated PCB. This remains a constraint, but it does not make every requested subsystem electrically or thermally feasible in this enclosure.

## 1. Confirmed receiver requirement

**User decision, 2026-11-27:** retain full **100 kHz–6 GHz receive coverage** as a core OUTPOST requirement. Do not reduce the lower limit to 70 MHz merely to simplify the design. The intended architecture is multiple receive sections on the same integrated PCB, including a dedicated HF path below 70 MHz and a wideband RF path for the higher frequencies.

This is a requirement decision, not proof that coverage, sensitivity, simultaneous reception, or performance across the full span has been achieved. It may add component, filtering, switching, shielding, calibration, layout and test costs. No reliable cost delta is available until the architecture and BOM are selected.

## 2. Decisions established from source documentation

| Subsystem | Candidate / direction | Evidence and design consequence | Status |
|---|---|---|---|
| Wideband SDR | AD9361-class RFIC for 70 MHz–6 GHz portion | AD9361 RX range is 70 MHz–6 GHz; it does not cover the 100 kHz–70 MHz portion. External RF front-end, filters, clocking, high-speed digital interface and careful layout are required. | Candidate only |
| HF receive below 70 MHz | Dedicated HF receiver/front-end on the same PCB | Required by the confirmed 100 kHz lower limit. Exact receiver IC, preselection, filtering, gain control, switching and ADC/interface architecture unresolved. | Required; component selection open |
| LoRa | Semtech SX1262, US 902–928 MHz implementation | SX1262 supports 150–960 MHz and up to +22 dBm per Semtech; matching/filtering, antenna and FCC-compliant configuration remain necessary. | Candidate only |
| VHF/UHF transmit | Dedicated amateur-radio transceiver and PA | Exact bands, modulation, output stage, harmonic filtering, duty cycle and thermal design are unresolved. | Open blocker |
| Compute | Soldered-down Linux-capable SoC/SOM-free design | Need CPU/GPU/FPGA throughput, memory, storage, boot and thermal budget. A plug-in compute board would violate the one-PCB requirement. | Open blocker |
| GNSS | Compact GNSS receiver IC | Choose antenna type, supported constellations, backup supply and RF isolation. | Open blocker |
| Power | USB-C PD sink + protected battery power path | 60 W input target needs PD negotiation, charger/power-path design, thermal review and battery charge limits. Connector input rating is not battery charge power. | Open blocker |
| Display/audio/controls | 2.8-inch display interface, codec, speaker amp, encoder, tactile keys | Exact module dimensions, interfaces, impedance and connector locations must be selected from datasheets. | Open blocker |

## 3. Verified RF coverage issue

The Analog Devices AD9361 datasheet specifies receive coverage from **70 MHz to 6.0 GHz**. It therefore cannot, by itself, satisfy the confirmed **100 kHz to 6 GHz** receive target. OUTPOST must use a separate HF receive path below 70 MHz alongside the higher-frequency SDR path. Both sections must remain on the one integrated PCB unless the user explicitly changes that requirement.

The Semtech SX1262 is a viable LoRa IC candidate for a US 902–928 MHz design because its supported range is 150–960 MHz. Its +22 dBm maximum is an IC capability, not a guarantee of compliant radiated power after the matching network and antenna.

The full receive span is a tuning/coverage requirement, not a promise of uniform sensitivity, simultaneous reception over the entire span, or decoding of every signal. Front-end filtering, antenna response, overload protection, RF switching, shielding, calibration and strong-signal testing will determine real performance.

## 4. Power and thermal feasibility gate

A 15 W RF output target is not a 15 W battery load. At an illustrative 40–60% PA efficiency, the PA alone would draw approximately 33–50 W DC while transmitting, before compute, SDR, display and conversion losses. The actual efficiency must come from the selected PA and operating frequency. This is a serious thermal and battery-current challenge in the depth-limited planning envelope.

The 60 W USB-C PD input target is a separate charging/input capability. It must not be interpreted as permission to charge a cell at 60 W; the battery chemistry, cell count, temperature, charger and protection limits determine the safe charge rate.

Before selecting a battery or PA, complete a power budget for receive, idle, scan, LoRa transmit, VHF/UHF transmit, simultaneous use, charging and fault conditions. Do not place battery cells adjacent to a PA or hot converter without a validated thermal barrier and temperature analysis.

## 5. Recommended engineering sequence

1. **[Complete]** Confirm the full 100 kHz–6 GHz receive requirement; retain a dedicated HF path below 70 MHz.
2. Freeze the supported amateur bands and whether 15 W is a peak target with a defined duty cycle or a continuous rating.
3. Select the compute architecture and verify the one-PCB constraint.
4. Select display, GNSS, audio, controls, USB-C PD controller, battery chemistry and cell format from datasheets.
5. Select the HF receiver and higher-frequency SDR/RF components; obtain vendor reference designs and footprint/land-pattern data.
6. Build a complete power tree and worst-case thermal/current budget.
7. Draw the KiCad schematic and assign verified footprints.
8. Review RF partitions, stack-up, controlled impedance, grounding, shield cans, antenna interfaces and transmit inhibit.
9. Route the PCB only after the board outline and mechanical stack are verified against the enclosure.
10. Run ERC/DRC, independent schematic/layout review and mechanical collision checks.
11. Generate Gerbers, drill, BOM with manufacturer part numbers, CPL/centroid and assembly drawings.
12. Upload the verified manufacturing package to PCBWay for an actual quote.

## 6. Do not fabricate yet

No Gerbers, drill files, complete KiCad schematic, routed PCB, BOM or CPL are present for this design. Creating placeholder outputs would risk a nonfunctional board and a wasted order. The 180 × 100 × 65 mm figures are a superseding CAD planning profile, not a PCB outline or validated enclosure.

## 7. References

- Analog Devices, AD9361 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/ad9361.pdf
- Analog Devices, AD9361 product page and software resources: https://www.analog.com/en/products/ad9361.html
- Semtech, SX1262 product page and datasheet links: https://www.semtech.com/products/wireless-rf/lora-connect/sx1262
- PCBWay standard PCB quote: https://www.pcbway.com/orderonline.aspx
- PCBWay SMT assembly quote: https://www.pcbway.com/quotesmt.aspx

## 8. Release checklist

- [x] Confirm full 100 kHz–6 GHz receive requirement
- [x] Require a separate HF path below 70 MHz on the same PCB
- [ ] Amateur band plan and transmit duty-cycle decision
- [ ] Compute IC / memory selected
- [ ] HF receiver path component selected
- [ ] AD9361-class SDR front end confirmed or replaced
- [ ] VHF/UHF transceiver and PA selected
- [ ] SX1262 RF network and antenna selected
- [ ] GNSS, audio, display and controls selected
- [ ] USB-C PD, charger, battery and protection selected
- [ ] Power/thermal budgets approved
- [ ] KiCad schematic and footprints completed
- [ ] PCB outline and stack-up approved
- [ ] Routed PCB passes ERC/DRC and mechanical review
- [ ] Gerbers, drill, BOM and CPL generated
- [ ] PCBWay quote reviewed before order


## 9. Intended user experience: assembled board and firmware

The intended end-user experience is **install the assembled PCB, connect the battery/display/antennas and other specified non-PCB parts, then load or update OUTPOST firmware/software and configure the device**. The user should not have to solder individual ICs or manually wire the RF subsystems during normal assembly if PCBWay assembly is selected and the design is released with a complete, verified BOM and CPL.

Firmware alone cannot create missing hardware. Before the device can behave as plug-and-play, the PCB must already contain the selected receiver paths, filters, RF switches, transceiver/PA, compute, power management, GNSS, LoRa and interfaces. The first prototype will also need board bring-up, bootloader/firmware installation, RF calibration or alignment where required, power validation, and transmit-inhibit testing. Some RF components may require factory configuration or calibration data.

**Manufacturing/assembly target:** deliver a PCBWay-ready fabrication and SMT-assembly package so the board arrives with the specified components populated. Any parts that cannot be machine-assembled (for example, connectors, shields, battery contacts or mechanical controls) must be explicitly listed with a documented hand-assembly procedure. No assumption that every part is automatically populated.

**Software target:** provide a signed/recoverable firmware update path, a first-boot setup flow, hardware self-test, RF-path detection/configuration, safe default receive-only state, and documented recovery procedure. Firmware must never bypass the physical transmit-inhibit circuit.

**Acceptance target:** after assembly and initial engineering validation, a user should be able to install the board and load/update the OUTPOST software without designing circuits, soldering fine-pitch components, or manually configuring RF matching networks. This is a design goal; it is not yet demonstrated.


## 10. Updated user-confirmed targets — 2026-11-27

- Maximum VHF/UHF RF output target: **15 W**, with 5 W and 10 W lower-power modes where supported. This is a target pending band-specific PA selection, thermal analysis and regulatory review.
- Battery: removable rechargeable lithium-ion pack.
- Endurance: **72 hours of normal field operation**, with intermittent transmission; not 72 hours continuous transmit. The exact workload profile must be modeled and later measured.
- Display: 2.8-inch touchscreen target.
- LoRa: US 902–928 MHz operating plan.
- USB-C PD: retain up to 60 W external input capability as a target. This is not the battery charge rate.
- Architecture constraint: exactly one integrated PCB; no daughterboards or plug-in radio modules without explicit user approval.
- The engineering/component selection work is delegated to the project assistant; request user input only where a decision materially changes the architecture.

## 11. Preliminary silicon shortlist and architecture decision

This is a shortlist for schematic entry, not a final approved BOM. Exact orderable suffixes, package, lifecycle, supply availability, reference layouts, thermal characteristics and footprint land patterns must be verified before placement.

| Function | Preliminary candidate | Why it is on the shortlist | Remaining verification |
|---|---|---|---|
| Wideband SDR RFIC | Analog Devices AD9361 | Official product documentation specifies 70 MHz–6 GHz tuning and includes reference designs, HDL and Linux/no-OS drivers. | Confirm exact RF bands, front-end filters/switches, clocking, LVDS routing, calibration, package/footprint, thermal and current sourcing. |
| SDR digital baseband / main compute candidate | AMD/Xilinx Zynq-7000 family; evaluate XC7Z020 first and XC7Z035 as higher-headroom alternative | Combines dual ARM Cortex-A9 processing system with programmable logic. ADI documents AD9361 HDL interfaces and DMA paths implemented in FPGA logic, making this a technically aligned architecture for a one-board SDR. | Benchmark Linux UI, map rendering and SDR processing; determine LUT/BRAM/DSP/DDR needs; confirm boot/security/update chain, DDR routing, power and thermal budget. Select exact part only after benchmark and lifecycle/supply check. |
| LoRa transceiver | Semtech SX1262 | Official Semtech specification covers 150–960 MHz, supporting the planned US 902–928 MHz region; integrated PA capability up to +22 dBm. | RF matching/filtering, antenna isolation, regulatory configuration, conducted/radiated output and coexistence test. |
| USB-C PD sink/controller | TI TPS26750 as a candidate for the 60 W input path | TI documentation describes sink capability across 5–21 V and 3 A/5 A power paths, covering a 60 W class input when paired with a suitable source/cable and system power path. | Validate exact sink configuration, firmware/configuration, connector protection, cable/current negotiation, thermal design and interaction with battery charger/power-path controller. It is not itself the complete battery charger. |

### Architecture recommendation at this stage

Use an **ARM + FPGA SoC directly on the single PCB** as the leading architecture to investigate. The FPGA fabric handles the AD9361 high-rate LVDS sample interface, deterministic timing and DMA; the ARM side runs embedded Linux, user interface, navigation and higher-level radio services. The AD9361 and SX1262 remain separate RF silicon on the same board. This avoids an off-board SDR/FPGA daughtercard and aligns with the one-integrated-PCB requirement.

The XC7Z020 is the lower-complexity starting point for a prototype evaluation; XC7Z035 is the higher-resource fallback if the required FPGA processing, Linux workload or interfaces exceed the smaller device. Neither is selected for production yet. The ADI ADRV9361-Z7035 reference platform demonstrates an AD9361 paired with a Zynq-7035 and provides a useful architectural precedent, but OUTPOST must implement the chips on its own single PCB rather than use that module as a daughterboard.

### Key references

- AD9361 product page, datasheet, HDL and Linux/no-OS resources: https://www.analog.com/en/products/ad9361.html
- ADI FPGA/HDL reference note for AD9361 and Zynq data paths: https://www.analog.com/media/en/reference-design-documentation/reference-designs/CN0412.pdf
- AMD Zynq-7000 family selection guide: https://www.amd.com/content/dam/xilinx/support/documents/selection-guides/zynq-7000-product-selection-guide.pdf
- Semtech SX1262 specifications and current datasheet: https://www.semtech.com/products/wireless-rf/lora-connect/sx1262
- TI TPS26750 USB-C PD controller datasheet: https://www.ti.com/lit/ds/symlink/tps26750.pdf

## 13. Main compute selection decision — 2026-11-27

**Selected as the Rev B lead design: AMD/Xilinx Zynq-7035 (XC7Z035), subject to package, supply, power and thermal verification.**

Reason: the XC7Z035 provides substantially more programmable-logic capacity than the XC7Z020 and has a directly relevant ADI AD9361 reference-platform precedent (ADRV9361-Z7035). The additional FPGA headroom is valuable for the AD9361 high-rate interface, digital downconversion/filtering, DMA and future signal-processing functions.

Trade-off: the XC7Z035 requires a larger package (FBG676/FFG676 or FFG900 options, depending on exact variant) than the compact XC7Z020 CLG400/CLG484 options. It may increase PCB area, routing complexity, power and thermal load. The 27 × 27 mm FBG676/FFG676 package or 31 × 31 mm FFG900 package must be checked against the actual enclosure and RF partitioning before final commitment.

**Do not treat this as an orderable MPN yet.** Exact speed grade, temperature grade, package suffix, silicon revision, lifecycle, distributor availability, DDR interface, boot configuration, power rails, thermal dissipation and secure-boot/update implementation remain to be verified. If the XC7Z035 cannot meet the handheld power/thermal/mechanical budget, reopen the architecture comparison rather than silently substituting a smaller part.

## 12. Next engineering gates

1. Obtain and compare the Zynq-7020 and Zynq-7035 package-specific pinout, power, DDR and boot requirements; estimate board area and thermal load.
2. Select the exact AD9361 interface topology, reference clock and RF front-end partition; add a distinct HF receiver path for 100 kHz–70 MHz.
3. Define US amateur transmit band coverage and select a transceiver/PA/filter chain capable of the 15 W target only on supported bands.
4. Define field-use power profile and model 72-hour battery capacity with measured or vendor-supported subsystem currents and realistic reserve.
5. Select the complete battery charger/power-path architecture separately from the 60 W USB-C PD sink controller.
6. Select display, touch controller, GNSS, audio codec/amplifier, storage, controls and antennas using exact datasheets and mechanical drawings.
7. Only then create the detailed KiCad schematic and verified footprint library.


## 14. Zynq-7035 supporting-circuit architecture — 2026-11-27

A detailed schematic-entry architecture has been added at [REV-B-ZYNQ7035-SUPPORT-CIRCUIT-ARCHITECTURE.md](REV-B-ZYNQ7035-SUPPORT-CIRCUIT-ARCHITECTURE.md). It defines the supporting blocks for the XC7Z035: DDR3L, QSPI boot flash, multi-rail power and sequencing, clocks/resets, JTAG, USB-C data/PD separation, firmware recovery strategy, and AD9361 LVDS/control interfaces.

Key implementation decisions and cautions:
- DDR3L baseline is two x16 devices forming a 32-bit PS DDR interface; 1 GB is a reference-platform precedent, not a final capacity decision.
- QSPI NOR is the proposed primary boot medium; exact density, partitioning and secure-update behavior remain to be proven.
- Power rails and sequencing must be derived from the exact XC7Z035 package and AMD power estimator; do not use generic guessed rail values.
- USB-C 60 W PD input and USB data/update are separate paths. A PD controller is not a battery charger or a firmware flasher.
- Zynq-7000 USB browser-update behavior must be prototyped. Do not assume a newer-SoC USB DFU boot flow; retain JTAG service access and evaluate a USB service MCU for robust recovery.
- AD9361 LVDS, clocking and RF supply partition must follow the Analog Devices reference design; HF receive below 70 MHz remains a separate required path.

The XC7Z035 remains the lead compute candidate, conditional on exact package fit, availability/lifecycle, power, thermal and enclosure checks. This architecture note is not a completed schematic or verified BOM. Manufacturing status remains NOT READY TO ORDER.


## 15. Compute memory and boot evaluation — 2026-11-27

Added [REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md](REV-B-COMPUTE-MEMORY-BOOT-EVALUATION.md). AMD documentation confirms XC7Z035 package families include FBG676, FFG676 and FFG900. FBG676/FFG676 are the first packages to evaluate; exact suffix and package selection remain open pending pin allocation, footprint, lifecycle, supply and enclosure fit.

Analog Devices' ADRV9361-Z7035 reference design uses two Micron MT41K256M16HA-125 DDR3L devices for a 32-bit, 1 GB interface at up to 1,066 MT/s, and 256-Mbit QSPI. These are reference candidates only: verify current lifecycle/stock, exact ordering codes, memory timing, QSPI image capacity and secure-boot/update support before approving any MPN.

The reference module is 100 × 62 mm, which is a material mechanical warning for OUTPOST. The reference architecture does not prove that the design fits the handheld internal envelope or meets the 72-hour power target.

No exact memory/flash MPNs approved; no complete KiCad schematic or manufacturing files released. Manufacturing remains NOT READY TO ORDER.


## 16. Superseding compute and transmit decisions — 2026-11-27

This section supersedes the earlier Section 14 statement that XC7Z035 was the selected lead compute design. Following review of AMD UG585 low-power guidance, the current primary compute candidate is **XC7Z020 in CLG400**, with XC7Z035 retained only as a fallback if an actual AD9361 HDL build, resource report and timing analysis prove the 7Z020 insufficient. No production SoC MPN is approved.

The current transmit output target is **15 W maximum**, with lower 5 W and 10 W modes where supported. Older references to 20 W in prior planning text are superseded.

The down-select and power feasibility rationale, energy thresholds and mandatory power-state architecture are recorded in [REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md](REV-B-COMPUTE-DOWNSELECT-AND-POWER-FEASIBILITY.md).

Do not capture the final compute schematic until the exact package pinout, AD9361 HDL resource/timing report, AMD XPE estimate, DDR compatibility and physical board fit are checked.
