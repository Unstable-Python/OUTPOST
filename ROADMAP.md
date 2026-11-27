# OUTPOST Development Roadmap

**Current phase: Concept / requirements definition**

This roadmap records intended work, not completed capabilities. Items should only be marked complete after a reproducible test or documented review.

## Phase 0 — Requirements and feasibility
- [ ] Define primary user scenarios and must-have vs. optional features.
- [ ] Establish supported receive ranges and target radio services.
- [ ] Document jurisdiction-specific operating constraints and licensing assumptions.
- [ ] Compare compute platforms for SDR, touchscreen UI, maps, and background services.
- [ ] Create a subsystem power budget and thermal budget.
- [ ] Identify data sources, update process, attribution, and redistribution licenses.
- [ ] Establish a realistic prototype budget and enclosure envelope.

**Exit criteria:** requirements, architecture, risk register, and candidate parts are documented.

## Phase 1 — Core interface and SDR receive
- [ ] Build a basic touchscreen interface.
- [ ] Integrate RTL-SDR receive-only hardware.
- [ ] Implement manual tuning and audio playback.
- [ ] Add scan lists and user-managed presets.
- [ ] Display frequency, mode, and basic signal information.
- [ ] Evaluate recording and storage requirements.
- [ ] Benchmark CPU, memory, heat, and power consumption.

**Exit criteria:** stable receive-only prototype with documented supported configurations and measured resource use.

## Phase 2 — Location and offline information
- [ ] Integrate GPS.
- [ ] Select an offline map format and storage approach.
- [ ] Define Automatic, Manual, and Fixed Location travel modes.
- [ ] Build a local preset/frequency database with source and license metadata.
- [ ] Add clear warnings that suggestions do not establish authorization or guarantee reception.

**Exit criteria:** location and map functions work without a network after data has been downloaded.

## Phase 3 — LoRa mesh
- [ ] Select a region-compliant Meshtastic-compatible module.
- [ ] Validate antenna, enclosure, power, and host interface.
- [ ] Integrate messaging status and basic device controls.
- [ ] Test range only under lawful conditions and document real-world limitations.

**Exit criteria:** reliable basic messaging between compatible test nodes.

## Phase 4 — Weather and APRS research
- [ ] Validate NOAA Weather Radio reception in target areas.
- [ ] Determine suitable SAME alert-decoding approach and hardware/software requirements.
- [ ] Evaluate APRS receive support.
- [ ] Define whether APRS transmit is in scope and what licensed radio path it would use.

**Exit criteria:** demonstrated receive/decoding functions with documented coverage and compatibility limits.

## Phase 5 — VHF/UHF transmit subsystem
- [ ] Select and validate the separate conventional FM transceiver module.
- [ ] Define permitted operating profiles and operator privilege checks.
- [ ] Implement a hardware/electrical PTT inhibit for receive-only mode.
- [ ] Ensure transmit is disabled by default after boot, reset, and fault conditions.
- [ ] Verify RF filtering, isolation, grounding, antenna switching, and enclosure effects.
- [ ] Create safe bench test procedures using an appropriate dummy load and test equipment.

**Exit criteria:** reviewed RF design and verified transmit interlock. No transmit feature should be enabled before this gate.

## Phase 6 — Integration and enclosure
- [ ] Integrate subsystems incrementally.
- [ ] Measure simultaneous-use interference and receiver desense.
- [ ] Validate battery protection, charging, thermal limits, and runtime.
- [ ] Test controls, audio, display visibility, and ergonomics.
- [ ] Design and print a serviceable enclosure.
- [ ] Complete repeatable field and bench testing.

**Exit criteria:** documented prototype performance, limitations, and known issues.

## Open questions
- Which bands and receive modes are essential for the first prototype?
- Which compute board can handle the intended workload?
- What battery chemistry and cell configuration fit the safety and runtime goals?
- What exact LoRa region and module variant will be used?
- Which frequency/preset data sources permit redistribution?
- What are the actual size, weight, runtime, and cost after testing?

## Status vocabulary
- **Planned:** intended, not started.
- **In progress:** active implementation or testing.
- **Blocked:** requires a decision, dependency, or fix.
- **Tested:** demonstrated with a documented procedure and result.
- **Complete:** acceptance criteria met and evidence recorded.
