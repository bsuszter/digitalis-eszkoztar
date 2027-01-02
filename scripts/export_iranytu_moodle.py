#!/usr/bin/env python3
"""Generate Moodle fragments from the lesson sources; --check verifies them."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/tananyagok/digitalis-kultura/7-evfolyam/microbit/iranytu"
EXPORT = ROOT / "exports/moodle/digitalis-kultura/7-evfolyam/microbit/iranytu"
PUBLIC_BASE = "https://bsuszter.github.io/digitalis-eszkoztar/"
# MkDocs directory URLs: the project index is one level above the other lessons.
LESSONS = (
    ("index.md", "00-a-kihivas.html", "../../../../../"),
    ("01-gondolkodj-programozokent.md", "01-gondolkodj-programozokent.html", "../../../../../../"),
    ("02-az-elso-iranytualgoritmus.md", "02-az-elso-iranytualgoritmus.html", "../../../../../../"),
    ("03-iranyok-es-tartomanyok.md", "03-iranyok-es-tartomanyok.html", "../../../../../../"),
    ("04-iranytu-microbittel.md", "04-iranytu-microbittel.html", "../../../../../../"),
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for source_name, export_name, prefix in LESSONS:
        expected = (SOURCE / source_name).read_text(encoding="utf-8").replace(prefix, PUBLIC_BASE)
        target = EXPORT / export_name
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Az iránytűlecke Moodle-exportja eltér: {export_name}")
            print(f"Egyezik: {export_name}")
        else:
            EXPORT.mkdir(parents=True, exist_ok=True)
            target.write_text(expected, encoding="utf-8")
            print(target.relative_to(ROOT))

if __name__ == "__main__":
    main()
