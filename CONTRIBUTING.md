# Contributing to OUTPOST

Thanks for your interest in OUTPOST. Contributions are welcome across research, software, hardware, testing, documentation, and usability.

## Before contributing

- Read [README.md](README.md), [ROADMAP.md](ROADMAP.md), [HARDWARE.md](HARDWARE.md), and [SAFETY.md](SAFETY.md).
- Check existing issues and discussions before starting substantial work.
- Keep proposals modular and testable.
- Distinguish measured results from assumptions or goals.

## Good first contributions

- Research compute boards and benchmark results.
- Prototype a simple touchscreen interface.
- Evaluate SDR receive software and document supported hardware.
- Research offline map formats and data licensing.
- Compare Meshtastic-supported LoRa modules for the intended region.
- Document GPS, audio, or power subsystem options.
- Improve setup instructions and test procedures.

## Hardware proposals

Include exact manufacturer and part number, operating voltage/current, interface, dimensions, thermal requirements, antenna/RF considerations, licensing or regulatory constraints, and source links. Mark unverified claims clearly.

Do not propose transmitter integration without addressing RF isolation, filtering, hardware PTT inhibit, safe test methods, and applicable operating rules.

## Software contributions

- Keep hardware-specific functionality behind clear interfaces where practical.
- Document dependencies and supported platforms.
- Avoid collecting or transmitting location and radio activity data without clear user control.
- Do not add decryption or access-control bypass functionality.
- Include reproducible test steps for new features.

## Issues and pull requests

When reporting a bug, include:
- Hardware and revision
- Operating system and software version
- Steps to reproduce
- Expected and actual behavior
- Logs or measurements with private information removed

For feature proposals, explain the user need, alternatives considered, dependencies, risks, and how success would be tested.

Be respectful, constructive, and transparent about uncertainty. OUTPOST is an evolving open-source project; technical review and safety come before feature count.
