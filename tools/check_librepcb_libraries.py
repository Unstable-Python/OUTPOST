#!/usr/bin/env python3

import re
import sys
from pathlib import Path


WORKSPACE = Path("C:/Users/bam/LibrePCB-Workspace")
REMOTE_LIBRARIES = WORKSPACE / "data" / "libraries" / "remote"


def library_name(path: Path) -> str:
    metadata = path / "library.lp"
    if not metadata.exists():
        return path.name
    match = re.search(r'\(name\s+"([^"]*)"', metadata.read_text(encoding="utf-8", errors="replace"))
    return match.group(1) if match else path.name


def count(root: Path, marker: str) -> int:
    if not root.exists():
        return 0
    return sum(1 for path in root.rglob(marker) if path.is_file())


def main() -> int:
    if not REMOTE_LIBRARIES.exists():
        print("LibrePCB library inventory: HOLD")
        print(f"- Missing workspace library directory: {REMOTE_LIBRARIES}")
        return 1

    libraries = sorted(
        (path for path in REMOTE_LIBRARIES.iterdir() if path.is_dir() and path.name.endswith(".lplib")),
        key=lambda path: library_name(path).lower(),
    )

    if not libraries:
        print("LibrePCB library inventory: HOLD")
        print("- No remote LibrePCB libraries are registered")
        return 1

    symbol_count = sum(count(path, ".librepcb-sym") for path in libraries)
    package_count = sum(count(path, ".librepcb-pkg") for path in libraries)
    component_count = sum(count(path, ".librepcb-cmp") for path in libraries)
    device_count = sum(count(path, ".librepcb-dev") for path in libraries)

    print("LibrePCB library inventory: PASS")
    print(f"- Libraries: {len(libraries)}")
    print(f"- Symbols: {symbol_count}")
    print(f"- Packages: {package_count}")
    print(f"- Components: {component_count}")
    print(f"- Devices: {device_count}")
    print("- Registered libraries:")
    for library in libraries:
        print(f"  - {library_name(library)}")

    print(
        "\nCatalog availability does not approve an MPN, package, footprint or production threshold."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
