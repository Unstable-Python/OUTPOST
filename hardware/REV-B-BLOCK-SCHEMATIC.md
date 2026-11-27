# OUTPOST Rev B — System Schematic (Block-Level)

**Revision:** B1 architecture after RF/battery/safety down-select  
**Status:** Block-level design only. This is not an electrical schematic and is not for fabrication.  
**Authoritative companion:** [RF, battery and hardware safety circuit design](REV-B-RF-BATTERY-SAFETY-CIRCUIT-DESIGN.md).

## Selected functional architecture

```mermaid
flowchart LR
  subgraph RF_RX["Receive domains"]
    HFANT["HF antenna"] --> HFESD["HF surge / ESD / limiter"]
    HFESD --> HFPRE["HF switched preselector + attenuator"]
    HFPRE --> HFADC["AD9230 ADC candidate"]
    WBANT["Wideband RX antenna"] --> WBESD["Low-C RF ESD + limiter"]
    WBESD --> WBFILT["Switched RF filters + attenuator"]
    WBFILT --> AD9361["AD9361 RX candidate"]
    HFADC --> FPGA["Zynq PL capture / decimation"]
    AD9361 --> FPGA
  end

  subgraph TX["Separate VHF/UHF transmit chain"]
    FM["BK4819 analog FM candidate"] --> LEVEL["Calibrated RF attenuation / level control"]
    LEVEL --> BAND["Break-before-make band selection"]
    BAND --> DRV2["PHA-13HLN+ 2 m driver / +8 V"]
    BAND --> DRVU["PHA-13HLN+ 70 cm driver / +8 V"]
    DRV2 --> PAGATE2["2 m RF mute + PA enable"]
    DRVU --> PAGATEU["UHF RF mute + PA enable"]
    PAGATE2 --> PA2["RA30H1317M1 2 m PA / 12.5 V"]
    PAGATEU --> PAU["RA30H3847M1 UHF PA / 12.5 V"]
    PA2 --> LPF2["144–148 MHz harmonic filter"]
    PAU --> LPFU["420–450 MHz harmonic filter"]
    LPF2 --> BANDSW["High-power band selector"]
    LPFU --> BANDSW
    BANDSW --> COUPLER["Forward / reflected detector"]
    COUPLER --> TRSW["Fail-safe high-power T/R switch"]
    TRSW --> TXANT["VHF/UHF antenna port"]
  end

  subgraph LORA["LoRa / GNSS"]
    SX["SX1262 candidate"] --> LORAANT["LoRa antenna / filter"]
    GNSS["GNSS receiver candidate"] --> GNSSANT["GNSS antenna / filter"]
  end

  subgraph COMPUTE["Compute and user interface"]
    ZYNQ["XC7Z020 CLG484 candidate + DDR"] --> UI["2.8 inch touchscreen"]
    ZYNQ --> CTRL["System control / watchdog"]
    ZYNQ --> AUDIO["Codec / mic / speaker"]
    ZYNQ <--> SX
    ZYNQ <--> GNSS
    FPGA --> ZYNQ
  end

  subgraph POWER["Battery and charging"]
    USB["USB-C connector + ESD"] --> PD["TPS26750 PD controller"]
    PD --> CHG["BQ25756 buck-boost charger"]
    CELL["Removable 4S2P pack"] --> BMS["BQ76952 BMS + FETs / shunt / fuse"]
    BMS --> SYSBUS["Protected battery/system bus"]
    CHG <--> SYSBUS
    SYSBUS --> RAILS["Low-noise rails + LM5176 12.5 V / 6 A PA buck-boost + 8 V driver rail + PA VGG bias"]
  end

  CTRL --> SAFE["Hardware safety AND-chain"]
  LOCK["Physical TX_LOCKOUT"] --> SAFE
  WATCH["External watchdog"] --> SAFE
  TEMP["PA thermal trip"] --> SAFE
  OCP["PA overcurrent / VSWR trip"] --> SAFE
  BMS --> SAFE
  SAFE --> PAGATE2
  SAFE --> PAGATEU
  SAFE --> PA2
  SAFE --> PAU
  SAFE --> BANDSW
  SAFE --> TRSW
  RAILS --> ZYNQ
  RAILS --> AD9361
  RAILS --> HFADC
  RAILS --> SX
  RAILS --> GNSS
  RAILS --> PA2
  RAILS --> PAU
  RAILS --> DRV2
  RAILS --> DRVU
```

## RF and power-domain rules

1. HF, wideband SDR, VHF/UHF TX, LoRa and GNSS are distinct RF domains. No PA output path may reach an SDR or LoRa input.
2. TX antenna switching defaults to receive when unpowered. Switching must be rated for the actual 15 W target, both bands, mismatch and duty cycle.
3. Physical TX_LOCKOUT, watchdog, thermal trip, PA overcurrent, VSWR trip, BMS fault and rail-good are hardwired into the PA enable and RF-drive mute chain. A CPU GPIO is not the safety interlock.
4. Boot, reset, brownout, watchdog timeout, update and recovery all force PA off.
5. The 12.5 V PA buck-boost and 8 V RF-driver rail are separate from low-noise SDR/FPGA rails. Their switching nodes and current returns must be isolated from sensitive RF.
6. USB-C VBUS is never connected directly to cells. TPS26750 negotiates/controls the input path; BQ25756 performs buck-boost charging; BQ76952 monitors/protects the 4S cell groups with external FETs and fuse.
7. The 4S2P battery is an evaluation target, not a field-approved pack. A qualified pack manufacturer must assemble and document it.
8. The Mitsubishi RA30H1317M1 and RA30H3847M1 are selected PA candidates for a controlled 15 W target; the BK4819 and two PHA-13HLN+ driver stages remain provisional pending vendor data and bench characterization. No output power or TX performance is claimed until the actual RF chain is tested.

## KiCad electrical sheet partition

- 00_System_Interconnect — named buses, domains, connectors and global safety signals.
- 01_USB_C_PD_Input — Type-C receptacle, ESD, PD controller, VBUS protection and USB data.
- 02_4S_Battery_BMS — cell-group sense connector, BQ76952, cell filters, external CHG/DSG FETs, shunt, balance, secondary protection, fuse and pack connector.
- 03_BuckBoost_Charger — BQ25756, four external switching FETs, inductor, sense elements, TS and input/output limits.
- 04_System_Power_Tree — protected system bus, low-noise rails, current monitors, sequencing, LM5176 12.5 V PA buck-boost, 8 V driver rail and PA VGG bias.
- 05_Zynq_Compute_DDR_Boot — XC7Z020 CLG484, DDR3L, QSPI, clocks, reset, JTAG and USB recovery.
- 06_HF_Receive — HF antenna protection, preselector, attenuation, gain/bypass, ADC driver, anti-alias filter and AD9230.
- 07_Wideband_Receive — antenna ESD/limiter, switched filter bank, attenuator/LNA bypass, AD9361 and clock.
- 08_VHF_UHF_FM_Transceiver — selected bare FM transceiver, audio/PTT, reference clock and RF output interface.
- 09_VHF_UHF_PA — two independent PHA-13HLN+ driver channels, calibrated RF level control, 8 V driver supply, 12.5 V PA buck-boost, Mitsubishi PA bias/drain, band switching, matching, filters, coupler, T/R and thermal/VSWR trips.
- 10_LoRa_GNSS — SX1262, RF matching/filter, GNSS receiver and independent antenna networks.
- 11_Audio_Display_Controls — codec, speaker amp, microphone, touchscreen, physical controls and lockout switch.
- 12_Safety_Supervisor — watchdog, power-good, thermal, overcurrent, VSWR, BMS fault, PTT qualification and hardwired PA gating.
- 13_Debug_Test_Manufacturing — test points, programming, current measurement, calibration and production test connectors.

## Inputs required before electrical capture can be called complete

- Beken-controlled confirmation of the BK4819 Rev.1.0 pin map, package drawing, reference layout/register resources and traceable supply; see the reviewed pin map and datasheet note.
- Physical bench measurements of Mitsubishi PA 15 W operating point, including VGG, current, efficiency, thermal and emissions data; datasheet curves are only planning estimates.
- Exact PHA-13HLN+ characterization, calibrated RF level control, LM5176 external power stage, separate band filters, high-power selector/T-R switch and coupler.
- Exact BQ76952 and BQ25756 variants plus external MOSFET, shunt, fuse, secondary protector and power-stage components.
- Exact Zynq, DDR, QSPI, clock, power and package pin mapping.
- RF port/antenna plan, enclosure internal CAD, display interface and PCB outline.

## Release rule

This block diagram and its companion circuit design document are the basis for KiCad capture. A BK4819 pin map and datasheet review now exist, and Mitsubishi typical-curve 15 W estimates are documented. They are not a completed electrical schematic, routed PCB or manufacturing package. Do not order from this file. Release requires native KiCad files, ERC/DRC, footprint verification, thermal/RF/mechanical review, Gerbers, drills, approved BOM, CPL, assembly drawings and bench evidence.
