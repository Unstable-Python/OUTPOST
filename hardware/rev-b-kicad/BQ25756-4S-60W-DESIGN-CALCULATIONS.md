# OUTPOST Rev B — BQ25756 4S / 60 W charger first-pass calculation audit
Date: 2026-11-27
Status: EQUATION AUDIT ONLY — NOT A VALIDATED POWER-STAGE DESIGN

## Source and operating target
Use current TI BQ25756 datasheet SLUSEN5A, Rev A, revised August 2026:
https://www.ti.com/lit/ds/symlink/bq25756.pdf
TI product page: https://www.ti.com/product/BQ25756
TI PMP41062 reference schematic: https://www.ti.com/lit/df/tidmbt8/tidmbt8.pdf

Provisional source contract: USB-C PD 20 V / 3 A (60 W maximum).
Provisional pack: 4S conventional Li-ion polymer, 14.8 V nominal, 16.8 V CV maximum.
Provisional pack charge ceiling: approximately 2 A, subject to final cell supplier charge limits.
Do not assume 60 W goes into the cells; the system load shares the input power and charger DPM reduces charge current when needed.

## Hardware charge-current limit (ICHG pin)
TI specifies a 5 mΩ battery current-sense resistor when using the ICHG-pin hardware limit. Equation:
I_CHG_MAX = K_ICHG / R_ICHG
The datasheet's worked example establishes K_ICHG = 50 A·kΩ for this 5 mΩ battery-sense setup.

Existing candidate R_ICHG = 26.1 kΩ:
I_CHG_MAX = 50 / 26.1 = 1.916 A nominal.
Therefore the prior project note calling this 1.99 A using 52 A·kΩ was incorrect. Corrected nominal limit is approximately 1.92 A, before resistor tolerance and IC variation. This is a conservative first-pass ceiling near the 2 A RFQ target, not a cell-approved charge current.

## Hardware input-current limit (ILIM_HIZ pin)
TI specifies K_ILIM = 50 A·kΩ when R_AC_SNS = 2 mΩ. If the input shunt differs, K_ILIM scales inversely with the shunt:
K_ILIM = 50 × (2 mΩ / R_AC_SNS) A·kΩ.
For the existing candidate R_AC_SNS = 2 mΩ and R_ILIM_HIZ = 21.0 kΩ:
I_AC_MAX = 50 / 21.0 = 2.381 A nominal.
Therefore the earlier project note calling this 2.48 A using 52 A·kΩ was incorrect. Corrected nominal input limit is approximately 2.38 A.
At 20 V this caps input power at about 47.6 W, not 60 W. That is acceptable as a conservative initial limit but does not use the full 60 W PD contract.
For a nominal 3.0 A hardware input limit with a 2 mΩ input shunt, the mathematical target resistor is 16.67 kΩ. A nearby standard value must be selected only after tolerance, minimum/maximum K_ILIM and system transient analysis. Do not change to 16.7 kΩ yet.

## ACUV / ACOV candidate divider check
The three-resistor candidate R_AC1=1.00 MΩ, R_AC2=6.98 kΩ, R_AC3=58.3 kΩ gives approximate nominal thresholds using TI references VREF_ACUV=1.1 V and VREF_ACOV=1.2 V:
- ACUV target = 1.1 × (R1+R2+R3)/(R2+R3) ≈ 17.95 V.
- ACOV target = 1.2 × (R1+R2+R3)/R3 ≈ 21.93 V.
These are nominal calculations only. Confirm thresholds over resistor tolerance, IC reference tolerance, startup behavior and the intended PD contract. The 20 V input is inside this window.

## FB battery-voltage divider
Existing candidate R_TOP=249 kΩ and R_BOTTOM=25.1 kΩ is close to a 16.8 V setting with the default 1.536 V feedback reference, before accounting for R_FBG and exact TI application details. Recalculate from current Rev A equation and actual component tolerances before schematic release. Do not rely on rounded values.

## Power-sharing implications
- 20 V × 3 A is the adapter input ceiling, not a battery charge-current guarantee.
- The charger must reduce battery current when the radio system consumes input power or when input DPM/thermal limits are reached.
- At 2 A pack charge current and 16.8 V, battery charge power is 33.6 W. Converter losses increase required input power; radio system load further reduces available charging power.
- Define a no-TX-while-charging policy unless the power/thermal design explicitly supports simultaneous operation. This avoids assuming a 60 W adapter can simultaneously sustain TX, system load and full battery charge.
- The battery thermistor and BMS fault chain must independently inhibit charging; missing/open/shorted/out-of-range sensor must fail safe.

## Not yet designed or approved
Exact four-switch MOSFET selection, inductor value/current/saturation, switching frequency, compensation, snubbers, AC/BAT capacitors and derating, layout, thermal path, PD PDO configuration, VBUS protection, reverse blocking, USB connector current/thermal, system power path, I2C configuration and firmware recovery. PMP41062 is a 100 W reference design and must not be copied as a drop-in 4S/60 W implementation.

Decision: retain BQ25756 as a candidate. Correct the two resistor arithmetic errors. Do not release a charger schematic or PCB until the full 4S design is calculated, reviewed and bench-tested.

[executed on device: Brendan (9bb7004c-aaa4-4c75-9b77-66a9e5f30e5b)]