# OUTPOST Rev B — BK4819 Datasheet and Reference-Circuit Review

**Review date:** 2026-11-27  
**Status:** pin-level review complete from an available Rev.1.0 datasheet copy; official Beken confirmation of package/pin map and current revision still requested. Do not release for procurement until Beken confirms revision and provides its current reference layout/register material.

## 1. Source quality and identity

- Beken official product page: https://www.bekencorp.com/en/goods/detail/cid/50.html
- BK4819 Rev.1.0 datasheet copy (22 pages, copyright Beken 2018): https://alfaexploit.com/files/BK4819.pdf
- Alternate hosted copy: https://www.scribd.com/document/659098729/BK4819-Datasheet-V1-01-2
- Beken official support/download portal: https://dl.bekencorp.com/ (portal timed out during this review; direct manufacturer confirmation is still outstanding).

The official product page confirms half-duplex FM, 18–620 MHz and 840–1200 MHz coverage, 7 dBm on-chip PA, 3.0–3.6 V supply and QFN32 4 × 4 mm. The hosted Rev.1.0 datasheet copy contains the 32-pin pin assignment, RF matching guidance, 26 MHz reference oscillator, three-wire interface timing and typical application schematic. Its text extraction contains an obvious table-heading error calling the pin definition “20-pin” even though the actual assignment lists pins 1–32 and the package page says QFN32. The top-view drawing and official product page agree on QFN32. This inconsistency must be resolved against Beken's controlled document before library release.

## 2. Pin map transcribed for symbol capture

| Pin | Name | Direction / use |
|---:|---|---|
| 1 | GPIO5 | I/O |
| 2 | GPIO6 | I/O |
| 3 | VCC | Digital supply, 2.6–3.6 V in datasheet |
| 4 | XO | 26 MHz crystal oscillator output |
| 5 | XI | 26 MHz crystal oscillator input |
| 6–7 | NC | No connect |
| 8 | EARO | Earpiece/audio output |
| 9–10 | NC | No connect |
| 11 | VCC | Analog supply, 2.6–3.6 V |
| 12 | NC | No connect |
| 13 | MICN | Microphone negative input |
| 14 | MICP | Microphone positive input |
| 15 | LNAIN | Single-ended receive RF input |
| 16 | NC | No connect |
| 17 | PAOUT | Single-ended transmit RF output |
| 18 | VRAMP | PA regulator output |
| 19–24 | NC | No connect |
| 25 | SCK | Three-wire serial clock input |
| 26 | SCN | Serial chip select/enable input |
| 27 | SDATA | Bidirectional serial data |
| 28–32 | GPIO0–GPIO4 | I/O |

The symbol must show the exact top-view pin numbering and expose the thermal/ground pad only if the package drawing/manufacturer confirms it. Do not infer a center exposed pad or connect NC pins to ground.

## 3. RF and clock facts from the datasheet

- FM TX output power is programmable from −24 dBm to +7 dBm through the three-wire interface. The datasheet's TX output-power characteristic depends on output matching and register settings.
- Typical TX current is listed as 34 mA; RX current 42 mA; power-down 200 µA, under the stated conditions.
- The 26 MHz crystal is the default reference. Datasheet guidance requires frequency tolerance within ±2.5 ppm. Load capacitance must be calculated from the selected crystal's specified CL and board parasitics; do not blindly copy capacitor values.
- SPI pins: SCK=25, SCN=26, SDATA=27. Maximum clock 8 MHz. SDATA is bidirectional; timing diagram includes address input and bus turnaround before data output.
- PAOUT and LNAIN are single-ended; the datasheet says no external balun is required.
- The input network uses a DC-blocking capacitor; datasheet recommends 4.7 pF at LNAIN and shows a shunt inductor as “NC” in the generic matching example.
- The output network uses a DC-blocking capacitor at PAOUT. Its exact value and any additional matching must be confirmed for the target board, bands and source/load impedance. Do not equate the 7 dBm maximum output with a guaranteed 50-ohm output across every frequency.

## 4. OUTPOST implementation direction

- Keep BK4819 on the 3.3 V RF/analog supply domain with local decoupling and separated return routing.
- Use a 26 MHz crystal whose tolerance and load capacitance meet Beken's requirement across temperature.
- Route PAOUT to the dedicated low-level RF network, then the 2 m/70 cm channel selection and calibrated driver path. Never route PAOUT directly to the Mitsubishi PA without the characterized gain/attenuation interface.
- Route LNAIN to its own protected receive path; ensure TX/RX switching and isolation protect it during transmit.
- Keep SPI as a three-wire bus with controlled timing and safe reset/default GPIO states.
- Use the manufacturer's typical application circuit as the capture starting point, but do not lock RF matching values until S11/output-power tests at 144/146/148 and 420/435/450 MHz.

## 5. Remaining vendor questions

1. Confirm the exact BK4819 orderable revision, QFN32 package drawing, pin numbering and exposed-pad/ground details.
2. Supply the controlled current datasheet and latest reference schematic/layout/BOM.
3. Confirm recommended 26 MHz crystal load network and permitted frequency error over temperature.
4. Confirm PAOUT recommended load/matching network and output power/ACPR across 144–148 and 420–450 MHz.
5. Confirm register initialization and TX/RX sequencing for the chosen FM mode.

**Conclusion:** the former blocker “no pinout/reference circuit available” is substantially resolved for engineering capture. It is not fully closed for manufacturing because the source copy is hosted outside Beken and the manufacturer-controlled revision/layout remains unconfirmed.
