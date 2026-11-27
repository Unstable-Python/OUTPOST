# OUTPOST Rev B — System Schematic (Block-Level)

**Revision:** B0 planning schematic  
**Status:** Functional block diagram only; NOT an electrical schematic and NOT for fabrication.  
**Requirements:** one integrated PCB; sequential receive tuning across 100 kHz–6 GHz using separate HF and wideband paths; separate US amateur VHF/UHF transmit path (144–148 MHz and 420–450 MHz baseline); 15 W maximum target with 5/10 W lower modes; LoRa; GNSS; Linux-class compute; 2.8-inch display; removable battery; USB-C PD input target up to 60 W; hardware TX inhibit.

## Signal and power architecture

```mermaid
flowchart LR
  ANT_HF[HF antenna port] --> HF_PROTECT[HF protection and preselector]
  HF_PROTECT --> HF_RX[HF receiver path 100 kHz to <70 MHz]
  ANT_WB[Wideband RX antenna port] --> WB_PROTECT[RF limiter and switched filters]
  WB_PROTECT --> WB_RX[Wideband SDR path 70 MHz to 6 GHz]
  HF_RX --> RX_SELECT[Receive path selection and digitization]
  WB_RX --> RX_SELECT
  RX_SELECT --> SOC[Main compute and SDR processing]
  SOC --> UI[2.8 inch display and controls]
  SOC <--> GNSS[GNSS receiver]
  SOC <--> LORA[LoRa IC and RF network]
  SOC <--> AUDIO[Audio codec, mic and speaker]
  SOC <--> CTRL[System controller and hardware monitor]
  ANT_TX[VHF/UHF antenna port] <--> TX_FILTER[Transceiver, PA, harmonic filter and antenna switch]
  CTRL --> TX_GATE[Independent hardware TX inhibit]
  TX_GATE --> TX_FILTER
  USB[USB-C PD and USB data] --> POWER[PD sink, charger and power-path]
  BAT[Removable protected battery] <--> POWER
  POWER --> RAILS[Regulated power rails]
  RAILS --> SOC
  RAILS --> RX_SELECT
  RAILS --> LORA
  RAILS --> GNSS
  RAILS --> AUDIO
  RAILS --> TX_FILTER
```

## Critical electrical boundaries

1. The HF receive path and higher-frequency SDR path are separate RF sections on the same PCB. Their exact topology and shared digitization strategy remain undecided.
2. The VHF/UHF transmitter is a separate RF chain. Its PA output must never be routed into an SDR receiver input.
3. RF switches, filters, limiters, matching networks, shield cans, grounding and antenna switching must be selected from actual vendor reference designs and verified by RF review.
4. The hardware transmit inhibit must default to disabled and physically interrupt the transmitter's enable/PTT path. Application software cannot override it.
5. The battery and PD charger feed a designed power tree. USB-C input power is not connected directly to battery cells.
6. The 15 W RF output target requires a defined duty cycle and measured thermal design; do not treat it as a validated continuous rating. US 420–430 MHz operation has additional geographic restrictions; the firmware must fail closed when current regulatory-region data is unavailable or stale.

## Electrical sheets to create in KiCad

- 00_System_Interconnect
- 01_USB_C_PD_and_Battery
- 02_Power_Tree_and_Monitoring
- 03_Compute_and_Boot
- 04_HF_Receive
- 05_Wideband_SDR_Receive
- 06_VHF_UHF_Transceiver_and_PA
- 07_LoRa
- 08_GNSS
- 09_Audio
- 10_Display_Controls_and_Interlocks
- 11_Debug_Test_and_Manufacturing

## Unresolved before detailed schematic capture

- Exact receive architecture and HF receiver IC / ADC path.
- Exact wideband SDR IC, clocking, digital interface and supported instantaneous bandwidth.
- Exact VHF/UHF transceiver, PA, supported bands, output power and duty cycle.
- Compute SoC, memory, storage, boot and thermal requirements.
- Battery cell configuration, maximum discharge current, charger and protection.
- USB-C PD controller and USB data interface.
- GNSS, LoRa, display/touch, audio and control components.
- Enclosure internal dimensions, actual PCB outline, mounting holes, connector positions and component height limits.

**Release rule:** This block diagram is useful for architecture review only. Do not generate or order Gerbers, drills, assembly BOM or CPL from it.


## Requirements freeze update

See [REV-B-REQUIREMENTS-FREEZE.md](REV-B-REQUIREMENTS-FREEZE.md). The 100 kHz–6 GHz receive goal is sequential tuning, not simultaneous full-span digitization. The first US transmit baseline is 144–148 MHz and 420–450 MHz, with 15 W maximum target and 5/10 W lower modes. Regulatory, thermal, RF and mechanical verification remain open.
