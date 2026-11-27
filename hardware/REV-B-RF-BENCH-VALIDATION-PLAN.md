# OUTPOST Rev B — Controlled RF Bench Validation Plan

**Date:** 2026-11-27  
**Status:** test plan only; no RF measurements have been performed.

## 1. Bench equipment

Required minimum equipment:
- Current-limited programmable DC supply covering the 4S pack voltage range and at least the planned PA converter input current.
- Programmable electronic load rated for at least 75 W on the 12.5 V PA rail.
- Calibrated 50-ohm RF power meter and sensor suitable for 100–500 MHz and at least 50 W.
- Spectrum analyzer covering at least the 2nd/3rd harmonics of both bands, with calibrated high-power attenuator/coupler chain.
- RF signal generator or calibrated FM source for driver/PA characterization.
- Directional coupler with adequate power rating, directivity and frequency coverage.
- 50-ohm dummy loads rated for at least 50 W continuous at 144–450 MHz, with temperature monitoring.
- VNA covering the RF bands for S11/S21 and filter/switch measurements.
- Oscilloscope, differential probes, current probes, thermocouples/IR camera and logic analyzer.
- RF shielding/enclosure, interlocked test area, attenuators and coaxial cables/connectors rated for the power and frequency.
- A safe means to monitor the switch high-voltage bias if the MACOM PIN-diode candidate is used.

Do not connect an antenna during initial PA characterization. Use a correctly rated dummy load and keep RF energy contained. Only conduct over-the-air testing after applicable licensing, frequency, power and station requirements are satisfied.

## 2. Stage A — power supply without RF

1. Inspect assembly, polarity, clearances, solder joints, thermal interfaces and current-sense Kelvin routing.
2. Power the LM5176 converter from a current-limited source; begin with the PA disconnected.
3. Sweep input from 12.0 V to 16.8 V and output load from zero to 6 A.
4. Record output regulation, efficiency, input current, ripple, switching waveforms, startup overshoot, shutdown behavior and thermal rise.
5. Test current limit, short circuit, UVLO, output overvoltage, thermal shutdown, brownout and restart behavior.
6. Confirm the PA rail stays off on reset, watchdog timeout, invalid band, BMS fault and firmware update/recovery state.
7. Measure converter noise at the SDR, HF ADC, GNSS and LoRa rails; verify receiver desense and spurious responses.

Acceptance: 12.5 V rail remains inside the approved tolerance over the load/input envelope, protection operates repeatably, no unsafe overshoot occurs, and no unacceptable receiver interference is observed. Numerical tolerances are to be set after final component and PA datasheet review.

## 3. Stage B — driver-only test

1. Verify the BK4819 RF output into a 50-ohm measurement path at 144, 146, 148, 420, 435 and 450 MHz.
2. Record output power, harmonics, spurs, source match and FM deviation.
3. Characterize each PHA-13HLN+ on the manufacturer's recommended layout at the same frequencies.
4. Measure gain, input/output return loss, P1dB, stability, current and board temperature.
5. Calibrate the fixed-plus-adjustable attenuation network to produce a controlled RF output; verify it cannot exceed the Mitsubishi PA's absolute input limit.
6. Verify RF_MUTE and driver supply gating independently of the processor.

Acceptance: driver output is stable, repeatable and adjustable at all target channels, with documented compression and thermal margin.

## 4. Stage C — PA low-power bring-up

1. Connect only the 2 m PA to a rated 50-ohm dummy load; leave UHF PA physically disabled. Repeat later with only the UHF PA connected.
2. Start with PA VGG at its documented off state and RF_MUTE asserted.
3. Verify drain rail and bias sequencing with no RF drive.
4. Apply low RF drive and increase in small calibrated steps while recording PA input power, output power, drain current, VGG, rail droop and temperature.
5. Establish the transfer curve at each channel: 144/146/148 MHz and 420/435/450 MHz.
6. Determine the actual 15 W operating point. Do not assume half the 30 W rated output uses half the input power or a linear VGG setting.
7. Record efficiency, harmonics, spurs, FM deviation, occupied bandwidth and stability.
8. Repeat at low and full battery input voltage and at intended worst-case ambient/duty cycle.

Acceptance: a stable, repeatable 15 W nominal operating point is demonstrated with measured current/efficiency, acceptable emissions, deviation and thermal margin.

## 5. Stage D — filter, switch and antenna-path validation

1. Measure each filter's insertion loss, return loss and harmonic rejection with the VNA.
2. Verify the high-power band selector and T/R switch at low power first, then step up using the dummy load and rated attenuator/coupler chain.
3. Verify switching only occurs after RF drive and PA drain power are confirmed off.
4. Measure isolation between selected PA, unselected PA, receive path, AD9361, HF ADC and LoRa input.
5. Verify receiver protection and recovery after a full-power transmit burst.
6. Test wrong-band command, both-band request, switch-bias loss, stuck control, open wire and power interruption.

Acceptance: no unsafe hot switching, no destructive power leakage into receive paths, and no unselected PA is energized.

## 6. Stage E — fault injection and thermal soak

Test each fault at low power first, then repeat appropriate tests at the verified operating point:
- Physical TX lockout asserted during TX request.
- Watchdog timeout and CPU reset.
- Firmware update/recovery mode.
- BMS communication loss, cell undervoltage and pack removal.
- PA overcurrent and shorted output (only with a controlled fixture and defined safe method).
- Reflected-power/VSWR threshold trip using a rated mismatch fixture.
- PA case/spreader overtemperature.
- Converter UVLO, OVP, thermal shutdown and current limit.
- RF switch control/bias supply failure.
- Open/shorted sensor and broken safety-chain wiring.

Acceptance: every fault returns the radio to receive-only with RF drive muted, PA VGG/drain disabled and no unsafe latched-on state. Faults must be logged for diagnosis.

## 7. Required records

For every test capture:
- Board revision, BOM revision, serial number and firmware build.
- Instrument make/model, calibration date and setup diagram.
- Battery input voltage, PA rail voltage/current and driver rail voltage/current.
- RF input/output power, frequency, modulation, deviation, spectrum and harmonic levels.
- Forward/reflected power, switch state and isolation measurements.
- Case, PCB, heatsink and ambient temperatures over time.
- Duty cycle, soak duration, protection thresholds and all fault-injection outcomes.
- Raw traces/files plus signed test summary and pass/fail disposition.

No PCB or assembly release until the complete schematic passes ERC, the routed layout passes DRC and independent review, and all safety-critical bench tests pass. This plan does not claim any test has been run.
