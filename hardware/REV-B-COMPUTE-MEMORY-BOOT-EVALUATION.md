# OUTPOST Rev B — Compute, DDR3L and Boot Architecture Evaluation

**Date:** 2026-11-27  
**Status:** reference-based engineering down-select; no exact SoC or memory MPN approved.

## 1. Compute device and package down-select

**Primary candidate: AMD/Xilinx XC7Z020 in CLG484 package.**  
**Fallback: XC7Z035 only if measured HDL resource/timing requirements prove XC7Z020 insufficient.**

The device remains XC7Z020; the package evaluation is now CLG484 rather than CLG400.

Reason for preferring CLG484:
- AMD's ZC702 reference board uses XC7Z020-CLG484 with a 32-bit DDR3 interface and 1 GB memory. This is a directly relevant, documented PS-DDR reference topology.
- AMD's PYNQ-Z2 board uses XC7Z020-CLG400 with a 16-bit DDR3 interface and 512 MB. It demonstrates that CLG400 can work, but it does not provide the preferred 32-bit/1 GB memory baseline.
- The AD9361 plus separate HF ADC capture workload is memory- and I/O-intensive. A known 32-bit DDR reference reduces avoidable uncertainty and provides more memory bandwidth.
- The CLG484 package is larger than CLG400 and must pass the actual OUTPOST internal-envelope and placement review. Do not trade away required memory/I/O capability solely to choose the smallest package.

The exact device orderable MPN, speed grade, temperature grade and package suffix are not yet selected. Download the official pinout and package drawings for the exact orderable device and build the actual pin map before footprint lock.

## 2. DDR3L architecture

**Provisional target: 32-bit DDR3L bus, 1 GB total, using 2 × 4-Gbit x16 devices.**

Micron MT41K256M16TW-107:P is a current production-listed 4-Gbit x16 DDR3L component in Micron's catalog (1.35 V, 933 MHz clock / 1866 MT/s, CL13, 96-ball TFBGA). Two devices provide 8 Gbit total = 1 GB and a 32-bit data bus.

The earlier MT41K256M16HA-125 reference part is obsolete. The TW-107 part is not automatically a drop-in replacement for the ADRV9361-Z7035 layout. Validate:
- Exact Micron datasheet timing parameters and supported operating conditions.
- Zynq-7020 PS DDR controller density/rank/width support and the exact CLG484 PS DDR pinout.
- Speed-bin compatibility with the chosen DDR clock and controller settings.
- Exact package land pattern, ball map, VREF/VTT, termination, decoupling and routing constraints.
- Manufacturer lifecycle, temperature grade, traceability and distributor stock at BOM release.

Use AMD's ZC702 32-bit DDR3 design as a topology/reference starting point. Recalculate all routing, termination and timing for OUTPOST's selected memory, stack-up and placement. Do not copy ZC702 trace lengths or resistor values verbatim.

## 3. CLG400 comparison

AMD's PYNQ-Z2 demonstrates XC7Z020-CLG400 with 512 MB DDR3 on a 16-bit interface and 128-Mbit QSPI. This is a possible smaller-package fallback if board outline/placement cannot accommodate CLG484 and if a 16-bit memory implementation is accepted after bandwidth and memory-capacity analysis.

The 16-bit CLG400 option is not the current baseline. It would require a separate memory design review and likely a different memory part/organization. Do not use two x16 devices as a 32-bit bus unless the exact package pinout and DDR controller configuration support all required PS DDR signals.

## 4. QSPI / boot storage

The ZC702 reference uses 128 Mbit QSPI; PYNQ-Z2 also uses 128 Mbit. ADRV9361-Z7035 uses a 256-Mbit reference. OUTPOST should not choose capacity by copying either board.

Calculate actual signed bootloader/FSBL, FPGA bitstream, Linux kernel, device tree, root filesystem, recovery image and A/B slot sizes. Verify BootROM-supported QSPI density/addressing, quad-enable behavior, secure-boot flow, retention/endurance, temperature grade, lifecycle and exact footprint. If 256 Mbit cannot hold the required A/B/recovery layout, select a larger NOR or a separate storage device only after boot topology and PCB constraints are known.

## 5. Compute workload proof

The Zynq-7020 is not approved until the actual HDL and software workload is built:
1. Build the AD9361 HDL reference design for the exact XC7Z020-CLG484 device.
2. Add the HF ADC LVDS capture, decimation and DMA path.
3. Record LUT, FF, BRAM, DSP, clock, I/O and PS DDR utilization.
4. Close timing at the required sample rates and interface clocks.
5. Demonstrate Linux boot, SDR streaming, HF capture, UI, maps, GNSS, LoRa and audio concurrently at the required workload.
6. Run AMD XPE using actual PL/PS clocks, utilization, DDR and I/O loads; compare XC7Z020 and XC7Z035 if necessary.
7. Record board power and thermal assumptions separately from FPGA fabric estimates.

An AD9364 Zynq-7020 reference utilization table is useful evidence that a Zynq-7020 can host a smaller AD936x design, but it is not proof that the OUTPOST AD9361 + HF ADC design fits. The actual HDL build is mandatory.

## 6. Sources

- AMD Zynq-7000 package pinout files: https://www.amd.com/en/developer/resources/adaptive-socs-and-fpgas/package-pinout-files/zynq-7000-package-device-pinout-files.html
- AMD UG865 package/pinout guide: https://docs.amd.com/r/en-US/ug865-Zynq-7000-Pinout
- AMD ZC702 user guide, XC7Z020-CLG484 and 32-bit DDR3 memory: https://docs.amd.com/api/khub/documents/V~m~5EUly0QvZEUAqEyKHQ/content
- AMD PYNQ-Z2 reference, XC7Z020-CLG400, 512 MB 16-bit DDR3: https://www.amd.com/en/corporate/university-program/aup-boards/pynq-z2.html
- Analog Devices AD9361/Zynq-7035 reference: https://developer.analog.com/docs/system-level/solutions/reference-designs/adrv9361z7035/introduction.html
- Micron DDR3 SDRAM part catalog: https://www.micron.com/products/memory/dram-components/ddr3-sdram/part-catalog
- AMD UG585 Zynq-7000 TRM: https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM

## 7. Release status

XC7Z020-CLG484 is the preferred compute package candidate, not an approved orderable MPN. Two MT41K256M16TW-107:P devices are the preferred 1 GB DDR3L candidate topology, not a released memory BOM. Exact pinout, timing, package, lifecycle, availability, power, thermal and mechanical fit remain open. No complete schematic, verified footprints, routed PCB, Gerbers, drill files, final BOM or CPL exist. Manufacturing remains **NOT READY TO ORDER**.
