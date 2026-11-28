# OUTPOST
### Off-grid Utility & Portable Operations System Technology
**Stay Connected. Stay Prepared.**

OUTPOST is an experimental, open-source design for a rugged handheld field communications and situational-awareness device. The goal is to bring several useful tools into one portable unit: radio reception, a separate two-way VHF/UHF voice radio, off-grid LoRa messaging, GPS navigation with offline maps, and a field information dashboard.

The idea is not simply to put several radios in one case. OUTPOST is being designed as an integrated system in which each radio and sensor has a defined job, the user can understand what the device is doing, and safety-critical functions do not depend only on software.

> **Current status: Rev B engineering definition.** Requirements and circuit architecture are being developed, but there is no fabricated prototype and no validated complete hardware or firmware. The dimensions, battery life, RF output, map workflow, and software features described here are design goals or requirements unless explicitly identified as tested. The repository is not ready for PCB fabrication or assembly.

## Native ECAD project

The next native electrical design workflow is LibrePCB 2.1.1. The repository includes a
native project shell at [`hardware/librepcb/outpost-rev-b`](hardware/librepcb/outpost-rev-b).
It contains no selected components, net capture, board outline or manufacturing package
and must not be submitted for fabrication.

Run `python3 tools/check_librepcb_release.py` before any LibrePCB export or PCBWay upload.
The checker is fail-closed and holds the current project until the board has components,
controlled schematics/footprints, a real Edge.Cuts outline, clean ERC/DRC and complete
manufacturing outputs. Legacy KiCad files remain historical planning evidence only.

## Two repositories, one OUTPOST project

OUTPOST is maintained across **two separate but coordinated repositories**. They are intentionally not merged because they serve different purposes:

- **[OUTPOST — main engineering repository](https://github.com/Unstable-Python/OUTPOST):** the authoritative home for product requirements, hardware architecture, firmware requirements, safety rules, engineering status, and release decisions. If a feature or specification changes, this repository's documentation is the source of truth.
- **[OUTPOST Simulator — visual companion](https://github.com/Unstable-Python/Outpost_Simulator-):** the separate browser-based interface preview. It demonstrates how the planned radio menus, screens, controls, and workflows could look and behave. Its interactions are illustrative and do not implement or validate the underlying hardware or firmware.

The simulator should stay aligned with the main project's terminology, feature list, and design direction. When the planned product behavior changes, update the corresponding simulator screens and this cross-reference as appropriate. A simulator feature is not considered implemented in the real device just because it appears or can be clicked in the demo.

**Open the [live OUTPOST simulator](https://unstable-python.github.io/Outpost_Simulator-/)** to explore the visual concept. For simulator setup and its own development details, use the [simulator README](https://github.com/Unstable-Python/Outpost_Simulator-/blob/main/README.md).


Want to see the intended handheld interface instead of only reading about it? Open the **[OUTPOST interactive visual simulator](https://unstable-python.github.io/Outpost_Simulator-/)**. It provides a browser-based concept preview of how the device could look and how its screens may be organized.

The simulator is intended to help readers picture the proposed user experience before the physical device exists. It includes illustrative views for:

- **Home and status:** a central overview of device state and key indicators.
- **Offline map:** a preview of the mapping and location interface, including example GPS/location information.
- **Radio:** a visual concept for radio controls and receiver information.
- **Messages:** a preview of the messaging interface for the planned mesh system.
- **Field tools:** example navigation and field-awareness screens.
- **Settings:** a concept for device configuration and user preferences.

The simulator uses sample data and simulated interactions. It does not connect to radio hardware, receive or transmit RF, obtain a real GPS fix, load real offline map data, or provide working navigation or emergency communications. Screen layouts, labels, dimensions, colors, controls, and behavior are illustrative and may change as engineering decisions are validated. **It is not an exact rendering of the final product.**

For the actual engineering requirements and current development status, continue through this README and the linked project documents. The simulator has its own [README and setup instructions](https://github.com/Unstable-Python/Outpost_Simulator-/blob/main/README.md).

## 1. What OUTPOST is intended to be

Think of OUTPOST as a portable field information and communications hub. A person using it should be able to check their position on a locally stored map, receive and inspect supported radio signals, communicate by conventional VHF/UHF FM radio when authorized, and exchange short messages over a compatible LoRa mesh network.

The systems have different purposes:

- **Radio reception** helps the user explore and listen to supported radio signals. It is not the same thing as transmitting.
- **VHF/UHF FM radio** is the separate two-way voice-radio system. Its transmit function is intended for authorized operation only.
- **LoRa mesh** is a low-bandwidth data link for short text messages and optional data such as consent-based location updates. It is not a replacement for voice radio or internet service.
- **GPS and offline maps** show where the device is and provide map information when cellular service or internet access is unavailable, provided the needed map data was stored on the device beforehand.
- **Field-awareness software** is intended to bring navigation, device status, saved points, and selected public information together in one interface.

OUTPOST is not intended to replace emergency services, a certified personal locator beacon (PLB), or a satellite messenger. A radio link or mesh message may not reach anyone, and a map may not contain every road, trail, hazard, or recent change.

## 2. GPS location switching and offline maps

This is a central part of the intended OUTPOST experience. The device should not require the user to manually change the map region every time they travel into another area.

### Automatic mode: follow the device's real GPS position

In **Automatic** travel mode, the GNSS receiver (the GPS-positioning hardware) supplies the device's current position and an estimate of how accurate that position is. The map software uses that fix to identify which locally installed map zone contains the device. When the device moves into another zone, OUTPOST should automatically make that zone the active map.

For example, a user could download the map zones needed for a multi-county trip before leaving home. While travelling, OUTPOST would use GPS to recognize the current area and change to the corresponding installed map zone. The user would not have to stop and select a new county or region each time they cross a map-zone boundary.

The intended transition should be smooth:

1. OUTPOST reads the current GPS position and checks the fix quality.
2. It identifies the installed map zone that covers that position.
3. As the user approaches a boundary, it prepares the neighboring zone when that data is already stored on the device.
4. Once the position is reliably inside the next zone, it changes the active map data.
5. It preserves the user's map center as closely as possible, zoom level, selected waypoint, and active route so the map does not unnecessarily jump back to a default view.
6. It displays the active zone and makes the available offline coverage clear.

The map zones are local files, not live maps being downloaded while driving. Automatic switching can only use map areas that have already been installed. OUTPOST should never make an empty or missing area look like a fully mapped area.

### What happens at map boundaries or when GPS is unreliable

GPS positions can drift, become temporarily inaccurate, or disappear entirely. The map must not rapidly switch back and forth between neighboring zones because a noisy position is hovering near a boundary.

The planned zone manager therefore includes a stability check (often called boundary hysteresis or debounce). It should wait for a sufficiently reliable, stable position before changing zones. It should also show the age and estimated accuracy of the last fix.

If GPS is temporarily lost, OUTPOST should keep the last known position and active map visible, clearly label the position as stale, and show when it was last updated. It should not pretend that the old position is current. If the device reaches an area for which no map data is installed, it should clearly mark the offline coverage limit. It may show coordinates or a simple position grid, but it must not invent roads or map details.

### Manual and Fixed Location modes

Automatic mode is not the only option:

- **Automatic:** use the live GPS position to choose the active installed map zone. This is the normal travel mode.
- **Manual:** let the user choose a particular installed map zone instead of having GPS change it automatically.
- **Fixed Location:** keep the map and location-based region set to a chosen location. This is useful when the device is being used at a base, campsite, or other known location and the user does not want movement or a GPS change to select another region.

The interface should make the selected mode obvious. It should also distinguish the device's actual GPS position from a manually selected or fixed map region. Choosing a map region must not falsify the displayed GPS position.

### Map downloads and preparation

Offline maps must be downloaded or copied onto OUTPOST before they are needed. The intended software should let the user see which zones are installed, how much storage they use, their data/version date, and where coverage ends. Map packages should carry source attribution and license information. When connected to a suitable network, the user could install additional zones or updates; once installed, the map should remain usable without a network.

The same location framework is intended to support location-aware frequency or channel suggestions from a locally stored database. As the device moves between regions, the relevant regional suggestions may change with the active location. These are informational suggestions only: they do not guarantee reception, determine the user's radio privileges, or authorize transmission.

**Important:** Automatic GPS map-zone switching is a specified software behavior, not a completed or tested feature today. The GNSS hardware, map format, storage system, user interface, zone manager, and real-world boundary behavior still need implementation and testing.

## 3. Radio systems and how they work together

OUTPOST is intended to contain separate radio paths because receiving signals, transmitting voice, and sending mesh data are different jobs.

| System | What it is for | Important limits |
|---|---|---|
| SDR receive system | Tune across supported frequencies, inspect signal activity, listen where the mode and software support it, and potentially record when lawful. | Receive-only. The planned coverage uses separate HF and wideband paths and tunes sequentially; it does not capture the entire 100 kHz–6 GHz range simultaneously. |
| VHF/UHF FM radio | Conventional two-way FM voice communication on supported 2-meter and 70-centimeter amateur-radio frequencies. | Separate transmitter/receiver chain. The 15 W maximum is a design target, not a measured or verified output. Operator authorization and regional rules apply. |
| LoRa mesh radio | Exchange short text messages and, if enabled, small data updates with compatible mesh devices. | Separate low-data-rate radio. US design target is 902–928 MHz. Delivery, range, and availability are not guaranteed. |
| GNSS receiver | Provide position, time, and fix-quality information for maps and location features. | Position quality depends on satellite visibility and conditions; GNSS does not provide map data or internet access. |

### SDR: receiving and exploring radio signals

Software-defined radio (SDR) is a radio receiver whose tuning and signal-processing functions are controlled largely by software. It can help the user inspect a portion of the radio spectrum, tune to supported signals, view signal activity, and listen when the signal type and decoding software are supported.

The current Rev B direction uses two receive paths: an HF path from approximately 100 kHz to below 70 MHz, and a wideband SDR path from approximately 70 MHz to 6 GHz. OUTPOST is intended to tune between frequencies across those paths. That range does **not** mean it can record or monitor every frequency at once. Actual performance depends on filters, antennas, gain, bandwidth, software, interference, and validation.

### Separate VHF/UHF voice radio

The conventional FM voice radio is a separate subsystem from the wideband SDR receiver. The current US-oriented design targets the 144–148 MHz 2-meter band and 420–450 MHz 70-centimeter band, subject to applicable geographic and operating restrictions. A maximum conducted output of 15 W is a target for engineering evaluation, not a demonstrated specification.

A physical transmit inhibit is required so that receive-only operation is protected by hardware, not just by hiding a transmit button in the interface. Transmission must default to disabled during startup, reset, updates, and faults. The software must not treat a GPS position, frequency suggestion, or selected license profile as proof that a person is authorized to transmit.

### LoRa mesh messaging

LoRa is a radio technology suited to sending small amounts of data over a low-power radio link. A compatible mesh network can pass short messages between devices, sometimes through other participating nodes. OUTPOST is intended to use a dedicated LoRa radio for text messaging and store-and-forward behavior, separately from the VHF/UHF voice radio.

Store-and-forward means a message can be held for another delivery attempt when no route is available, rather than being treated as delivered immediately. The interface should distinguish queued, relayed, acknowledged, and failed messages. Mesh delivery is best-effort: terrain, distance, interference, congestion, regional limits, and the presence of other nodes all affect whether a message gets through.

## 4. Navigation and field-awareness features

The offline map and GPS foundation is intended to support more than just showing a moving dot.

### Position, tracks, and waypoints

The planned interface can show current coordinates, heading and other available position details, with the accuracy and age of the GPS fix visible. A breadcrumb feature is intended to record a user's path as timestamped position points. Users should be able to pause, resume, save, rename, export, and delete a track. Gaps or poor-accuracy sections should be identified rather than drawn as if the device knew exactly where the user travelled.

Waypoints are saved locations such as a trailhead, campsite, vehicle, rendezvous point, hazard, or other point of interest. The user should be able to create and manage these points and optionally set local arrival or departure alerts.

### Four-wheel-drive / off-road mode

A planned **4WD / Off-road profile** is intended for trail and vehicle-based travel. It should emphasize the breadcrumb track, heading, speed, distance, GNSS accuracy and fix age, elevation when available, battery reserve, and offline-map coverage. The user may mark trail junctions, hazards, obstacles, and vehicle locations. This profile is an information layout, not a vehicle-control system and not a guarantee that a route is legal, open, or passable. The interface must minimize interaction while driving; route changes and detailed controls should be handled while stopped.

### Breadcrumb recording and route recovery

Breadcrumb recording should save timestamped GNSS points locally, with configurable recording intervals and clear indicators for recording, paused, and stopped states. Users should be able to pause/resume, save, rename, review, export, and delete tracks. Track segments with missing or poor-quality fixes must be shown as gaps or uncertain sections, not fabricated straight-line certainty. A saved breadcrumb may help a user retrace a route, but it is not a safety guarantee and should not replace current map, terrain, weather, or access checks.

### Companion / convoy follow mode

A future **Companion Follow** feature may show the last shared position of a selected, consenting companion device during a group drive or hike. It must rely on an explicit pairing or sharing relationship and timestamped location updates—not proximity alone, passive observation, or an inference that an unknown person is following the user. The display should show the companion's last update time, location accuracy when available, and whether the position is current, stale, queued, or unavailable. Each participant must be able to stop sharing, and the user must be able to remove a companion. No hidden tracking or identification of nearby people is intended.

### Off-road and backcountry use

A proposed Off-road profile is intended to emphasize the breadcrumb trail, heading, GPS accuracy, speed, distance, elevation when available, and battery status. It may support user-marked trail features and hazards. It must not claim that an unmapped trail is safe or passable, or that every mapped road or trail is legally accessible. The interface should avoid requiring a driver to interact with the screen while moving.

### Optional location sharing

The design includes optional sharing of a user's position with selected contacts over a supported connection or mesh network. Sharing must be explicitly enabled by the user, with visible status, chosen recipients, duration, and precision. It should be possible to stop sharing, and delayed mesh updates must be labelled with their original timestamps. Location sharing is not intended to be hidden or enabled without consent.

### Public incident and road information

A proposed map layer may display publicly released road closures, official emergency-management notices, and other non-sensitive public incident information. Each item should identify its source and publication or update time, and stale cached information should be labelled as old. This is not intended to track individual police officers, patrol routes, tactical positions, or non-public dispatch activity.

### Weather, APRS, and other information

Weather-radio reception and alerts, APRS receive support, environmental sensors, an offline reference library, and emergency check-in tools are areas of investigation or proposed development. Their presence in project planning does not mean they are implemented, supported by the final hardware, or validated. Any emergency check-in must show whether a message is queued, acknowledged, or failed; OUTPOST cannot guarantee that help will receive it.

## 5. User interface and physical design

The current product direction is a rugged vertical handheld-radio form with a 2.8-inch touchscreen and essential physical controls. The screen is intended to bring together radio controls, map/navigation information, messages, and device status. Physical buttons, a rotary control, and audio controls are intended to make important functions usable without relying entirely on the touchscreen.

The design goal is one integrated main circuit board rather than a collection of plug-in compute and radio daughterboards. This makes electrical integration, heat management, RF isolation, repairability, and physical layout important engineering challenges. The enclosure is still a planning concept and must be checked against the actual battery, display, PCB, connectors, insulation, antennas, and heat-spreading requirements.

## 6. Current Rev B engineering direction

The following values describe the current design baseline. They are not proof that the complete device has been built or tested.

- **Enclosure planning envelope:** approximately 180 × 100 × 65 mm external. This is a temporary CAD planning envelope, not a frozen production dimension.
- **Display:** 2.8-inch touchscreen target, with physical controls retained.
- **Main board:** one integrated main PCB; complete native CAD capture and PCB validation remain outstanding.
- **Battery:** removable 4S2P lithium-ion pack under evaluation, using eight 21700 cells in the selected baseline. A qualified battery-pack assembly and complete protection design are required; no finished pack has been validated.
- **Runtime:** 72 hours is a normal field-use goal with intermittent transmission, not continuous transmitting. It is not a measured runtime. Actual runtime depends on display use, receive activity, mapping, mesh traffic, transmit duty cycle, temperature, and battery performance.
- **USB-C power input:** up to 60 W (20 V at 3 A) is the design input target. This is not a promise that the battery charges at 60 W; the charging circuit, battery limits, thermal conditions, and power sharing determine the actual charge rate.
- **Transmit output:** 15 W maximum is an engineering target for the separate VHF/UHF radio, not a verified result.

Component names and circuit choices are maintained in the hardware engineering documents and may change as datasheets, supplier information, CAD review, and bench testing resolve open questions. A candidate part is not automatically a qualified production component.

## 7. What exists today, and what still needs to happen

The project has progressed beyond a general concept: Rev B requirements, a system architecture, circuit-level planning documents, a preliminary component down-select, battery and power analysis, and safety requirements have been documented.

However, the complete device is not built. In particular:

- There is no fabricated OUTPOST prototype.
- The complete hardware design has not passed electrical, RF, thermal, battery, or mechanical validation.
- A complete electrically verified native KiCad schematic and routed PCB are not available.
- There are no released Gerbers, drill files, assembly files, or final approved manufacturing bill of materials.
- The firmware features described above—including automatic GPS map-zone switching—are requirements and planned behavior, not validated device capabilities.
- The 15 W RF output, 72-hour runtime, charging performance, receiver performance, and enclosure fit have not been demonstrated on a finished unit.

The current manufacturing state is **HOLD — NOT READY TO ORDER**. Do not order a PCB or assemble a battery pack based only on the current planning documents. The [project status document](STATUS.md) is the source of truth for current engineering progress and open release gates.

## 8. Safety, legal operation, and privacy

OUTPOST is an experimental project. Its interface and feature set must not be mistaken for permission to transmit or a guarantee that a communication will work.

- Transmit only when properly authorized and only on frequencies, with emissions and power, permitted by the rules that apply to the operator and location.
- A displayed frequency, regional preset, GPS position, or license profile does not grant operating privileges.
- The transmitter must have an independent hardware inhibit and must default to disabled during boot, reset, update, and fault conditions.
- Never connect a transmitter output directly to the SDR receiver input. RF testing requires appropriate test equipment, isolation, and a suitable dummy load.
- Do not decrypt encrypted communications or bypass access controls.
- Use properly protected battery and charging hardware. Never bypass battery protection or temperature monitoring.
- GPS tracks, saved places, messages, and shared locations can be sensitive. Recording and sharing must be user-controlled, visible, and removable.
- OUTPOST is not a certified emergency beacon, satellite communicator, or guaranteed emergency communications device.

See [SAFETY.md](SAFETY.md) before hardware or transmit-related work.

## 9. Repository guide

These documents provide the deeper engineering and development detail:

- [STATUS.md](STATUS.md) — current project state, completed engineering documentation, open validation work, and manufacturing hold.
- [ROADMAP.md](ROADMAP.md) — intended development phases and acceptance goals.
- [HARDWARE.md](HARDWARE.md) — hardware architecture and design information.
- [SAFETY.md](SAFETY.md) — electrical, RF, battery, operating, and privacy safety requirements.
- [CONTRIBUTING.md](CONTRIBUTING.md) — how to contribute changes and reviews.
- [OUTPOST Field Intelligence System requirements](firmware/OUTPOST-FIELD-INTELLIGENCE-SYSTEM.md) — detailed proposed behavior for offline maps, automatic zone switching, breadcrumbs, off-road use, location sharing, mesh messaging, and public information layers.
- [Rev B requirements freeze](hardware/REV-B-REQUIREMENTS-FREEZE.md) — current functional and engineering requirements.
- [Selected Rev B prototype baseline](hardware/REV-B-SELECTED-PROTOTYPE-BASELINE.md) — current evaluation baseline for enclosure, battery, and system architecture.

## 10. Development approach

OUTPOST should be developed and verified in stages. First, the requirements and interfaces must be made precise. Individual power, battery, RF, receiver, GNSS, map-storage, and user-interface subsystems then need to be implemented and tested independently. After that, the subsystems can be integrated, checked for interference and thermal problems, and tested in a complete enclosure. Features should only be called complete when their acceptance tests have been performed and the results documented.

Research, software prototypes, hardware review, documentation, and carefully controlled testing are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SAFETY.md](SAFETY.md) before proposing hardware or transmit-related changes.

**OUTPOST — Off-grid Utility & Portable Operations System Technology**  
**Stay Connected. Stay Prepared.**
