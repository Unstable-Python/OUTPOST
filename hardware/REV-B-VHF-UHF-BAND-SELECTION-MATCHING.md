# OUTPOST Rev B — VHF/UHF Band Selection and RF Interface Design

**Date:** 2026-11-27  
**Status:** architecture defined; component-level matching and switch selection remain open.

## 1. Electrical interface basis

The Mitsubishi RA30H1317M1 and RA30H3847M1 datasheets characterize their RF ports in 50-ohm systems (ZG = ZL = 50 ohms) and specify input VSWR up to 3:1 under the stated conditions. The Mini-Circuits PHA-13HLN+ is also a 50-ohm amplifier. Therefore the baseline interconnect is a controlled 50-ohm RF path—not an arbitrary LC impedance transformation.

Do not add a guessed L-network between the driver and PA. First obtain exact-frequency S-parameters or measure input return loss at 144/146/148 and 420/435/450 MHz. Add a matching network only if measured mismatch or gain ripple requires it, and calculate it from the measured complex impedance at the actual reference plane.

The BK4819 output network is still unknown because its full datasheet/reference circuit has not been obtained. Its output matching and filtering must follow Beken's reference design, not an assumed 50-ohm pin.

## 2. Separate low-level band selection

Keep the 2 m and 70 cm RF paths physically separate after the BK4819 output:
- Low-power band-selection logic selects only one channel.
- Each path has its own band preselector, calibrated RF level-control network and PHA-13HLN+ driver.
- Each driver feeds only its matching Mitsubishi PA.
- Hardware break-before-make sequencing disables both driver and PA supplies during a band change, verifies the selected band and only then permits the selected path.

The control truth table must make illegal combinations impossible: both drivers enabled, both PAs enabled, or a PA enabled while the RF route is unselected all resolve to TX disabled.

## 3. PA output filtering and shared antenna path

Each Mitsubishi PA receives its own output harmonic filter:
- 2 m filter passband must cover 144–148 MHz and suppress harmonics/spurs to the applicable emissions limits.
- 70 cm filter passband must cover 420–450 MHz and suppress harmonics/spurs to the applicable emissions limits.
- The filters are placed immediately after their respective PA outputs, before any common high-power selector or T/R switch.
- Filter topology and component values are not frozen. They depend on the measured PA output impedance, harmonic spectrum, insertion-loss budget, board stack-up, component Q/current/voltage ratings and thermal behavior.

If the design retains one shared antenna port, it needs two distinct high-power functions: select the 2 m or 70 cm filtered PA output, and connect the antenna between the selected TX path and the receive path. These functions must be implemented with a verified high-power switch network, with TX-to-RX isolation and fail-safe receive behavior. The switch must never hot-switch RF; all switching is commanded only after PA drive and drain power are confirmed off.

## 4. High-power switch candidates — not yet released

### MACOM MSW2050-205 — compact PCB candidate for evaluation

Manufacturer page: https://www.macom.com/products/product-detail/MSW2050-205  
Datasheet: https://cdn.macom.com/datasheets/MSW205x-205.pdf

Published manufacturer data identifies a surface-mount SP2T PIN-diode switch covering 50–1000 MHz, 0.2 dB insertion loss, 52 dB isolation, 150 W CW incident power and an 8 × 5 × 2.5 mm package. It is therefore frequency- and nominal-power-capable on paper for both OUTPOST bands.

**Important design complication:** this is a high-voltage PIN-diode switch, not a simple 3.3 V logic RF switch. MACOM lists compatible high-voltage drivers, and the datasheet specifies substantial reverse-bias requirements under high incident power (for example, 55 V at 400 MHz and 125 W CW). The actual bias requirement at 15 W, duty cycle, mismatch and temperature must be calculated from the manufacturer's method and confirmed with MACOM. Driver availability, voltage generation, safe sequencing and bias-fault behavior are mandatory design items. Do not connect this part directly to a GPIO.

### Fairview FMSW8004 — useful high-power bench reference, not a handheld PCB selection

Datasheet: https://www.fairviewmicrowave.com/content/dam/infinite-electronics/product-assets/fairview-microwave/product-datasheets/FMSW8004.pdf

This connectorized SPDT PIN switch is listed for 100–500 MHz, 100 W average cold/hot switching conditions, 0.3 dB typical insertion loss and 65 dB typical isolation. Its N-type connectors and external package make it a practical bench/fixture candidate, but it is not the preferred integrated handheld-board solution.

## 5. Current architecture decision

- Preserve separate 2 m and 70 cm driver/PA channels.
- Use 50-ohm controlled-impedance traces and manufacturer reference layouts as the starting point.
- Do not add discrete PA input matching components until measured S11/return-loss data justifies them.
- Use independent band-specific output harmonic filters.
- Retain a shared antenna only if the two-switch high-power network fits the mechanical, thermal, bias-power and isolation budget. Otherwise, two external antenna ports remain a viable lower-risk prototype option.
- MACOM MSW2050-205 is the first compact high-power switch candidate for lab evaluation, not a frozen BOM item.

## 6. Measurements required before values or footprints are frozen

1. BK4819 output power, harmonics and complex source impedance at all six channel points in intended FM mode.
2. PHA-13HLN+ S-parameters, gain and P1dB at those same points, using the manufacturer's reference layout.
3. Mitsubishi PA input S11 and output impedance/harmonic spectrum at the 15 W operating point.
4. Insertion loss and rejection of both band filters, including harmonic measurements into a 50-ohm load.
5. Switch insertion loss, isolation, bias voltage/current and temperature at 15 W CW-equivalent and intended field duty cycle.
6. Full TX-to-SDR/LoRa receive isolation and receiver recovery after transmit.
7. Fault tests for wrong-band selection, loss of bias supply, stuck switch control, hot-switch attempt, PA-on during band change and power interruption.

Manufacturing remains **HOLD — NOT READY TO ORDER**. This note defines the architecture and test plan, not final RF component values.
