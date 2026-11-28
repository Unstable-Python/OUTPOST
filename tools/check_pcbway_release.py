#!/usr/bin/env python3

import hashlib
import json
import sys
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
KICAD = REPO / "hardware" / "rev-b-kicad"
SCHEMATIC = KICAD / "OUTPOST_RevB.kicad_sch"
PCB = KICAD / "OUTPOST_RevB.kicad_pcb"

REQUIRED_FILES = [
    KICAD / "OUTPOST_RevB.kicad_sch",
    KICAD / "OUTPOST_RevB.kicad_pcb",
    KICAD / "OUTPOST_RevB-erc.json",
    KICAD / "OUTPOST_RevB-drc.json",
    KICAD / "OUTPOST_RevB-BOM.csv",
    KICAD / "OUTPOST_RevB-CPL.csv",
    KICAD / "OUTPOST_RevB-fabrication.pdf",
    KICAD / "OUTPOST_RevB-stackup.pdf",
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check(path: Path) -> list[str]:
    errors = []
    if not path.exists():
        return [f"MISSING: {path.relative_to(REPO)}"]
    if path.stat().st_size == 0:
        errors.append(f"EMPTY: {path.relative_to(REPO)}")
    return errors


def parse_report(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return {"_invalid_json": str(exc)}
    except OSError as exc:
        return {"_invalid_json": str(exc)}


def main() -> int:
    errors = []

    for required in REQUIRED_FILES:
        errors.extend(check(required))

    if SCHEMATIC.exists():
        schematic = SCHEMATIC.read_text(encoding="utf-8", errors="replace")
        if "(lib_symbols)" in schematic and "(symbol " not in schematic:
            errors.append("BLOCKED: schematic is architecture-only; no electrical symbols or nets")

        if "ENGINEERING ARCHITECTURE" in schematic or "NOT AN ELECTRICAL SCHEMATIC" in schematic:
            errors.append("BLOCKED: schematic text identifies the design as architecture-only")

    if PCB.exists():
        pcb = PCB.read_text(encoding="utf-8", errors="replace")
        if "(gr_rect" not in pcb and "(gr_line" not in pcb:
            errors.append("BLOCKED: no Edge.Cuts board outline found")
        if "(footprint " not in pcb:
            errors.append("BLOCKED: no placed footprints found")
        if "(gr_poly" not in pcb and "(zone " not in pcb:
            errors.append("BLOCKED: no routed copper/zone evidence found")

    erc_path = KICAD / "OUTPOST_RevB-erc.json"
    drc_path = KICAD / "OUTPOST_RevB-drc.json"

    if erc_path.exists():
        erc = parse_report(erc_path)
        ignored = erc.get("ignored_checks", [])
        if "_invalid_json" in erc:
            errors.append(f"INVALID ERC JSON: {erc['_invalid_json']}")
        elif ignored:
            errors.append(
                "BLOCKED: ERC ignored checks remain: "
                + ", ".join(check.get("key", "unknown") for check in ignored)
            )
        sheets = erc.get("sheets", [])
        violations = [
            violation
            for sheet in sheets
            for violation in sheet.get("violations", [])
        ]
        if "_invalid_json" not in erc and violations:
            errors.append(f"BLOCKED: ERC has {len(violations)} violation(s)")

    if drc_path.exists():
        drc = parse_report(drc_path)
        ignored = drc.get("ignored_checks", [])
        if "_invalid_json" in drc:
            errors.append(f"INVALID DRC JSON: {drc['_invalid_json']}")
        elif ignored:
            errors.append(
                "BLOCKED: DRC ignored checks remain: "
                + ", ".join(check.get("key", "unknown") for check in ignored)
            )
        violations = drc.get("violations", [])
        if "_invalid_json" not in drc and violations:
            errors.append(
                "BLOCKED: DRC violations remain: "
                + ", ".join(v.get("type", "unknown") for v in violations)
            )

    manufacturing = [
        KICAD / "Gerbers",
        KICAD / "OUTPOST_RevB-BOM.csv",
        KICAD / "OUTPOST_RevB-CPL.csv",
        KICAD / "OUTPOST_RevB-fabrication.pdf",
        KICAD / "OUTPOST_RevB-stackup.pdf",
    ]
    for path in manufacturing:
        if path.exists() and path.is_dir():
            gerbers = list(path.glob("*.gbr")) + list(path.glob("*.drl"))
            if not gerbers:
                errors.append(f"BLOCKED: {path.relative_to(REPO)} has no Gerber or drill files")

    if errors:
        print("PCBWay release: HOLD")
        for error in errors:
            print(f"- {error}")
        print("\nDo not upload, fabricate or assemble this revision.")
        return 1

    manifest = {
        "revision": "OUTPOST-RevB",
        "files": {},
    }
    for path in REQUIRED_FILES:
        manifest["files"][str(path.relative_to(REPO)).replace("\\", "/")] = sha256(path)
    manifest_path = KICAD / "OUTPOST_RevB-SHA256.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("PCBWay release: PRE-FLIGHT PASS")
    print(f"Manifest: {manifest_path.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
