# OUTPOST Rev B — Compute Memory and Boot Component Evaluation

**Date:** 2026-11-27  
**Status:** reference-based candidate evaluation; exact orderable BOM not released.

## 1. Zynq package gate

AMD's Zynq-7000 package/pinout documentation lists XC7Z035 in FBG676, FFG676 and FFG900 families (with corresponding FBV/FFV variants). FBG676/FFG676 are the first packages to evaluate for OUTPOST; FFG900 is a fallback only if required I/O/GT resources or escape routing cannot be met in 676. The package must be chosen from the exact device/package pinout, not by package size alone.

**Current working direction:** evaluate XC7Z035 in FBG676 first, then compare FFG676 on thermal/assembly/availability and pin compatibility. Do not place the footprint or order the SoC until the exact speed grade, temperature grade, package suffix, silicon revision and distributor lifecycle are checked. AMD package documentation confirms the Z-7035 package family options. (AMD UG865.)

## 2. DDR3L memory candidate

Analog Devices' ADRV9361-Z7035 reference implementation uses two Micron MT41K256M16HA-125 DDR3L x16 devices. Two 4-Gbit x16 devices provide 8 Gbit total = 1 GB. The reference design uses a 1.35 V DDR3L interface and a fly-by command/address topology.

**Supply-chain correction:** the exact MT41K256M16HA-125:E listing checked at DigiKey is marked **OBSOLETE**. DigiKey identifies **MT41K256M16TW-107:P** as a direct substitute and showed 8,362 units listed at the time of review. The TW-107 part is therefore the current procurement candidate to evaluate, not the HA-125 reference part. The listing is not proof of long-term supply, manufacturer lifecycle, or electrical interchangeability in OUTPOST; obtain the current Micron datasheet and validate speed-bin, voltage, timing, package, temperature grade and controller compatibility before approval.

**Provisional schematic baseline:** 2 × x16 DDR3L devices, 1 GB total, connected to the Zynq hard PS DDR controller. Keep as provisional until the exact TW-107 datasheet, package pinout, timing budget and supply status are checked.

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

DDR3L reference part MT41K256M16HA-125 is obsolete in the checked DigiKey listing; MT41K256M16TW-107:P is a current direct-substitute candidate requiring datasheet validation. No DDR3L or QSPI manufacturer part number is approved yet. No complete schematic, verified footprints, routed PCB, Gerbers, drill files, final BOM or CPL are produced by this evaluation. Manufacturing remains **NOT READY TO ORDER**.


## 8. Compute architecture update — 2026-11-27

The primary compute candidate is now **XC7Z020 / CLG400** for resource and power evaluation; XC7Z035 is retained only as a fallback if an actual HDL utilization/timing report demonstrates that the smaller part is insufficient. The CLG400 package is 17 × 17 mm. AMD's official Zynq-7000 pinout matrix lists XC7Z020 in CLG400 and CLG484, not the 676 packages used by XC7Z035.

The DDR3L reference design for XC7Z020 is different from the ADRV9361-Z7035 layout. AMD's ZC702 evaluation board demonstrates an XC7Z020 with a 32-bit DDR3 interface. Its exact pinout, topology and termination must be adapted only after the OUTPOST package, memory devices and stack-up are frozen.

Do not carry the XC7Z035 FBG676 pin map, DDR trace constraints or package escape assumptions into an XC7Z020 CLG400 design.
