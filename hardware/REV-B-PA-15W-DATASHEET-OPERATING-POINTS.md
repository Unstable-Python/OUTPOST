# OUTPOST Rev B — Mitsubishi PA 15 W Datasheet Operating-Point Review

**Review date:** 2026-11-27  
**Status:** typical-curve estimates extracted; no physical bench measurements performed.

## 1. Important correction

The prior 12.5 V supply note used broad assumed efficiency scenarios because the 15 W point had not been read from the manufacturer curves. The Mitsubishi datasheets do include typical output-power/drain-current versus gate-voltage curves at 12.5 V and 50 mW input. These curves support better first-pass estimates, but they are typical values at Tcase=25°C, not guaranteed limits or OUTPOST measurements.

## 2. 2 m — RA30H1317M1-501

Manufacturer datasheet: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h1317m1.pdf

The datasheet includes curves at 135, 155 and 175 MHz with VDD=12.5 V and Pin=50 mW. The 155 MHz curve is the nearest available published curve to the 144–148 MHz operating band. Reading the plotted curves gives a first-pass 15 W operating point around VGG≈4.0 V and IDD≈2.2–2.5 A. This is an approximate chart read, not a guaranteed value at 146 MHz. Use 2.5 A as the provisional nominal planning point and validate all three target frequencies.

At 12.5 V and 2.5 A:
- PA drain input: 31.25 W
- RF output target: 15 W
- Implied drain-to-RF efficiency: approximately 48%
- Approximate PA heat: 16.25 W, excluding driver and converter losses.

## 3. 70 cm — RA30H3847M1-501

Manufacturer datasheet: https://www.mitsubishielectric.com/semiconductors/hf/products/datasheet/ra30h3847m1.pdf

The 435 MHz typical curve at VDD=12.5 V and Pin=50 mW shows approximately 15 W output and 3.0 A drain current at VGG≈3.0 V.

At 12.5 V and 3.0 A:
- PA drain input: 37.5 W
- RF output target: 15 W
- Implied drain-to-RF efficiency: approximately 40%
- Approximate PA heat: 22.5 W, excluding driver and converter losses.

The same datasheet lists the 30 W rated point at VDD=12.5 V, VGG=5 V and Pin=50 mW, with minimum total efficiency 42%. Do not apply that minimum efficiency specification to the 15 W point.

## 4. First-pass rail sizing update

Use the higher 70 cm chart point as the initial single-PA load case:
- PA drain rail: 12.5 V regulated.
- Typical chart-based 15 W current: approximately 3.0 A UHF; approximately 2.5 A 2 m.
- Add design headroom for part variation, temperature, converter transients and uncertainty.
- Retain the LM5176 12.5 V / 6 A (75 W) converter capability as a conservative capacity envelope. Do not set the PA current trip to 6 A. Set independent current trip only after bench characterization and verified module/wiring/connector thermal limits.
- At 12.0 V battery input, 75 W output and 90% converter efficiency imply about 6.94 A battery current; retain the 8 A input-path engineering envelope until the converter is measured.
- Driver PHA-13HLN+ is a separate +8 V load, about 1.9 W typical at 234 mA. Include it in total battery/power-tree calculations, not in the 12.5 V PA drain-current estimate.

## 5. RF drive implication

The Mitsubishi curves are specified with 50 mW RF input (+17 dBm). BK4819 output is programmable up to +7 dBm. The selected PHA-13HLN+ has substantially more gain than the 10 dB nominal gap; therefore a calibrated attenuator/level-control network is mandatory. Do not set its final attenuation from typical gain alone. Measure BK4819 output and driver gain at each target channel, then set the PA input level while monitoring output and drain current.

The 50 mW input used in the Mitsubishi curves is a characterization condition, not proof that every 15 W operating point requires exactly 50 mW. VGG control and RF drive must be swept safely to establish the actual transfer curve.

## 6. Required bench work before release

For each module, test 144, 146, 148 MHz or 420, 435, 450 MHz with a rated 50-ohm load:
- Sweep VGG from the documented off state upward in controlled increments, with RF drive muted during bias changes.
- At each point record Pin, Pout, VDD, IDD, VGG, case/spreader temperature and harmonics/spurs.
- Establish repeatable 5 W, 10 W and 15 W points, then repeat at low and full battery input and worst-case thermal conditions.
- Confirm the manufacturer-approved bias sequencing and thermal interface.
- Derive the independent PA current and temperature trips from the measured safe operating envelope.

**No physical bench results exist yet.** The values above are manufacturer typical-curve estimates for sizing and planning only. Manufacturing remains HOLD.
