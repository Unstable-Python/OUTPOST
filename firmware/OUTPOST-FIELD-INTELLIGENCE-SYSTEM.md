# OUTPOST Field Intelligence System (OFIS)
## Firmware feature requirements and implementation guide

**Status: proposed requirements only — not implemented or validated firmware.**

OFIS is the modular field-awareness layer for OUTPOST. It combines offline navigation, position history, user-controlled location sharing, off-grid messaging, environmental sensing, and a situational-awareness map. Each subsystem must work independently and degrade gracefully when sensors, data sources, storage, or radio links are unavailable.

## 1. Offline map and automatic zone manager

### Required behavior
- Store map data locally and remain fully usable without cellular service or internet.
- Use GNSS position to select the correct installed map zone automatically.
- Preserve map center, zoom, active waypoint, and route while transitioning between zones.
- Preload adjacent zones before reaching a boundary; avoid blocking the map UI during storage reads.
- Show zone name, installed coverage, data age, and storage use.
- Permit manual zone selection, pinned/favorite zones, and a fixed-location mode.
- Never silently imply that an area is mapped when its tiles are missing. Show a clear offline-coverage boundary and offer a list of zones to install when connected.
- Handle poor GNSS accuracy by retaining the last reliable fix, displaying its age/accuracy, and avoiding rapid zone oscillation. Use a configurable boundary hysteresis/debounce.
- Map packages need versioning, checksums, source attribution, and license metadata.

### Zone-selection state flow
1. Obtain a GNSS fix and its accuracy estimate.
2. Match the fix to installed zone coverage.
3. If confidently inside another zone, switch the active zone while retaining navigation state.
4. If near a boundary, prefetch adjacent installed zone data and wait for a stable fix.
5. If the fix is stale or unavailable, keep the last zone and clearly mark the position stale.
6. If no local map covers the position, show the position on a simple grid/coordinate view rather than inventing map detail.

## 2. Breadcrumb trail and trip recording

- Record timestamped GNSS points locally with configurable sampling by time, distance, movement, or battery mode.
- Show the current trip as a line on the map, with start time, elapsed time, distance, and optional elevation profile.
- Pause, resume, save, rename, export, and delete tracks.
- Support privacy controls: recording off by default until enabled, visible recording indicator, retention settings, and one-action deletion.
- Mark gaps and low-accuracy segments; do not draw misleading straight lines through missing data.
- Allow a saved track to be followed back, with clear indication that it is a guide and not a guarantee of safe passage.

## 3. Off-road / four-wheel-drive mode

- Add an optional **Off-road** activity profile for trail and backcountry use.
- Display breadcrumb trail, heading, GNSS accuracy, speed, distance, elevation, and remaining battery.
- Support user-created trailheads, gates, obstacles, water crossings, hazards, campsites, and recovery points.
- Allow a driver/passenger to mark a point quickly using a physical button or a large on-screen control.
- Provide configurable off-route distance alerts relative to a user-selected track; do not assume every mapped road or trail is legally accessible.
- Keep the map readable in sunlight and while wearing gloves; avoid requiring interaction while driving.
- Do not provide turn-by-turn guidance on unmapped terrain or claim a trail is safe/passable.

## 4. Location sharing and follow-me awareness

- Share the user's position only when the user explicitly enables sharing and selects recipients, duration, and precision.
- Show sharing status prominently, with pause/stop controls and an automatic expiry.
- Prefer direct peer-to-peer or supported mesh delivery; queue updates when offline and deliver later with their original timestamps.
- Display each contact's last received position, timestamp, and reported accuracy; visibly distinguish live, delayed, and stale positions.
- Support optional group rendezvous points and user-defined arrival notifications.
- Do not infer that a person is following the user solely because their position is nearby or moving in a similar direction. If the user enables a proximity/trail-overlap aid, label it as a low-confidence observation, show the time window and uncertainty, and require human interpretation.
- Never secretly track a contact, bypass consent, or expose a person's location to other users without authorization.

## 5. Offline mesh networking and store-and-forward messages

- Integrate a dedicated, regionally compliant LoRa/mesh subsystem; keep it separate from the VHF/UHF voice-radio path.
- Support text messages, acknowledgements, message IDs, duplicate suppression, hop limits, expiry/TTL, and delivery state.
- Queue outgoing messages when no route is available and retry with bounded backoff.
- Store incoming messages for later viewing; preserve sender, timestamp, route metadata where available, and whether a timestamp is device-reported or locally received.
- Provide optional group channels and user-approved location beacons.
- Encrypt private messages end-to-end where the chosen protocol and hardware support it; make key setup, recovery limitations, and group membership explicit.
- Expose link quality and queue state without promising delivery. Mesh delivery is best-effort and can fail due to terrain, interference, congestion, or node availability.
- Enforce regional frequency, duty-cycle, bandwidth, and power limits in the radio configuration. Do not add automatic retransmission behavior that violates local rules.

## 6. Public safety and police / incident map layer

### Intended scope
Provide a situational-awareness overlay for **publicly released, non-sensitive incident and road-condition information**. This is not a police tracker, scanner-derived officer locator, or tactical dispatch feed.

### Permitted data sources and display
- Use official public agency feeds, public road-closure/traffic alerts, public emergency-management notices, and clearly identified user-submitted reports.
- Show broad incident or closure areas when exact coordinates are not officially published or are not appropriate to display.
- Each marker must include source, category, report/publication time, last refresh time, and a confidence/status label such as **official notice**, **community report**, or **unverified**.
- Automatically expire or downgrade stale reports; never present an old report as a live event.
- Distinguish confirmed road closures, public event notices, hazards, and general incident reports from one another.
- When offline, show only cached notices with their original timestamps and a visible **offline / last updated** indicator.
- Permit users to hide categories, report corrections, and disable the layer entirely.

### Safety and privacy boundaries
- Do not scrape, infer, or publish live individual officer locations, patrol routes, tactical positions, or non-public dispatch information.
- Do not derive police presence from scanner audio or attempt to identify/track individual officers.
- Do not predict where law enforcement will move or provide route advice intended to evade police.
- Do not expose private addresses or personal information from user reports. Moderate reports and suppress precise locations where they could endanger people.
- Phrase reports neutrally: an alert indicates a published incident or reported activity, not proof of wrongdoing or danger.

### Example map marker
`Public road incident · Official notice · Updated 14:32 · Area-level location · Expires 16:32`

## 7. Waypoints, points of interest, and geographic alerts

- Create, edit, categorize, import, export, and share user-controlled waypoints.
- Support named rendezvous points, vehicle locations, trailheads, campsites, hazards, and resources.
- Allow user-defined geofences with entry/exit notifications, configurable radius, and a clear on/off control.
- Avoid continuous background location sharing unless separately enabled.
- Keep alerts local by default; sharing an alert requires explicit user action.

## 8. Environmental sensors and field dashboard

Potential sensors, subject to board space, power, calibration, and validation:
- Digital compass / magnetometer for heading.
- Barometer for pressure trend and estimated altitude changes.
- Temperature and humidity sensors for local ambient readings.
- GNSS altitude and speed, with source and accuracy clearly identified.

The dashboard may show GNSS fix/accuracy, heading, altitude, pressure trend, battery state, radio mode, signal/link quality, mesh queue, and nearby consenting nodes. Sensor readings must be labelled as estimates where appropriate and must not be presented as certified weather or safety instruments.

## 9. SDR spectrum awareness

- Provide receive-only spectrum visualization and signal-strength observations where supported by the installed SDR.
- Label center frequency, span, sample rate, gain, and hardware limitations.
- Keep recordings and location tagging under explicit user control.
- Do not imply that an observed signal identifies a person, agency, or activity without a reliable and lawful source.
- Keep the SDR receive path isolated and protected from transmitter output; validate RF coexistence before integration.

## 10. Emergency tools and offline reference library

- Provide an optional user-triggered check-in / distress message containing only the information the user chooses to share.
- Show whether the message is queued, relayed, acknowledged, or failed; never label an unacknowledged alert as delivered.
- Include locally stored first-aid, field manuals, emergency contacts, and preparedness references with source/version metadata.
- Make clear that OUTPOST is not a certified PLB, satellite messenger, or guaranteed emergency service.
- Voice notes may be recorded locally with an obvious recording indicator, storage limit, and delete/export controls.

## 11. Power-aware operation

- Offer configurable profiles such as Normal, Navigation, Mesh Standby, and Low Power.
- Reduce GNSS sampling, display brightness, sensor polling, and background map work according to the selected profile.
- Never silently disable a user-requested distress/check-in operation because of a power profile.
- Show estimated remaining runtime only after measured subsystem power data exists; label early estimates as experimental.
- Log battery and thermal faults, and shut down subsystems safely when required by validated hardware limits.

## 12. Firmware architecture

Keep modules behind stable interfaces so features can be developed and tested separately:

- `gnss_service`: position, time, fix quality, and accuracy.
- `map_store`: offline map packages, indexing, checksums, and attribution.
- `zone_manager`: zone matching, hysteresis, adjacent-zone preloading, and fallback.
- `track_recorder`: breadcrumb sampling, persistence, export, and retention.
- `navigation_ui`: map, compass, route, waypoint, and off-road presentation.
- `location_sharing`: consent, recipient lists, expiry, precision, and presence state.
- `mesh_transport`: transport abstraction, queue, acknowledgements, TTL, and retry policy.
- `incident_feed`: approved public sources, cache, timestamps, expiry, and report moderation.
- `sensor_service`: compass, barometer, temperature, and humidity with calibration metadata.
- `sdr_service`: receive-only spectrum and signal observations.
- `emergency_service`: user-triggered check-in/distress workflow and delivery state.
- `power_manager`: profiles, telemetry, thermal limits, and graceful shutdown.
- `privacy_manager`: permissions, visible status, retention, and data deletion.

All modules must expose health/error state and operate without blocking the main UI. Store data in versioned formats with migration tests. Provide mock GNSS, mesh, sensor, and incident-feed providers for repeatable testing.

## 13. Acceptance tests before calling features complete

1. Cross a map-zone boundary with no internet: map switches without losing route, waypoint, or position context.
2. Lose GNSS: last fix remains visible with age/accuracy and the zone does not oscillate.
3. Reach an unmapped area: UI clearly indicates missing coverage.
4. Record a breadcrumb trip, pause/resume, reboot, and recover the saved track.
5. Run off-road mode with simulated poor GNSS and verify uncertainty is visible.
6. Share location only after consent; verify expiry and stop controls.
7. Verify a nearby contact is never labelled as following the user based only on proximity.
8. Send a mesh message with no route, restore a route, and verify queue/acknowledgement behavior without duplicates.
9. Load official incident notices and community reports; verify source labels, timestamps, stale expiry, and offline cache behavior.
10. Verify the incident layer does not expose individual officer positions, patrol routes, or non-public dispatch data.
11. Verify geofence and environmental alerts remain local unless the user explicitly shares them.
12. Measure battery consumption and thermal behavior under each profile on real hardware.

## 14. Development priority

**Phase 1 — foundation:** GNSS abstraction, offline map storage, automatic zone manager, breadcrumbs, waypoints, and privacy controls.

**Phase 2 — field operations:** off-road profile, heading/altitude sensors, local dashboard, and saved tracks.

**Phase 3 — connectivity:** mesh messaging, store-and-forward queue, acknowledgements, and consent-based location sharing.

**Phase 4 — public information:** official public incident/road-alert layer with timestamps, caching, expiry, and source labels.

**Phase 5 — advanced modules:** SDR spectrum display, offline reference library, voice notes, geofences, and power optimization.

**Implementation note:** These are firmware requirements and design guidance. They do not mean the features are implemented, the selected hardware supports them, or any data provider/API is available. Hardware interfaces, map-data licensing, public-feed availability, privacy/security review, regional radio compliance, and field tests remain required.
