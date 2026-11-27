# OUTPOST Firmware and One-Click Web-Flashing Requirements

**Revision:** Rev B firmware architecture baseline  
**Status:** Requirements and architecture; no production firmware or flasher is implemented yet.

## User experience goal

The desired update flow is:

1. User opens the official OUTPOST firmware page in a supported browser.
2. User connects the radio to a computer with a data-capable USB-C cable.
3. User presses **Connect OUTPOST** and selects the device in the browser's device chooser.
4. The page detects the hardware/bootloader and displays the installed version and available compatible release.
5. User presses **Flash / Update** once.
6. The page transfers the signed firmware, verifies it, and reports success or a recoverable error.
7. Device reboots, performs self-checks and reports the new version.

The browser must not silently select or access a USB device; the user explicitly grants access through the browser's chooser. The UI should make the process feel like one-click updating after connection and confirmation.

## Important platform limitation

A browser flasher cannot be promised to work on every browser and phone. WebUSB/WebSerial support depends on browser, operating system, USB descriptors, bootloader protocol and security policy. The first supported target should be a desktop Chromium-based browser (Chrome or Edge) with a direct USB data connection. Safari on iPhone/iPad must not be advertised as supported unless a tested native/app-based path is implemented. Provide a signed downloadable firmware package and documented recovery path as fallback.

## Firmware architecture requirements

### Boot and recovery
- Use a dedicated, minimal recovery bootloader separate from the main application.
- Prefer dual-image / A-B update slots where the selected compute platform supports them.
- Never erase the only known-good bootable image before the new image has been fully transferred and verified.
- Verify firmware authenticity with a public-key signature embedded in the trusted boot chain; verify integrity with a cryptographic hash.
- Enforce hardware/product identity, board revision and minimum bootloader version compatibility before writing.
- Support interrupted-transfer recovery, power-loss recovery and rollback to the previous known-good image.
- Provide a documented physical recovery sequence using USB-C and a tactile boot/recovery control.
- Keep a read-only factory recovery image or equivalent immutable recovery mechanism where feasible.

### Web flasher
- Host the flasher on the official OUTPOST project site using HTTPS.
- Use WebUSB or WebSerial only after the processor and bootloader protocol are selected and browser support is verified.
- Ask for device selection through the browser's native permission chooser; do not request broad or silent device access.
- Identify the board by USB VID/PID plus a signed device identity / bootloader handshake, not VID/PID alone.
- Show device model, hardware revision, current firmware, target firmware and release notes before flashing.
- Select only firmware images signed for that exact hardware revision and board configuration.
- Verify signature and hash before installation; verify the written image after transfer when the bootloader supports it.
- Show clear progress, transfer speed, stage, and actionable error/recovery instructions.
- Never report success until the device confirms image verification and successful boot.
- Do not allow browser firmware upload to bypass the physical TX inhibit or enable transmit by default.

### Device firmware and user interface
- Safe first boot: receive-only state, transmitter hardware inhibit asserted, no PTT activation.
- First-run setup wizard for region, time, GNSS, display, audio, receiver configuration and user preferences.
- Hardware self-test for power rails, storage, display, controls, audio, GNSS, LoRa and available RF paths.
- Clearly identify missing or failed subsystems rather than silently presenting them as operational.
- Preserve user settings, channel lists and maps across normal firmware updates; provide explicit backup/restore and factory-reset controls.
- Separate firmware version, hardware revision, RF calibration data and user configuration.
- Protect calibration and regulatory configuration from accidental overwrite.
- Provide offline/manual update support for field use where network access is unavailable.
- Keep update logs sufficient to diagnose failed updates without collecting unnecessary personal data.

## Hardware provisions that must be included in the PCB design

- USB-C data-capable connection to the selected compute/bootloader interface; USB-C power-only wiring is insufficient.
- Boot/recovery entry mechanism that can be actuated without a working touchscreen.
- Reset control and accessible test pads for USB data, reset, boot, power rails and serial/debug console.
- ESD protection on exposed USB data and connector lines.
- Stable power path during update; firmware updater must check battery/USB power before writing.
- If the compute platform has a separate radio-control MCU, provide a defined, versioned update path for it too. Do not assume updating the main SoC updates every controller.
- Physical TX inhibit remains an independent hardware circuit, unaffected by bootloader, firmware, browser or configuration state.

## Release and security process

- Produce reproducible firmware builds where practical.
- Sign release images offline using a protected release key; never store the signing private key in the public repository or web server.
- Publish a signed manifest containing model, board revision, version, image size, hash, release channel and minimum bootloader.
- Support stable and test channels, with stable selected by default.
- Reject unsigned, corrupted, downgraded or wrong-board images unless a documented authenticated recovery process explicitly permits recovery.
- Test interrupted USB transfer, unplugging, low battery, power loss, corrupted image, wrong board revision and rollback.
- Publish release notes and known issues for every firmware release.

## Implementation sequence

1. Select the compute SoC and any required control MCU.
2. Confirm boot ROM, secure boot, recovery and A/B update capabilities from vendor documentation.
3. Freeze USB-C data topology, boot/recovery controls, VID/PID strategy and debug access in the schematic.
4. Build a minimal bootloader and serial/USB device identification prototype on evaluation hardware.
5. Implement signed firmware package format and compatibility manifest.
6. Implement the web flasher against the actual bootloader protocol.
7. Add progress/error UI, post-flash health check and rollback.
8. Integrate application firmware, configuration migration and subsystem self-tests.
9. Test on each advertised browser/OS combination and publish a compatibility matrix.
10. Validate the update and recovery flow on production-representative OUTPOST hardware before claiming plug-and-play support.

## Acceptance tests

- First-time user can connect a supported device, select it in the browser, and update without installing a vendor flashing utility.
- Wrong hardware revision and unsigned/corrupt firmware are rejected.
- Disconnecting USB or losing power during transfer does not brick the device.
- A failed first boot rolls back to the previous valid image.
- User settings survive a normal update.
- Recovery is possible with tactile controls if the display/application is unusable.
- Device remains receive-only after update until the user deliberately changes authorized operating configuration; firmware cannot defeat physical TX lockout.
- Browser/OS support claims match tested combinations.

## Decisions intentionally deferred

The exact web transport (WebUSB vs WebSerial), bootloader, firmware format, processor family, secure-boot implementation and A/B storage layout cannot be finalized until the compute SoC and control architecture are selected. This is a hardware selection dependency, not a reason to omit firmware planning now.
