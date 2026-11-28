#!/usr/bin/env python3

import shutil
import subprocess
import sys
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
PROJECT = REPO / "hardware" / "librepcb" / "outpost-rev-b" / "outpost-rev-b.lpp"
BOARD = PROJECT.parent / "boards" / "default" / "board.lp"
CIRCUIT = PROJECT.parent / "circuit" / "circuit.lp"
SCHEMATIC = PROJECT.parent / "schematics" / "main" / "schematic.lp"

LIBREPCB_CLI = shutil.which("librepcb-cli")
if not LIBREPCB_CLI:
    LIBREPCB_CLI = r"C:\Program Files\LibrePCB\bin\librepcb-cli.exe"


def text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    errors = []

    for path in (PROJECT, BOARD, CIRCUIT, SCHEMATIC):
        if not path.exists():
            errors.append(f"MISSING: {path.relative_to(REPO)}")

    if not Path(LIBREPCB_CLI).exists():
        errors.append(f"LIBREPCB CLI missing: {LIBREPCB_CLI}")

    board_text = text(BOARD)
    circuit_text = text(CIRCUIT)
    schematic_text = text(SCHEMATIC)

    if "(polygon " not in board_text and "(circle " not in board_text and "(line " not in board_text:
        errors.append("BLOCKED: no LibrePCB board outline/line/geometry found")
    if "(device " in board_text:
        errors.append("BLOCKED: placed LibrePCB devices exist; package assignment is not release-validated")
    if "(component " in circuit_text:
        errors.append("BLOCKED: circuit components exist; controlled MPN/footprint evidence is required")
    if "(symbol " in schematic_text:
        errors.append("BLOCKED: schematic symbols exist; complete net and footprint capture is required")

    if errors:
        print("LibrePCB release: HOLD")
        for error in errors:
            print(f"- {error}")
        print("\nNo PCB fabrication or assembly is authorized.")
        return 1

    if Path(LIBREPCB_CLI).exists():
        result = subprocess.run(
            [LIBREPCB_CLI, "open-project", "--erc", "--drc", str(PROJECT)],
            cwd=str(PROJECT.parent),
            capture_output=True,
            text=True,
        )
        output = (result.stdout + "\n" + result.stderr).strip()
        print(output)
        if result.returncode != 0:
            print("LibrePCB release: HOLD")
            print("- ERC/DRC returned non-zero because the shell is intentionally incomplete")
            return 1

    print("LibrePCB release: SHELL ONLY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
