#!/usr/bin/env python3
"""Check XML readability and local links; not DTD validation."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET
import sys
ROOT = Path(__file__).resolve().parents[1]
DITA = ROOT / "dita"
errors = []
trees = {}
for path in sorted(DITA.rglob("*")):
    if path.suffix not in {".dita", ".ditamap"}:
        continue
    try:
        trees[path.resolve()] = ET.parse(path).getroot()
    except ET.ParseError as exc:
        errors.append(f"{path.name}: {exc}")
for path, root in trees.items():
    ids = set()
    for element in root.iter():
        id_ = element.get("id")
        if id_ is not None:
            if id_ in ids:
                errors.append(f"{path.name}: duplicate id {id_}")
            ids.add(id_)
        for attr in ("href", "conref"):
            ref = element.get(attr)
            if not ref:
                continue
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_file():
                errors.append(f"{path.name}: missing {ref}")
                continue
            if url.fragment and target in trees:
                tokens = url.fragment.split("/")
                target_root = trees[target]
                if tokens[0] != target_root.get("id"):
                    errors.append(f"{path.name}: topic id not found in {ref}")
                if len(tokens) == 2:
                    matches = [e for e in target_root.iter() if e.get("id") == tokens[1]]
                    if not matches:
                        errors.append(f"{path.name}: element id not found in {ref}")
                    elif attr == "conref" and matches[0].tag != element.tag:
                        errors.append(f"{path.name}: conref type mismatch {ref}")
map_path = (DITA / "manual.ditamap").resolve()
if map_path not in trees:
    errors.append("manual.ditamap missing or unreadable")
else:
    mapped = {(map_path.parent / element.get("href")).resolve() for element in trees[map_path].iter("topicref") if element.get("href")}
    for path in trees:
        if path.suffix == ".dita" and path not in mapped:
            errors.append(f"{path.name}: not included in map")
for error in errors:
    print("ERROR:", error)
print(f"Checked {len(trees)} XML sources; {len(errors)} errors.")
print("This check is not DTD validation; run Oxygen validation before publication.")
sys.exit(bool(errors))
