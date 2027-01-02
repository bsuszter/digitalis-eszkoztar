#!/usr/bin/env python3
"""Check reusable mini quiz banks and Moodle iframe references."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, parse_qs

ROOT = Path(__file__).resolve().parents[1]
BANKS = ROOT / "docs/assets/mini-teszt/banks"
PUBLIC = "https://bsuszter.github.io/digitalis-eszkoztar/assets/mini-teszt/index.html"
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,60}")
def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

banks = {}
for path in sorted(BANKS.glob("*.json")):
    bank = json.loads(path.read_text(encoding="utf-8"))
    assert ID.fullmatch(path.stem), path
    assert bank["version"] == 1 and bank["sections"], path
    seen = set()
    for section_id, section in bank["sections"].items():
        assert ID.fullmatch(section_id) and nonempty(section["title"]) and section["questions"], (path, section_id)
        for q in section["questions"]:
            assert ID.fullmatch(q["id"]) and q["id"] not in seen, (path, q["id"])
            seen.add(q["id"])
            opts = q["options"]
            assert nonempty(q["prompt"]) and nonempty(q["explanation"]) and 2 <= len(opts) <= 6, q["id"]
            assert type(q["correct"]) is int and 0 <= q["correct"] < len(opts), q["id"]
            assert all(nonempty(o["label"]) for o in opts) and len({o["label"] for o in opts}) == len(opts), q["id"]
            assert all(i == q["correct"] or nonempty(o.get("hint")) for i, o in enumerate(opts)), q["id"]
    banks[path.stem] = bank["sections"]
    print(f"Rendben: {path.name} ({len(seen)} kérdés)")

class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.frames = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "iframe" and "assets/mini-teszt/index.html" in attrs.get("src", ""):
            assert attrs.get("title"), "Hiányzó iframe-cím"
            self.frames.append(attrs["src"])
        if tag == "a":
            self.links.append(attrs.get("href", ""))

count = 0
for html in (ROOT / "exports/moodle").rglob("*.html"):
    parser = References()
    parser.feed(html.read_text(encoding="utf-8"))
    for url in parser.frames:
        assert url.startswith(PUBLIC + "?"), (html, "Nem abszolút URL", url)
        args = parse_qs(urlparse(url).query)
        assert args["quiz"][0] in banks and args["section"][0] in banks[args["quiz"][0]], (html, url)
        assert url in parser.links, (html, "Hiányzó megnyitási hivatkozás", url)
        count += 1
assert banks and count, "Nincs kérdésbank vagy beágyazott tudáspróba"
print(f"Rendben: {count} Moodle-iframe és tartalék hivatkozás.")
