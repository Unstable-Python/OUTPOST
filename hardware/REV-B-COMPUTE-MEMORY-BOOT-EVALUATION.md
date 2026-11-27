# OUTPOST Rev B — Compute Memory and Boot Component Evaluation

**Date:** 2026-11-27  
**Status:** reference-based candidate evaluation; exact orderable BOM not released.

## 1. Zynq package gate

AMD's Zynq-7000 package/pinout documentation lists XC7Z035 in FBG676, FFG676 and FFG900 families (with corresponding FBV/FFV variants). FBG676/FFG676 are the first packages to evaluate for OUTPOST; FFG900 is a fallback only if required I/O/GT resources or escape routing cannot be met in 676. The package must be chosen from the exact device/package pinout, not by package size alone.

**Current working direction:** evaluate XC7Z035 in FBG676 first, then compare FFG676 on thermal/assembly/availability and pin compatibility. Do not place the footprint or order the SoC until the exact speed grade, temperature grade, package suffix, silicon revision and distributor lifecycle are checked. AMD package documentation confirms the Z-7035 package family options. (AMD UG865.)

## 2. DDR3L memory candidate

Analog Devices' ADRV9361-Z7035 reference implementation uses:
- Two Micron MT41K256M16HA-125 DDR3L devices.
- 256M × 32-bit total organization = 1 Gbit? Correction: 256M words × 32 bits = 8 Gbit = 1 GB.
- 1.35 V SSTL-compatible interface.
- Up to 1,066 MT/s.
- Fly-by command/address topology with length matching that compensates for the XC7Z035-FBG676 package flight times.

This is a strong known-working architecture precedent, not an automatic OUTPOST BOM choice. The exact Micron ordering suffix, temperature grade, package, lifecycle, current availability and suitability for the selected XC7Z035 package must be checked. If that exact part is unavailable or unsuitable, select a currently orderable DDR3L alternative with matching density, x16 organization, speed grade, voltage and timing.

**Provisional schematic baseline:** 2 × x16 DDR3L devices, 1 GB total, connected to the Zynq hard PS DDR controller. Keep as provisional until supply and package pinout verification.

Follow AMD UG933/UG586 for topology, byte lanes, DQ/DQS grouping, VREF/VTT, termination, trace length matching and impedance. Do not copy reference-board trace lengths or resistor values without recalculating for OUTPOST's stack-up and package.

## 3. QSPI boot storage candidate

The ADRV9361-Z7035 reference platform uses 256 Mbit QSPI flash. Use 256 Mbit as the initial capacity target for the OUTPOST boot-flash evaluation.

Select a NOR flash only after verifying:
- Zynq BootROM-supported QSPI mode, voltage and timing.
- Supported density and addressing mode.
- Quad-enable/configuration behavior.
- Secure-boot image support and key provisioning approach.
- Temperature rating, endurance, retention and lifecycle.
- Exact package footprint and current distribution availability.

Reserve flash layout for boot image/FSBL, FPGA bitstream, Linux kernel, device tree, root filesystem or recovery image, A/B update metadata and persistent settings. 256 Mbit may be insufficient for two full Linux/rootfs slots depending on the selected image; calculate real image sizes before locking capacity. Consider larger QSPI or separate eMMC only if the selected boot topology and board area support it.

## 4. Evidence and architecture implications

- AMD UG865 confirms XC7Z035 package options including FBG676, FFG676 and FFG900.
- Analog Devices ADRV9361-Z7035 documentation confirms a working XC7Z035 + AD9361 architecture with DDR3L and QSPI.
- Its published module is 100 × 62 mm, uses a 1 GB DDR3L interface and 256 Mbit QSPI, and reports typical module power below 5 W. These are reference-platform figures, not a guarantee for OUTPOST.
- The reference's 100 × 62 mm module dimension is a warning: OUTPOST's handheld internal board area may be substantially smaller. The compute/RF layout and actual enclosure stack must be validated before selecting a large package.

## 5. Immediate schematic-entry tasks

1. Obtain the exact XC7Z035 package pinout and select the smallest viable 676 package variant after I/O-bank allocation.
2. Generate a PS DDR pin map from AMD documentation; verify all dedicated DDR pins and bank voltages.
3. Evaluate the Micron 2 × x16 DDR3L reference parts against current lifecycle/stock; choose exact manufacturer part numbers.
4. Calculate DDR termination, VTT/VREF and decoupling for the actual stack-up and memory.
5. Select QSPI NOR by exact part number and prove boot/secure-boot behavior on a Zynq-7000 evaluation platform.
6. Define image sizes and power-fail-safe update layout; prototype browser update and recovery before PCB freeze.
7. Complete AMD power estimation and rail sequencing for the exact XC7Z035 orderable part.
8. Run placement feasibility against the actual internal enclosure dimensions, not the external housing envelope.

## 6. References

- AMD UG865 package and pinout: https://docs.amd.com/r/en-US/ug865-Zynq-7000-Pinout
- AMD UG933 PCB design guide: https://docs.amd.com/v/u/en-US/ug933-Zynq-7000-PCB
- AMD UG585 Zynq-7000 technical reference manual: https://docs.amd.com/r/en-US/ug585-zynq-7000-SoC-TRM
- Analog Devices ADRV9361-Z7035 introduction: https://developer.analog.com/docs/system-level/solutions/reference-designs/adrv9361z7035/introduction.html
- Analog Devices ADRV9361-Z7035 electrical specifications: https://developer.analog.com/docs/system-level/solutions/reference-designs/adrv9361z7035/electrical-specifications.html

## 7. Release status

No exact DDR3L or QSPI manufacturer part number is approved yet. No complete schematic, verified footprints, routed PCB, Gerbers, drill files, final BOM or CPL are produced by this evaluation. Manufacturing remains **NOT READY TO ORDER**.
