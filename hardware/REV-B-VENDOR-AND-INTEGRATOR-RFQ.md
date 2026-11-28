# OUTPOST Rev B — Vendor and Integrator RFQ Shortlist

**Status:** vendor discovery only. No vendor has been selected, contacted or authorized
to build the radio. No current vendor can be represented as able to deliver the complete
OUTPOST product until it accepts the requirements and passes engineering review.

## 1. Procurement conclusion

There is no verified catalog “all-in-one” board that combines the complete OUTPOST
requirement: Zynq computing, HF and wideband receive, 2 m/70 cm transmit, 15 W PA
control, LoRa, GNSS, battery management, USB-C charging and the independent hardware
TX inhibit in one handheld assembly.

The safest procurement model is:

1. **Full-system RF/embedded engineering integrator** for architecture, schematic,
   layout, enclosure interfaces and qualification.
2. **Approved EMS/PCBA vendor** for fabrication, SMT assembly and test.
3. **Qualified battery-pack manufacturer** for pouch-cell construction and safety
   documentation.
4. **Box-build and enclosure supplier** for the enclosure and controlled assembly.
5. **Independent engineering/RF/safety review** before pilot build and field use.

PCB fabrication houses should not be treated as responsible RF, battery or safety
design authorities.

## 2. RF and SDR engineering candidates

These organizations should be treated as RFQ candidates, not approved suppliers.
Confirm civilian end-use eligibility, export-control treatment, ITAR/USML scope,
manufacturing location and RF test capability before disclosing a controlled design.

### NuWaves Engineering

- Public capabilities: custom RF/microwave design, amplification, filtering, RF front
  ends, integrated modules, prototyping, production and qualification.
- Fit: strongest candidate for custom RF chain, PA/filter/T/R integration and RF test
  support.
- Source: https://nuwaves.com/
- Engineering services: https://nuwaves.com/engineering-solutions/rf-design-services/
- Contract manufacturing:
  https://nuwaves.com/high-end-dod-military-electronics-manufacturer/
- Next step: submit 144–148 MHz and 420–450 MHz 15 W target requirements and ask for a
  written civil-amateur use and export-control review.

### Epiq Solutions

- Public capabilities: commercial SDR platforms, FPGA-based SDR, small form-factor
  COTS systems and RF integrations.
- Fit: potential receive/compute architecture partner or source of SDR reference
  modules.
- Source: https://epiqsolutions.com/
- Limitation: COTS SDR modules do not by themselves close 15 W transmit, battery
  protection, 2 m/70 cm PA, enclosure or independent TX-inhibit requirements.
- Next step: ask whether a custom or integrated form factor can accept external RF,
  power, battery and enclosure constraints.

### Aethercomm

- Public capabilities: high-power RF amplification and defense-grade RF components.
- Fit: candidate for PA and high-power RF subsystem architecture, but the exact band,
  15 W target and civilian end use must be reviewed.
- Source to verify directly before supplier qualification.

### RF engineering and EMS firms

Any quoted integrator must demonstrate:

- Zynq/FPGA DDR and boot hardware experience;
- SDR and HF-front-end experience;
- VHF/UHF PA/filter/antenna and mismatch testing;
- battery/BMS/USB-C/PA-power design;
- independent hardware TX inhibit;
- FCC/Part 97 test familiarity;
- ESD, EMC, thermal and enclosure integration;
- controlled documentation and manufacturing traceability.

## 3. Manufacturing candidates

### PCBWay

- Public capabilities include PCB fabrication, SMT assembly, cable and box-build
  assembly, and layout services.
- Fit: EMS/fabrication candidate after the design is complete and reviewable.
- Source: https://www.pcbway.com/
- OEM/box-build: https://www.pcbway.com/oem.html
- Limitation: assembly and PCB quote acceptance does not prove RF, safety or electrical
  design correctness. Written end-use/export-control eligibility is required before
  controlled design files are disclosed.

An integrator should be asked to produce the manufacturing data. An EMS vendor should
receive frozen Gerbers, drill, BOM, CPL and assembly/fabrication documents for a
quote or assembly run, not act as the only design reviewer.

## 4. RFQ scope

Send one controlled RFQ package containing:

- exact receive and transmit bands;
- sequential receive requirement and 100 kHz–6 GHz coverage boundary;
- 5 W/10 W/15 W RF targets;
- 144–148 MHz and 420–450 MHz test frequencies;
- 4S pouch-battery 8–10 Ah target and 72-hour goal;
- 60 W USB-C input target, not a 60 W charger target;
- independent TX lockout and fail-safe receive-only behavior;
- one integrated PCB requirement;
- display/control/mechanical envelope;
- antenna, connector and enclosure requirements;
- RF isolation and coexistence requirements;
- staged power-on, battery, RF, thermal and manufacturing-test requirements;
- quality system, traceability, export-control, ITAR/USML, test and warranty terms.

Do not request or accept a vendor proposal that:

- uses a firmware-only TX inhibit;
- omits battery secondary protection;
- guesses RF matching or harmonic filters;
- claims 15 W or sensitivity performance before bench evidence;
- uses a daughterboard to evade the one-PCB constraint;
- relabels an architecture page as a complete electrical schematic;
- offers Gerber-only manufacturing before review.

## 5. Recommended first request

The first request should go to a full-system RF/embedded engineering integrator rather
than a generic PCB assembler. Ask three questions before detailed pricing:

1. Can the firm accept the complete OUTPOST architecture, including a 15 W target
   transmit chain and independent hardware TX inhibit?
2. Can it provide a controlled schematic, manufacturer footprints, RF layout, battery
   safety review, enclosure interface and qualification test plan?
3. Can it name the downstream EMS, battery pack, enclosure and test partners or build
   those relationships itself?

If no integrator accepts the safety and RF envelope, OUTPOST should remain a
development project, not a one-board product order.
