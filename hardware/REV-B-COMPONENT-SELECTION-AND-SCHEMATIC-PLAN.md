# OUTPOST Rev B — Component Selection and Schematic Entry Plan

**Status: engineering selection baseline; no schematic or fabrication files released.**
**Mechanical envelope:** 140 mm high × 65 mm wide × 35 mm maximum deep (external).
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

A 20 W RF output target is not a 20 W battery load. At an illustrative 40–60% PA efficiency, the PA alone would draw approximately 33–50 W DC while transmitting, before compute, SDR, display and conversion losses. The actual efficiency must come from the selected PA and operating frequency. This is a serious thermal and battery-current challenge in a 35 mm thick handheld enclosure.

The 60 W USB-C PD input target is a separate charging/input capability. It must not be interpreted as permission to charge a cell at 60 W; the battery chemistry, cell count, temperature, charger and protection limits determine the safe charge rate.

Before selecting a battery or PA, complete a power budget for receive, idle, scan, LoRa transmit, VHF/UHF transmit, simultaneous use, charging and fault conditions. Do not place battery cells adjacent to a PA or hot converter without a validated thermal barrier and temperature analysis.

## 5. Recommended engineering sequence

1. **[Complete]** Confirm the full 100 kHz–6 GHz receive requirement; retain a dedicated HF path below 70 MHz.
2. Freeze the supported amateur bands and whether 20 W is a peak target with a defined duty cycle or a continuous rating.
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

No Gerbers, drill files, complete KiCad schematic, routed PCB, BOM or CPL are present for this design. Creating placeholder outputs would risk a nonfunctional board and a wasted order. The 140 × 65 × 35 mm figures describe the outside enclosure envelope, not a PCB outline.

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
