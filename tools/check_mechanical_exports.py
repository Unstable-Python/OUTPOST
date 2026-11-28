#!/usr/bin/env python3

import struct
import sys
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
STL_DIR = REPO / "3d-print"

EXPECTED = {
    "OUTPOST_body.stl": (180.0, 100.0, 65.0),
    "OUTPOST_rear_cover.stl": (180.0, 100.0, 2.4),
    "OUTPOST_battery_door.stl": (140.0, 57.0, 2.4),
}


def read_stl(path: Path) -> tuple[list[tuple[float, float, float]], str]:
    data = path.read_bytes()

    if data[:5].lower().startswith(b"solid"):
        import re

        vertices = re.findall(
            rb"vertex\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)\s+([-+0-9.eE]+)",
            data,
            re.IGNORECASE,
        )
        points = [tuple(map(float, vertex)) for vertex in vertices]
        return points, "ascii"

    if len(data) < 84:
        raise ValueError("binary STL header is incomplete")

    triangle_count = struct.unpack_from("<I", data, 80)[0]
    offset = 84
    points = []

    for _ in range(triangle_count):
        if offset + 50 > len(data):
            raise ValueError("binary STL is truncated")
        for index in (12, 24, 36):
            points.append(struct.unpack_from("<fff", data, offset + index))
        offset += 50

    return points, "binary"


def bounds(points: list[tuple[float, float, float]]) -> tuple[float, float, float]:
    minimum = tuple(min(point[index] for point in points) for index in range(3))
    maximum = tuple(max(point[index] for point in points) for index in range(3))
    return tuple(round(maximum[index] - minimum[index], 3) for index in range(3))


def main() -> int:
    errors = []

    for name, expected in EXPECTED.items():
        path = STL_DIR / name
        if not path.exists():
            errors.append(f"MISSING: {path.relative_to(REPO)}")
            continue

        try:
            points, format_name = read_stl(path)
            size = bounds(points)
            if size != expected:
                errors.append(
                    f"BOUNDS: {name} is {size} mm, expected {expected} mm "
                    f"(format={format_name})"
                )
            else:
                print(f"PASS: {name}: {size} mm, {len(points) // 3} triangles")
        except (ValueError, struct.error) as exc:
            errors.append(f"INVALID: {name}: {exc}")

    if errors:
        print("Mechanical export check: HOLD")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Mechanical export check: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
