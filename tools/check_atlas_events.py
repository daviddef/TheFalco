#!/usr/bin/env python3
"""site/src/data/atlas-events.json is what the Record Atlas gives for the events Roots & Routes' slice says touch this archive's places.

    python3 tools/check_atlas_events.py

It is the Kit's tools/build_atlas_events.py (the people pages' «What was happening around them» reads the file). Two ways to check:

  with a Record Atlas checkout (RECORD_ATLAS, or the usual place on David's machine): the Kit tool's own --check, so the file must equal
  what the slice and the Atlas give, byte for byte in content;
  without one (CI has none): the file must hold exactly the event ids the slice names, each with a name, a type and a from and to year.
  That catches a slice that changed without the file being rebuilt; the text of an event is checked the next time it is run beside the Atlas.

To rebuild:  python3 site/node_modules/@daviddef/archive-kit/kit/tools/build_atlas_events.py --slice data/tree-page/atlas-data.json --out site/src/data/atlas-events.json
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLICE = os.path.join(ROOT, "data", "tree-page", "atlas-data.json")
OUT = os.path.join(ROOT, "site", "src", "data", "atlas-events.json")
KIT = os.path.join(ROOT, "site", "node_modules", "@daviddef", "archive-kit", "kit", "tools", "build_atlas_events.py")
ATLAS = [os.environ.get("RECORD_ATLAS", ""), os.path.expanduser("~/Projects/Family Projects/Record Atlas"),
         os.path.join(os.path.dirname(ROOT), "Record Atlas"),
         "/Volumes/DJ - Crucial - 4TB-SSD/Claude Projects/Family Projects/Record Atlas"]


def main():
    atlas = next((a for a in ATLAS if a and os.path.exists(os.path.join(a, "data", "mass-death-events.json"))), None)
    if atlas:
        return subprocess.call([sys.executable, KIT, "--check", "--slice", SLICE, "--out", OUT, "--atlas", atlas])
    want = {i for p in json.load(open(SLICE, encoding="utf-8"))["places"] for i in p.get("ev", [])}
    have = json.load(open(OUT, encoding="utf-8"))
    bad = []
    for i in sorted(want - set(have)):
        bad.append("the slice names event %s and atlas-events.json does not hold it" % i)
    for i in sorted(set(have) - want):
        bad.append("atlas-events.json holds event %s that no place in the slice names" % i)
    for i, e in have.items():
        if not (e.get("name") and e.get("type") and isinstance(e.get("from"), int) and isinstance(e.get("to"), int)):
            bad.append("event %s lacks a name, a type or a from/to year" % i)
    if bad:
        print("check_atlas_events: FAIL (offline: no Record Atlas checkout)")
        for b in bad:
            print("  -", b)
        return 1
    print("check_atlas_events: ok (offline: %d events, the ids the slice names; no Record Atlas checkout to compare the text)" % len(have))
    return 0


if __name__ == "__main__":
    sys.exit(main())
