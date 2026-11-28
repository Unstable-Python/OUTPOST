# OUTPOST Rev B — LibrePCB project shell

**Status:** native LibrePCB shell only. No components, nets, layout, stack-up or
fabrication package are approved.

This project contains a blank schematic, GND net, default assembly variant and default
board. It does not use the unrelated components or layout from LibrePCB's example projects.

Open `outpost-rev-b.lpp` with LibrePCB 2.1.1 or run:

```powershell
& "C:\Program Files\LibrePCB\bin\librepcb-cli.exe" open-project --erc --drc outpost-rev-b.lpp
```

No PCBWay upload or fabrication claim is authorized until controlled components,
manufacturer footprints, complete schematic, Edge.Cuts, routing, stack-up, BOM/CPL,
Gerber/Excellon exports and independent review exist.

## Local LibrePCB libraries

The LibrePCB workspace currently provides 11 remote libraries, including LibrePCB Base,
integrated circuits/connectors, AVX, Adafruit, Raspberry Pi, Texas Instruments,
Microchip, Ai-Thinker, Molex and Maxim. Run:

```powershell
python tools/check_librepcb_libraries.py
```

This verifies library availability only. Library catalog presence does not approve an
MPN, package, footprint, component value or electrical threshold.

Run `python tools/check_librepcb_candidate_mpn.py` to confirm whether release-critical
candidate MPNs are present in the local LibrePCB library inventory. A local match still
requires controlled manufacturer data, exact package/footprint verification and an
independent electrical review.
