# OUTPOST Rev B — VHF/UHF RF Driver Down-Select

**Date:** 2026-11-27  
**Status:** provisional component down-select; no schematic or PCB release.

## 1. Drive requirement

The selected Mitsubishi PA modules specify 50 mW (+17 dBm) RF input at their published 30 W test point:
- 2 m: RA30H1317M1-501, 135–175 MHz.
- 70 cm: RA30H3847M1-501, 378–470 MHz.

The BK4819 product page lists 7 dBm nominal RF PA output. The nominal difference to the Mitsubishi reference drive is approximately 10 dB. The BK4819 output at the exact target frequencies, load and FM mode is not yet documented by a complete public datasheet, so 7 dBm is a planning input—not a guaranteed measured source level.

## 2. Provisional driver down-select — one independent stage per band

**Candidate for both band-specific driver stages: Mini-Circuits PHA-13HLN+.** Use one device in the 2 m path and a separate device in the 70 cm path. Do not share one amplifier output between bands. Only the selected band path may be powered and connected.

Manufacturer datasheet: https://www.minicircuits.com/pdfs/PHA-13HLN%2B.pdf  
Manufacturer family overview: https://www.minicircuits.com/ads/PHA_13_23.html  
Distributor listing / availability snapshot: https://www.digikey.com/en/products/detail/mini-circuits/PHA-13HLN/13927466

Published data:
- Frequency range: 1 MHz–1 GHz, covering both target bands.
- Supply: +8 V.
- Typical current: 234.1 mA; maximum 251 mA in the datasheet conditions.
- Package: SOT-89.
- Typical gain: 24.3 dB at 20 MHz, 23.0 dB at 250 MHz, 22.7 dB at 500 MHz.
- Typical output P1dB: +27.3 dBm at 20 MHz, +28.4 dBm at 250 MHz, +28.7 dBm at 500 MHz.
- Output IP3: +41.7 dBm at 20 MHz, +43.5 dBm at 250 MHz, +43.0 dBm at 500 MHz.
- Datasheet characterization is on Mini-Circuits test board TB-969-13HLN+; the reference layout and thermal land pattern must be followed.

The datasheet does not tabulate exact gain/P1dB at 144–148 MHz or 420–450 MHz. Both lie inside its specified operating band, but exact-frequency performance must be confirmed by vendor data or bench characterization. Do not interpolate a guaranteed value from the 20/250/500 MHz points.

### Why this is the best current candidate

It offers a single broadband device covering both bands, useful linearity, and a P1dB well above the +17 dBm reference drive. At 250/500 MHz the published P1dB is about 11 dB above +17 dBm. This provides useful nominal compression margin, unlike small gain blocks whose P1dB is only a few dB above the required drive.

### Gain and level control

At the published typical gain points, a +7 dBm source would produce a small-signal result around +30 dBm before compression. Therefore the driver must **not** be connected directly to the BK4819 at full output.

Use a calibrated RF level-control network ahead of the driver (initially a fixed attenuation plus a provision for adjustable/step attenuation). Around 13 dB total attenuation is a first-order estimate from +7 dBm to approximately −6 dBm at the driver input, yielding approximately +17 dBm output using 23 dB gain. This is only a starting estimate; exact attenuation must be set from measured BK4819 output and measured driver gain at each band/channel.

The driver output must be adjustable and measured so that:
- PA input never exceeds the Mitsubishi module's 100 mW absolute input rating.
- +17 dBm is treated as the PA's published rated-output reference drive, not as the required drive for the OUTPOST 15 W operating point.
- The 15 W setpoint is calibrated by controlling PA VGG and/or RF drive on the bench. Never assume half rated output equals half input power.
- A hardware RF mute and PA power/bias sequencing keep the driver and PA disabled unless all independent TX permits are valid.

## 3. Band-specific implementation

Create two separate, electrically independent driver channels:
- 2 m: BK4819 RF output → 2 m band-pass/preselector → calibrated attenuation/level control → PHA-13HLN+ at +8 V → 2 m PA input matching/interface → RA30H1317M1-501.
- 70 cm: BK4819 RF output → 70 cm band-pass/preselector → calibrated attenuation/level control → PHA-13HLN+ at +8 V → 70 cm PA input matching/interface → RA30H3847M1-501.

The RF routing must use break-before-make band selection and a hardware interlock that prevents both PA channels from being enabled. The final network must be based on measured S-parameters, source/load impedances and the actual BK4819 output circuit. Do not invent L/C values from nominal 50-ohm blocks.

## 4. Power and thermal implications

Each PHA-13HLN+ is specified around 8 V and 234 mA typical, approximately 1.87 W DC input per active driver. Only one driver is expected to be active at a time. Budget the +8 V rail for at least the datasheet maximum current of the selected active device plus regulator transient/thermal margin; confirm regulator efficiency and PCB temperature in the enclosure. Do not derive a final converter rating from typical current alone.

The SOT-89 package needs the manufacturer's recommended copper/thermal land pattern and an unobstructed heat-spreading area. Validate junction estimate from measured case/board temperature; do not rely on package-only thermal resistance without the reference copper geometry.

## 5. Required checks before locking either driver

1. Obtain full BK4819 datasheet/reference circuit and measure its output power, harmonics and impedance at 144, 146, 148, 420, 435 and 450 MHz in intended FM mode.
2. Obtain Mini-Circuits confirmation or measure PHA-13HLN+ gain, input/output return loss, P1dB and stability at the six exact frequencies and across temperature.
3. Verify the recommended test-board layout, grounding, bypassing, bias feed, thermal land and component availability/lifecycle.
4. Measure driver output compression, harmonics and spurs at the calibrated +17 dBm reference point and at the lower drive levels needed for the 15 W PA setpoint.
5. Check stability with the actual PA input network and during PA power/bias sequencing; add isolation/damping only from measured stability evidence.
6. Validate that RF mute, band selection, driver supply enable and PA VGG/VDD sequencing fail safely on reset, brownout, watchdog, thermal, VSWR, BMS and update/recovery faults.

## 6. Decision

**Provisional down-select:** two Mini-Circuits PHA-13HLN+ devices, one per band, with independent level control and +8 V supply gating.

**Not yet approved for production:** exact-frequency characterization, BK4819 RF output data, layout/thermal verification, PA input interface, and full transmit-chain bench results remain open. No matching capacitors/inductors, attenuator MPN, RF switch, or converter MPN is frozen by this note.

Manufacturing remains **HOLD — NOT READY TO ORDER**.
