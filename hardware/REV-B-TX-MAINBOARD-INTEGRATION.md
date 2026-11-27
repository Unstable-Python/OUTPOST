# OUTPOST Rev B — Main-Board TX Integration and Safety Netlist Plan

**Date:** 2026-11-27  
**Status:** logical integration defined for KiCad capture; not a native electrical schematic.

## 1. Transmit signal chain

The transmit chain is integrated as one logical subsystem on the main PCB, with physically partitioned RF/power zones:

BK4819 analog FM RF output → Beken reference output network (blocked on full datasheet) → low-power 2 m / 70 cm preselection → calibrated RF attenuation/level control → one selected PHA-13HLN+ driver (+8 V) → one selected Mitsubishi PA (12.5 V drain, controlled VGG) → that band's harmonic filter → high-power band selector → high-power T/R switch → shared antenna port.

The two driver/PA paths remain separate:
- 2 m: PHA-13HLN+ → RA30H1317M1-501 → 144–148 MHz output filter.
- 70 cm: PHA-13HLN+ → RA30H3847M1-501 → 420–450 MHz output filter.

No PA outputs are tied together. No PA output may connect to the BK4819, AD9361, HF ADC, LoRa, GNSS or any receive input. The band selector and T/R switch must be rated for the full RF power, frequency, mismatch and thermal duty cycle.

## 2. Proposed KiCad sheet and net names

### Sheet 08 — FM transceiver and low-level RF

| Net | Direction | Function |
|---|---|---|
| FM_RF_OUT | BK4819 → TX routing | Low-level analog FM RF; exact matching per Beken reference design |
| FM_TX_ENABLE | Safety supervisor → BK4819 | Hardware-qualified TX enable; default disabled |
| FM_AUDIO_IN | Audio codec → BK4819 | Modulated microphone/audio path |
| FM_PTT_REQ | Controls → supervisor | Request only; never directly powers PA |
| RF_LEVEL_SET | Supervisor/control → attenuator | Calibrated RF drive level; bounded in hardware |

### Sheet 09 — driver, PA, filters and switches

| Net | Direction | Function |
|---|---|---|
| TX_BAND_SEL | Hardware decoder → RF switch logic | 2 m / 70 cm selection; invalid encoding disables both |
| DRV_2M_EN | Safety logic → 2 m driver rail switch | Enables only 2 m PHA-13HLN+ |
| DRV_70CM_EN | Safety logic → UHF driver rail switch | Enables only 70 cm PHA-13HLN+ |
| PA_2M_EN | Safety logic → 2 m PA rail/bias gate | Enables 2 m PA drain and VGG sequence |
| PA_70CM_EN | Safety logic → UHF PA rail/bias gate | Enables UHF PA drain and VGG sequence |
| PA_VDD_12V5 | PA regulator → selected PA | Regulated 12.5 V drain supply, current monitored |
| DRV_VDD_8V | driver regulator → selected driver | Quiet +8 V driver rail, current monitored |
| PA_VGG_2M | bias controller → 2 m PA | Controlled gate/bias; default 0 V/off |
| PA_VGG_70CM | bias controller → UHF PA | Controlled gate/bias; default 0 V/off |
| RF_MUTE | Hardware safety logic → RF path | Removes driver excitation independently of software |
| PA_FWD_PWR | Directional coupler → supervisor | Forward RF detector signal |
| PA_REV_PWR | Directional coupler → supervisor | Reflected RF detector signal |
| PA_CURRENT | Current monitor → supervisor | PA drain current measurement and independent trip |
| PA_TEMP | Thermal sensor → supervisor | PA case/spreader overtemperature trip |
| ANT_TX_RX_SEL | Safety logic → high-power switch driver | TX or RX routing; unpowered state must be receive |

### Sheet 12 — hardware safety supervisor

Proposed hardwired permit equation:

TX_PERMIT = TX_REQUEST AND PHYSICAL_TX_UNLOCK AND WATCHDOG_OK AND SYSTEM_PGOOD AND BMS_OK AND UPDATE_MODE_INACTIVE AND BAND_VALID AND PA_TEMP_OK AND PA_CURRENT_OK AND VSWR_OK AND RX_ISOLATION_READY.

This is a logical definition, not a literal single logic gate. Implement as a fail-safe hardware chain with a default-low permit. Any missing signal, open wire, unpowered supervisor, invalid band code, reset, brownout or fault must force:
- RF_MUTE asserted;
- both driver enables low;
- both PA drain enables low;
- both VGG outputs at the documented off state;
- high-power T/R switch in receive state;
- band-selector outputs disabled during transitions.

The processor may request transmit and select a permitted band, but cannot bypass the physical lockout or any hardware fault.

## 3. Required sequencing

### Enter transmit
1. Confirm physical TX unlock, BMS, system power, watchdog, temperature and current-monitor status.
2. Confirm one valid band selection; all other band enables remain low.
3. Assert RF_MUTE and ensure both PAs are off.
4. Select the band output filter and band selector while no RF power is present.
5. Move T/R switch to the selected TX path only after PA-off is verified.
6. Enable the selected driver rail and PA drain/bias in the manufacturer-approved order.
7. Release RF_MUTE at a calibrated low drive level, then ramp to the verified 15 W operating point.
8. Continuously monitor PA current, forward/reflected power and temperature.

### Leave transmit or change bands
1. Assert RF_MUTE.
2. Reduce drive to zero and verify RF output decays.
3. Disable PA VGG and PA drain using the verified shutdown sequence.
4. Disable driver rail and verify current falls to the off threshold.
5. Return T/R path to receive.
6. Only then change band selector/filter state.

No RF switch is hot-switched. Hardware timeout forces all power and bias enables off if the expected sequence does not complete.

## 4. Required test points

Provide labeled test points or test connectors for:
- BK4819 RF output and driver input/output (through calibrated couplers/attenuators, not exposed high-power nodes).
- Each PA RF input and filtered output.
- PA_VDD_12V5, DRV_VDD_8V, each VGG, PA current-sense output and converter power-good.
- TX_PERMIT, RF_MUTE, each driver/PA enable, band decode, T/R state, watchdog and BMS fault.
- Forward/reflected detector analog outputs and thermal sensor outputs.

## 5. Capture blockers

This netlist plan is ready to guide hierarchical sheet capture, but the native schematic must not be marked complete until:
- Beken supplies the complete BK4819 datasheet, pinout, reference RF network, clock and supply requirements.
- Mini-Circuits confirms or bench data establishes PHA-13HLN+ exact-band gain, P1dB, stability and thermal performance.
- Mitsubishi PA 15 W VGG/drive/current/thermal behavior is measured.
- The high-power band selector and T/R switch are selected with their bias driver and fault behavior.
- The two harmonic filters are synthesized from measured PA output data and checked for insertion loss and harmonic rejection.
- The 12.5 V converter external power stage and independent current trips are calculated and tested.

Do not substitute this netlist plan for a KiCad schematic. Manufacturing remains **HOLD — NOT READY TO ORDER**.
