# OUTPOST Rev B — 12.5 V PA Supply Preliminary Design

**Date:** 2026-11-27  
**Status:** controller candidate selected; power-stage sizing is provisional pending measured PA operating point.

## 1. Electrical requirement

The 2 m and 70 cm Mitsubishi modules use a 12.5 V drain supply in their published 30 W test conditions. OUTPOST targets a controlled 15 W RF output, but neither module's efficiency/current is specified at that exact output level. The converter must therefore be sized with a bounded engineering envelope and then finalized from bench measurements.

Battery input is a 4S pack:
- Normal operating range: approximately 12.0–16.8 V at the pack terminals for this design baseline.
- Output: regulated 12.5 V PA drain rail.
- One PA module active at a time.
- PA rail is isolated from low-noise SDR/FPGA rails and is hardware-disabled by default.

## 2. First-pass load envelope

For 15 W RF output, the required PA DC power depends on actual efficiency at the 15 W operating point:

| Assumed PA efficiency | PA DC input power | Current at 12.5 V |
|---:|---:|---:|
| Published-curve estimate, 2 m (~48%) | ~31.3 W | ~2.5 A |
| Published-curve estimate, UHF (~40%) | ~37.5 W | ~3.0 A |
| Conservative sizing case (30%) | 50.0 W | 4.00 A |
| Conservative sizing case (25%) | 60.0 W | 4.80 A |

These are scenarios, not measured Mitsubishi performance at 15 W. The datasheets also provide typical gate-voltage/current curves near the 15 W operating point. The 435 MHz UHF curve indicates about 15 W at VGG≈3.0 V and IDD≈3.0 A. The 2 m 155 MHz curve, nearest the 144–148 MHz band, indicates approximately 15 W at VGG≈4.0 V and IDD≈2.2–2.5 A. These are chart-read typical values at Tcase=25°C and Pin=50 mW, not guaranteed or bench-measured OUTPOST results. See REV-B-PA-15W-DATASHEET-OPERATING-POINTS.md.

**Provisional converter capacity: 12.5 V at 6 A (75 W).** This covers the 25% efficiency scenario with about 25% current headroom. At 90% conversion efficiency and 12.0 V battery input, 75 W output requires approximately 6.94 A from the pack. Design the input path, protection, connector and copper for at least an 8 A engineering envelope until actual efficiency and duty-cycle measurements permit refinement. The 6 A converter rating is capacity headroom, not the PA current-trip setting. The trip must be set from the measured safe operating envelope.

Do not set the PA operating current limit to 6 A simply because the converter can supply it. The hardware PA current trip must be set from the measured safe operating area of the selected PA module, wiring and thermal assembly.

## 3. Controller down-select

**Provisional controller: Texas Instruments LM5176**, synchronous four-switch buck-boost controller.

- TI product page: https://www.ti.com/product/LM5176
- Datasheet: https://www.ti.com/lit/ds/symlink/lm5176.pdf
- TI LM5176EVM-HP: 6–36 V input, regulated 12 V output up to 12 A; useful topology reference, not a drop-in OUTPOST design.

The LM5176 supports 4.2–55 V input, 0.8–55 V output, four-switch buck-boost conversion, external MOSFETs, cycle-by-cycle current limiting, programmable UVLO/soft start, output overvoltage protection, power-good, thermal shutdown and optional spread spectrum. Its input range covers the 4S pack and it can regulate 12.5 V both above and below battery voltage.

**The LM5176 is a controller, not a complete 75 W converter.** The external MOSFETs, inductor, shunt/current-limit network, input/output capacitors, gate-drive bypassing, thermal design and PCB power stage remain to be calculated. No FET or inductor MPN is frozen.

## 4. Required power-stage architecture

Pack+ (BMS protected) → input fuse / reverse-current and transient protection → input bulk + local ceramics → LM5176 four-switch buck-boost stage → output bulk + local ceramics → hardware current monitor / PA eFuse or disconnect → selected Mitsubishi PA drain pin.

Requirements:
- Regulate to 12.5 V across the full 4S operating range.
- Provide a hardware PA_EN input with a default-off pull state.
- Use soft start and controlled discharge/pre-discharge so PA drain does not rise unexpectedly.
- Include cycle-by-cycle switch-current protection, output overvoltage protection, input UVLO, thermal shutdown and an independent PA current trip.
- Monitor PA rail voltage and current with hardware fault outputs to the safety supervisor.
- Only the selected PA branch may receive drain power; independent hardware decode prevents simultaneous 2 m and UHF PA enable.
- Place the converter away from the receiver RF front ends. Use a shield/partition if needed, minimize hot-loop area, control return currents and validate conducted/radiated emissions and receiver desense.
- Use a separate, quiet +8 V driver rail for the selected PHA-13HLN+ device (about 234 mA typical at 8 V), and a separately controlled VGG/bias rail for the Mitsubishi PA. Do not derive either rail from a GPIO or let a processor directly override hardware inhibit.

## 5. What can be fixed now versus what cannot

**Fixed architecture**
- 4S battery input.
- 12.5 V regulated PA drain rail.
- One PA active at a time.
- LM5176 controller candidate.
- Provisional 75 W / 6 A output capability and 8 A input-path engineering envelope.
- Hardware current, voltage, thermal, enable and fault interlocks.

**Not yet calculable or released**
- MOSFET MPNs and count/parallel arrangement.
- Inductor value, saturation current and core loss.
- Switching frequency and compensation.
- Current-sense shunt and trip thresholds.
- Input/output capacitor MPNs and voltage/ripple ratings.
- Fuse, reverse-blocking and transient-protection MPNs.
- Copper weight, thermal vias, heatsink and shield geometry.
- Actual 15 W PA efficiency/current and permitted duty cycle.

These depend on switching frequency, ripple target, actual load transients, PA module current waveforms, thermal limits and board geometry. Do not guess them into the BOM.

## 6. Bench validation gates

1. Validate the LM5176 stage first on a programmable electronic load across 12.0–16.8 V input and 0–6 A output.
2. Measure line/load regulation, efficiency, ripple, startup/overshoot, shutdown, short-circuit, current-limit and thermal rise.
3. Test conducted/radiated switching noise and receiver desense with SDR/HF/LoRa front ends powered and tuned.
4. Connect one PA at a time to a 50-ohm dummy load; ramp from low RF drive and verify rail droop, current, VGG behavior and temperature.
5. Establish actual PA efficiency/current at 15 W across 144/146/148 and 420/435/450 MHz.
6. Set independent hardware current/thermal trips below the verified module, connector and PCB limits; inject faults and verify RF drive and drain power both shut down.
7. Repeat at low battery voltage and worst-case enclosure ambient/duty cycle.

**Release state:** provisional controller and 75 W capacity, now supported by a datasheet-curve planning point plus conservative headroom. The actual 15 W current, thermal rise and emissions remain unmeasured. The converter schematic, external power components, layout and current-trip settings are not complete. Manufacturing remains **HOLD — NOT READY TO ORDER**.
