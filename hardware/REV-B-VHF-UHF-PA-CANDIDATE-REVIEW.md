# OUTPOST Rev B — VHF/UHF 15 W PA Candidate Review

**Date:** 2026-11-27  
**Status:** candidate screening only; PA not selected and no schematic values approved.

## 1. Required operating envelope

First US prototype transmit scope:
- 144–148 MHz (2 m).
- 420–450 MHz (70 cm), subject to geographic and service restrictions.
- 15 W maximum conducted RF output target.
- 5 W and 10 W lower-power settings desired.
- Conventional amateur-radio modes to be specified with the selected transceiver and operator privileges.
- Separate RF chain from the AD9361 receive-only SDR path.

## 2. Strong candidate to investigate: Qorvo QPD1000A

Qorvo's product page describes the QPD1000A as:
- 30–1215 MHz operating range, covering both target bands.
- 15 W P3dB input-matched GaN-on-SiC transistor.
- 28 V drain supply.
- 6 × 5 mm QFN package.
- Input matched to 50 ohms; output matching network is designed on the PCB.
- Published product-page data includes 24 W at 1 GHz from load-pull data and 78% PAE at 1 GHz.

This makes it a promising single-device PA candidate for a switched 2 m / 70 cm output matching network, but the available public evidence is not sufficient to approve it:
- Qorvo's linked product data sheet is currently gated by a notice that the product document is in **Preview**.
- The published 24 W / 78% values are at 1 GHz, not at 144–148 MHz or 420–450 MHz.
- We do not yet have verified load-pull/source-pull data, gain, efficiency, stability and harmonic behavior at both target bands.
- A 28 V rail requires a high-current boost supply from the removable battery and materially affects TX efficiency, battery peak current and heat.
- The device needs bias sequencing, gate protection, output matching, harmonic filtering, coupler/detector, reverse-power protection and a thermal design.

**Disposition:** preferred PA part to request a complete datasheet/application support package for; not approved for PCB schematic or BOM.

Source: https://www.qorvo.com/products/p/QPD1000A

## 3. Secondary candidate: Qorvo QPD1014A

Qorvo lists QPD1014A as a production 30–1200 MHz 15 W-class input-matched GaN device, 50 V drain supply, 6 × 5 mm package. The product page reports 12.5 W at 1 GHz from load-pull data. Its frequency range covers both bands, but its 50 V rail and unclear target-band output/efficiency make it less attractive for a battery handheld than the QPD1000A.

It remains a fallback for vendor review only. Do not infer 15 W output at 144 or 440 MHz from the headline rating.

Source: https://www.qorvo.com/products/p/QPD1014A

## 4. Older transistor option: Mitsubishi RD15HVF1

The RD15HVF1 datasheet describes a 15 W VHF/UHF transistor and gives examples at 175 MHz and 520 MHz. This device is an older design and the current lifecycle/availability was not established in this review. Its published example frequencies do not directly validate performance across the 144–148 MHz and 420–450 MHz target bands. Treat as legacy reference only, not a selected part.

## 5. Architecture recommendation

Continue with a **single PA device plus switched band-specific output matching/filter networks** as the first architecture to evaluate. A single broadband PA can reduce PCB area and avoid duplicating high-current PA stages, but it is not approved until vendor load-pull data and bench measurements demonstrate:
- 15 W conducted output across both bands at the selected supply voltage.
- Stable operation at 5 W, 10 W and 15 W settings.
- Acceptable efficiency, current and junction/case temperature.
- Harmonic and spurious emissions within applicable limits after output filtering.
- Stable behavior under antenna mismatch and safe shutdown on over-temperature/over-current.
- Isolation between the PA output, AD9361 receive path, HF receiver, GNSS and LoRa.

The band switch and filter network must be break-before-make where needed, default to a safe state and be interlocked with TX enable. Do not switch a live PA output network.

## 6. Required next evidence

1. Obtain QPD1000A complete datasheet, application circuit, package drawing, S-parameters and load-pull data at 144–148 MHz and 420–450 MHz directly from Qorvo.
2. Confirm production status, exact ordering code, lead time, price and approved assembly footprint.
3. Obtain or derive a 28 V rail efficiency/current budget from battery voltage across the full pack discharge range.
4. Design bias sequencing, driver chain, switched output match, low-pass/harmonic filters, coupler, detector, T/R switching and protection.
5. Simulate and bench-test each band into a rated 50-ohm dummy load with spectrum analyzer/power meter and thermal instrumentation.
6. Verify the PA's TX enable is physically gated by the independent TX lockout.

## 7. Release status

No VHF/UHF PA is selected. The QPD1000A is the preferred part to investigate, not an approved design choice. No RF output power, efficiency, thermal or harmonic claim is made for OUTPOST. The PA issue remains open until the vendor data and prototype test evidence are available.
