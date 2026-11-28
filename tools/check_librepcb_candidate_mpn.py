#!/usr/bin/env python3

import re
import sys
from pathlib import Path


ROOT = Path("C:/Users/bam/LibrePCB-Workspace/data/libraries/remote")
TERMS = [
    "BQ76942",
    "BQ76952",
    "BQ771817",
    "BQ25756",
    "TPS26750",
    "LM5176",
    "XC7Z020",
    "AD9361",
    "AD9230",
    "SX1262",
    "LC76G",
    "BK4819",
    "PHA-13HLN",
    "RA30H1317",
    "RA30H3847",
]


def main() -> int:
    if not ROOT.exists():
        print("LibrePCB candidate MPN inventory: HOLD")
        print(f"- Missing workspace library root: {ROOT}")
        return 1

    matches = {}
    for term in TERMS:
        pattern = re.compile(re.escape(term), re.IGNORECASE)
        term_matches = []
        for path in ROOT.rglob("*.lp"):
            try:
                if pattern.search(path.read_text(encoding="utf-8", errors="replace")):
                    term_matches.append(str(path))
            except OSError:
                continue
        matches[term] = term_matches

    print("LibrePCB candidate MPN inventory")
    found = False
    for term, term_matches in matches.items():
        if term_matches:
            found = True
            print(f"- {term}: {len(term_matches)} library match(es)")
            for path in term_matches[:10]:
                print(f"  {path}")
        else:
            print(f"- {term}: NOT FOUND")

    if found:
        print("\nMatches require manufacturer datasheet, package and footprint verification.")
    else:
        print("\nNo release-critical candidate MPN is locally available.")
    print("No MPN or footprint placement is authorized by this inventory.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
