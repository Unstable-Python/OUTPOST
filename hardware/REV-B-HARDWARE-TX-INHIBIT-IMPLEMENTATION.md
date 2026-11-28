# OUTPOST Rev B — Hardware TX Inhibit Implementation Record

**Status:** safety requirement and verification design complete; no native electrical
supervisor circuit, component MPN, threshold or PCB layout is approved.

**Release rule:** no transmit function may be installed or enabled until this interlock is
captured as independent hardwired logic, reviewed, bench-tested and mechanically isolated
from the main CPU.

## 1. Safety objectives

The transmit chain must default to receive-only and remain disabled on:

- power-off, reset or brownout;
- boot, recovery, firmware update or watchdog loss;
- physical TX lockout asserted or an open lockout control circuit;
- BMS fault or battery communications loss;
- PA overtemperature, overcurrent or supply faults;
- VSWR/reflected-power faults;
- invalid band or invalid band decode;
- PTT active without all permits valid;
- T/R switch, PA bias or PA drain enable state not confirmed.

The touchscreen, MCU, bootloader and USB update state cannot bypass the physical interlock.

## 2. Permitted transmit equation

```text
TX_PERMIT =
  PTT_REQUEST
  AND TX_LOCKOUT_OPEN
  AND WATCHDOG_OK
  AND SYSTEM_PGOOD
  AND BMS_OK
  AND UPDATE_MODE_INACTIVE
  AND ONE_VALID_BAND
  AND PA_TEMP_OK
  AND PA_CURRENT_OK
  AND VSWR_OK
  AND RX_TX_PATH_READY
```

This is a logical requirement, not a literal one-gate circuit. Implementation may use
independent comparators, supervisor logic, redundant gates or a safety controller, but all
states must resolve to a deasserted permit and deenergized PA.

The exact implementation components and threshold parts remain open because no safety
supervisor, comparator, watchdog, detector or PA switch MPN has been approved.

## 3. Fail-safe output state

When `TX_PERMIT` is deasserted, the hardware must independently assert or deassert all
affected control paths until measured pull-downs prove:

| Interface | Required fail-safe state |
|---|---|
| RF drive mute | Asserted/muted |
| Selected band low-level drive enable | Disabled |
| PA 2 m drain enable | Disabled |
| PA 70 cm drain enable | Disabled |
| PA 2 m VGG/bias | Disconnected or manufacturer-defined off state |
| PA 70 cm VGG/bias | Disconnected or manufacturer-defined off state |
| 8 V driver rail enable | Disabled |
| 12.5 V PA drain rail enable | Disabled |
| Band selector | Both bands disabled or valid receive state |
| High-power T/R switch | Receive state while unpowered |
| Physical receive-only indication | ON when permit is unavailable |

The fail-safe implementation must not rely on MCU firmware, stored configuration or
nonvolatile supervisor state.

## 4. Sequencing requirements

### Enter transmit

1. Verify lockout, watchdog, system good, BMS good, update inactive and exactly one band.
2. Assert RF mute and verify both PA drain and VGG states are off.
3. Select the filter/band hardware with no RF drive.
4. Move the high-power T/R switch to TX only after PA-off confirmation.
5. Enable the selected driver rail and PA drain/bias in the manufacturer's approved order.
6. Release RF mute at the calibrated low drive level.
7. Ramp only after current, temperature and forward/reflected power permits remain valid.

### Exit transmit or change bands

1. Assert RF mute.
2. Reduce RF drive to zero.
3. Disable VGG/bias and PA drain in the manufacturer's approved sequence.
4. Disable the selected driver rail.
5. Return the T/R switch to receive.
6. Change the band selector/filter only after RF and PA states are off.

No hot switching of RF devices is authorized.

## 5. Required test points

The electrical design shall expose test points or fixture connectors for:

- physical TX lockout output;
- PTT request;
- watchdog state;
- system power good;
- BMS and battery fault;
- update/recovery inhibit;
- band-valid decode;
- PA thermal trip;
- PA overcurrent trip;
- forward/reflected power trip;
- RF mute;
- both PA drain enables;
- both PA VGG/bias states;
- each driver rail enable;
- PA supply good;
- T/R switch state;
- final hardware `TX_PERMIT`.

## 6. Bench verification matrix

| Fault or condition | Required result | Evidence |
|---|---|---|
| Initial power-up/reset | RF mute, PA off, T/R RX | Oscilloscope/log |
| Brownout while transmitting | RF mute and PA supply off | Scope and current trace |
| Watchdog stopped | Immediate or bounded fail-safe PA shutdown | Timer and waveform |
| Physical lockout open/removed | No TX permit, no RF output | Controlled bench test |
| PTT asserted without permits | No RF output, no PA drain | Controlled bench test |
| BMS fault/communications loss | TX permit drops; charge and TX disabled | Current-limited simulator |
| Battery overvoltage/undervoltage | Hardware cutoffs according to selected cell limits | Cell simulator |
| PA overtemperature | Independent shutdown before unsafe temperature | Calibrated fixture |
| PA overcurrent | Independent shutdown and latch/reset behavior proven | Electronic load |
| VSWR/reflected power | RF mute and PA supply trip; repeated fault test | RF bench/dummy load |
| Firmware or MCU reset | PA stays off until explicit valid permit sequence | MCU reset test |
| USB update/recovery | TX permit inactive | Update-mode test |
| Invalid band decode | Both bands disabled | Logic/logic-scope test |
| PTT release | PA drain/bias off and RF mute before T/R RX transition | Sequenced trace |

Passing documentation or a software unit test is not substitute evidence for a hardwired
circuit bench test.

## 7. Remaining release blockers

- exact safety supervisor and watchdog MPNs;
- selected BMS and secondary-protection architecture;
- approved PA rail switch/eFuse and current trip;
- calibrated thermal and overcurrent thresholds;
- directional coupler/detector and VSWR threshold;
- selected T/R switch and fail-safe bias;
- exact PTT and lockout switch behavior;
- independent schematic, ERC and DRC;
- board placement and fault-injection test fixtures;
- measured RF and battery hardware validation.
