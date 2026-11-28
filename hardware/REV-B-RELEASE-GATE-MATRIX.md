# OUTPOST Rev B — Release Gate Matrix

**Status:** controlled engineering index. This matrix closes documentation ambiguity only;
it does not authorize fabrication, procurement or field use.

## 1. Gate states

| State | Meaning |
|---|---|
| FROZEN | Repository requirement is explicit and supported by a reviewed source |
| CANDIDATE | Component or topology is under investigation, not production-selected |
| EVIDENCE REQUIRED | The value or result must come from measurement or a controlled vendor document |
| VALIDATED | An independent reviewer has verified the evidence and release artifact |

## 2. Requirements and architecture

| Gate | State | Current disposition | Required evidence to close |
|---|---|---|---|
| Receive architecture | FROZEN | Sequential HF and wideband receive on one integrated PCB | Exact band-front-end performance and measured blocker/sensitivity data |
| US VHF/UHF bands | FROZEN | 144–148 and 420–450 MHz, subject to geography and operator privileges | Firmware region data and legal/band-plan review |
| Transmit power | CANDIDATE | 15 W maximum target; 5 W/10 W lower modes desired | Controlled 15 W target-band bench measurements and emissions evidence |
| Per-band duty cycle | EVIDENCE REQUIRED | No thermal or RF duty-cycle limit is frozen | Measured PA thermal profile and approved operating profile |
| Spectral/harmonic limits | EVIDENCE REQUIRED | Part 97 and device requirements must be applied with measured data | Harmonic/spurious/occupied-bandwidth test report |
| Antenna mismatch | EVIDENCE REQUIRED | VSWR trip architecture is specified | Coupler calibration, mismatch fixture and PA safe shutdown evidence |
| Regional lockouts | EVIDENCE REQUIRED | Hardware/firmware must fail closed outside valid region/data | Source, update and test evidence for the region/rules implementation |
| Integrated PCB | FROZEN for selection | One rigid integrated main PCB; no radio/compute daughterboards | Placement/thermal/RF feasibility review and routed-layout evidence |

## 3. RF and receiver gates

| Gate | State | Required evidence |
|---|---|---|
| AD9361 support | CANDIDATE | Controlled datasheet/reference, selected clocks/filters/matching, footprints and measured RF performance |
| 100 kHz–70 MHz HF | CANDIDATE | Exact ADC/AFE, anti-alias/filter, overload, noise, clock and FPGA capture evidence |
| BK4819 transceiver | CANDIDATE | Controlled datasheet/pinout, matching, supply, exact-frequency output and traceable availability |
| VHF/UHF PA | CANDIDATE | Mitsubishi part suffix, 15 W VGG/drive/current/efficiency/thermal/emissions bench result |
| RF driver | CANDIDATE | PHA-13HLN+ exact-frequency gain/P1dB and controlled layout |
| Filters/switches/coupler | CANDIDATE | S-parameter, mismatch, isolation, power and thermal data |
| SX1262 LoRa | CANDIDATE | Exact matching/filter/TCXO/antenna and coexistence test |
| GNSS | CANDIDATE | Exact variant, antenna/LNA/filter and isolation test |
| RF isolation plan | EVIDENCE REQUIRED | Routed placement/return-path and measured TX-to-RX isolation |

## 4. Compute and memory gates

| Gate | State | Required evidence |
|---|---|---|
| XC7Z020/CLG484 | CANDIDATE | Exact orderable MPN, pinout, HDL utilization, timing closure and package fit |
| XPE power | EVIDENCE REQUIRED | Actual clocks, IO, resource utilization and worst-case power configuration |
| DDR3L | CANDIDATE | Exact MPN, timing, package, routing constraints, lifecycle and procurement |
| Boot and recovery | CANDIDATE | Exact QSPI/eMMC capacity, signed A/B layout, JTAG/USB and recovery test |

## 5. Battery, power and safety gates

| Gate | State | Required evidence |
|---|---|---|
| Battery chemistry/format | CANDIDATE | Controlled pouch-cell datasheet, qualified pack drawing and safety documentation |
| 72-hour energy target | EVIDENCE REQUIRED | Representative measured duty cycle and measured battery-side energy with aging margin |
| BMS | CANDIDATE | Exact BQ76942 or BQ76952 reduced-cell topology and independent review |
| Secondary protection/fuse | CANDIDATE | Controlled threshold, interrupt rating, FET/SOA and fuse/thermal evidence |
| USB-C PD | CANDIDATE | TPS26750 or replacement configuration and 20 V/3 A sink evidence |
| Charger | CANDIDATE | BQ25756 or replacement power stage, passives, thermal/transient and bench evidence |
| 12.5 V PA supply | CANDIDATE | LM5176 complete power stage, measured PA current and converter protection |
| TX hardware inhibit | CANDIDATE | Native circuit, independent review and fault-injection bench evidence |
| Thermal limits | EVIDENCE REQUIRED | PCB/charger/PA/processor simultaneous thermal measurements |

## 6. Mechanical gates

| Gate | State | Required evidence |
|---|---|---|
| CAD planning envelope | FROZEN as a study | 180 × 100 × 65 mm; not a final enclosure or PCB dimension |
| Legacy envelope | HISTORY ONLY | 140 × 65 × 35 mm; no current fit claim |
| Display/control/FPC | EVIDENCE REQUIRED | Exact module, active area, stack, FPC and connector drawings |
| Battery pack | EVIDENCE REQUIRED | Qualified pack drawing, tabs, connector, restraint and swelling clearance |
| PCB outline | EVIDENCE REQUIRED | Actual cavity, boss, component-height and connector envelopes |
| Connector support | EVIDENCE REQUIRED | USB-C and antenna insertion loads, wrench clearance and strain support |
| Fit-check print | EVIDENCE REQUIRED | Printed assembly and measured control/battery/connector access |

## 7. Manufacturing and prototype gates

| Gate | State | Required evidence |
|---|---|---|
| Native KiCad design | CANDIDATE | Exact symbols/footprints/net classes/design notes and complete schematic |
| ERC | CANDIDATE | Independent complete-circuit ERC with no unexplained errors |
| PCB layout/DRC | CANDIDATE | Routed board, stack-up, impedance, high-speed/RF review and DRC |
| Footprint verification | CANDIDATE | Part-by-part manufacturer package/3D-model comparison |
| Manufacturing outputs | CANDIDATE | Gerbers, drills, fabrication drawing, BOM/CPL, assembly and revision hash |
| Quote validation | CANDIDATE | Real fabrication/assembly quote flow with substitutions resolved |
| Staged bring-up | CANDIDATE | Current-limited power, boot, JTAG, USB recovery and lockout evidence |
| Prototype performance | CANDIDATE | Measured battery, RF, LoRa, GNSS, audio, runtime and thermal evidence |

## 8. Release rule

The issue may be closed only when every row that can affect safety or manufacturing is
`VALIDATED`, every physical test is recorded, and the final independent review approves the
revision. Architecture documents, part candidates and a passing empty-circuit KiCad parser
check do not change a gate to `VALIDATED`.
