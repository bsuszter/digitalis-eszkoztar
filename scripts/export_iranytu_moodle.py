#!/usr/bin/env python3
"""Generate the Moodle fragment from the single lesson source; --check verifies it."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/tananyagok/digitalis-kultura/7-evfolyam/microbit/iranytu/index.md"
EXPORT = ROOT / "exports/moodle/digitalis-kultura/7-evfolyam/microbit/iranytu/00-a-kihivas.html"
PUBLIC_BASE = "https://bsuszter.github.io/digitalis-eszkoztar/"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = SOURCE.read_text(encoding="utf-8").replace("../../../../../", PUBLIC_BASE)
    if args.check:
        if not EXPORT.is_file() or EXPORT.read_text(encoding="utf-8") != expected:
            raise SystemExit("Az iránytűlecke Moodle-exportja eltér a forrástól.")
        print("Az iránytűlecke Moodle-exportja egyezik.")
    else:
        EXPORT.parent.mkdir(parents=True, exist_ok=True)
        EXPORT.write_text(expected, encoding="utf-8")
        print(EXPORT.relative_to(ROOT))

if __name__ == "__main__":
    main()
