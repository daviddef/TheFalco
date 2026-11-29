#!/usr/bin/env python3
"""The record pictures for /snapshots/, taken from the plates this archive already publishes.

    python3 tools/snapshot_rows.py            writes sources/snapshot-rows.json
    python3 tools/snapshot_rows.py --check    exits 1 when that file is not what the data says (the build runs this)

The kit's builder (kit/tools/snapshots.py, see kit/docs/snapshots.md) reads sources/snapshot-rows.json beside the
hand-written sources/snapshots.psv. This script only SELECTS from site/src/data/plates.json: no image is added or
copied, and the title and the statement are the plate's own caption. The book and the place in it are split out of
the plate's own citation (or, for the plates with none, out of its caption); the viewer link is one the archive
already holds.

WHAT IS IN. A plate that is a picture of a record page, or of an entry on one.
WHAT IS OUT.
  1. every plate of kind «photo»: the family's photographs and portraits (and one burial index, listed below);
  2. every plate named in LEFT_OUT, with its reason;
  3. any plate dated 1925 or later, or with no date, that is not named in LOOKED. A picture that recent goes in only
     after somebody has opened it and seen that it names nobody who may be living: add its file name to LOOKED then.

Pictures under site/public/plates/ that have no row in plates.json are not taken: /documents/ does not publish them.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "site", "src", "data")
OUT = os.path.join(ROOT, "sources", "snapshot-rows.json")

RECENT = 1925

# Opened and looked at on 29 November 2026: a record picture that names nobody who may be living.
LOOKED = {
    "4503276_Angelo-Zampiello-portrait-b.jpg",
    "filomena-annecchino-passport-identity-1972.jpg",
    "carminantonio-falco-passport-identity-1976.jpg",
    "filomena-annecchino-passport-australia-1972.jpg",
    "annecchino-carmine-giacomo-niche.jpg",
    "castel-bianco-1956-carmine-falco-line-794.jpg",
    "neptunia-1958-francesca-falco-line-278.jpg",
    "sydney-1964-carmine-francesca-falco-lines-492-493.jpg",
}

MEMORIAL = "a memorial or Mass card with a portrait: family keepsake, not a record page"
CUTTING = "a newspaper or community-paper cutting: not a record page"
OFFICIALS = "a recently issued certified extract bearing the names of officials who may be living"

LEFT_OUT = {
    "4503277_Angelo-Zampiello-portrait-a.jpg": "a handwritten note on the back of a family paper: not a record page",
    "4503258_Giuseppa-Ferrara-portrait.jpg": OFFICIALS,
    "falco-zampiello-marriage-extract-arpaia-1955.jpg": OFFICIALS,
    "4000088_Angelo-Zampiello-d.jpg": MEMORIAL,
    "caterina-falco-nee-zampiello-mass-card-2004.jpg": MEMORIAL,
    "tommasina-zampiello-memorial-card-2004.jpg": MEMORIAL,
    "giacomo-annecchino-memorial-card-1994.jpg": MEMORIAL,
    "falco-50th-anniversary-news-photo-2005.jpg": CUTTING,
    "falco-50th-anniversary-news-text-2005.jpg": CUTTING,
    "falco-50th-anniversary-parish-notice-2005.jpg": CUTTING,
    "falco-arrival-1964.jpg": "shows another passenger's line, who may be living; the 1964 list is shown by its other crop",
    "4502901_Carminantonio-Falco-RECORD-31843_233558_0002-00065.jpg":
        "a 1991 index that also lists people who were then alive, so others on the leaf may be living",
    "asbn-ruoli-matricolari-falco-carmine-1930.jpg": "a screenshot of a web page",
}

# A caption the corrections page has since overtaken: the correction is printed ahead of it, in the page's own words.
CORRECTED = {
    "chiara-rivetti-death-1843.jpg": ["a date, misread as a shorter word", "two witnesses given the wrong surname"],
}

FAMILY = "The family's papers"
NAA = "National Archives of Australia, series K269 (passenger lists)"
SERIES = re.compile(r"^(Nati|Morti|Matrimoni|Processetti)\b")
ARK = re.compile(r"an_u[ad]\d+")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def year_of(p):
    """The latest year in the plate's own date; with no date, the year of the register its caption names."""
    years = re.findall(r"\b(1[6-9]\d\d|20\d\d)\b", str(p.get("when") or ""))
    if not years:
        years = re.findall(r"civil (?:death|birth|marriage) register (\d{4})", str(p.get("c") or ""))
    return max(map(int, years)) if years else None


def volume_links():
    """ark -> the address this archive already holds for the volume."""
    out = {}
    for name in ("records.json", "searched.json", "register.json", "sources.json"):
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            for url in re.findall(r"https://antenati\.cultura\.gov\.it/ark:/12657/an_u[ad]\d+/?(?=[\"\s)])", f.read()):
                out.setdefault(ARK.search(url).group(0), url)
    return out


def place(p, records, links, register):
    """(film, where, view) from what the archive records about the plate, or None."""
    cite = str(p.get("cite") or "").strip()
    plate = records["plates"].get(p["f"], {})

    if cite.startswith("Family papers") or cite.startswith("Comune di "):
        where = re.sub(r"^Family papers\s*[,—]\s*", "", cite).rstrip(". ")
        return FAMILY, where, ""

    if "K269" in cite:
        where = re.sub(r"^.*?K269,\s*", "", cite).rstrip(". ")
        view = plate["url"] if plate.get("naa") and plate.get("url", "").startswith("https://") else ""
        return NAA, where, view

    ark = ARK.search(cite)
    if cite.startswith("Antenati an_"):
        # «Antenati <ark> — <holder>, Stato civile italiano, <town>, <series year>, <image>.»
        parts = [x.strip() for x in cite.split("—", 1)[1].rstrip(". ").split(", ")]
        i = next((i for i, x in enumerate(parts) if SERIES.match(x)), None)
        if i is None or i < 1 or not parts[i + 1:]:
            return None
        a = ark.group(0)
        return ("%s, %s (Antenati %s) — %s" % (parts[i - 1], parts[i], a, parts[0]),
                ", ".join(parts[i + 1:]), links.get(a, ""))

    if cite and ark:
        # «<town>, …, <series year>, <place> — <holder> (Antenati <ark>, <image>)»
        m = re.match(r"^(.*?)\s+—\s+(Archivio[^(]*?)\s*\(Antenati (an_u[ad]\d+)(?:,\s*([^)]*))?\)", cite)
        if not m:
            return None
        head, holder, a, image = m.groups()
        parts = head.split(", ")
        i = next((i for i, x in enumerate(parts) if SERIES.match(x)), None)
        if i is None:
            return None
        vol = records["arks"].get(a, {})
        film = (vol["label"] if vol.get("series") else
                "%s, %s (Antenati %s) — %s" % (parts[0], parts[i], a, holder))
        where = ", ".join(parts[i + 1:] + ([image] if image else []))
        return film, where, links.get(a, "")

    # no citation: the caption opens «Arienzo civil death register 1842, atto 41, 20 July.»
    m = re.search(r"Arienzo civil (?:death|birth|marriage) register \d{4}, (.*?)\.(?:\s|$)", str(p.get("c") or ""))
    a = plate.get("volume")
    if not m or a not in records["arks"]:
        return None
    images = set()
    for r in register:
        if "Plate: `%s`" % p["f"] in str(r.get("detail") or ""):
            images.update(re.findall(r"\bimage (\d+)", str(r.get("source") or "")))
    where = m.group(1) + (", image %s" % images.pop() if len(images) == 1 else "")
    return records["arks"][a]["label"], where, links.get(a, "")


def corrected(p, corrections):
    said = []
    for what in CORRECTED[p["f"]]:
        row = next((r for r in corrections if r.get("plate") == p["f"] and r.get("what") == what), None)
        if row is None:
            raise SystemExit("snapshot_rows: FAIL, corrections.json no longer holds «%s» for %s" % (what, p["f"]))
        later = row.get("superseded")
        # an entry later withdrawn gives way to the note that replaced it, without the «Wrong.» aimed at the old entry
        said.append(("On the two witnesses: " + later["note"].replace("**Wrong. ", "**")) if later else
                    "On the date: " + row["now"])
    return "**Corrected since the caption was written.** %s — **The caption:** %s" % (" ".join(said), p["c"])


def build():
    plates = load("plates.json")
    rec = load("records.json")
    rec = rec if isinstance(rec, list) else max((v for v in rec.values() if isinstance(v, list)), key=len)
    records = {"arks": {r["id"]: r for r in rec if r.get("kind") == "ark"},
               "plates": {r["plate"]: r for r in rec if r.get("kind") == "plate"}}
    corr = load("corrections.json")
    corr = corr if isinstance(corr, list) else max((v for v in corr.values() if isinstance(v, list)), key=len)
    register, links = load("register.json"), volume_links()

    problems = []
    for name in sorted((set(LEFT_OUT) | LOOKED | set(CORRECTED)) - {p["f"] for p in plates}):
        problems.append("%s is named in this script and is not in plates.json" % name)

    rows, counts = [], {"photographs": 0, "left out by name": 0, "recent and not looked at": 0}
    for p in plates:
        f = p["f"]
        if f in LEFT_OUT:
            counts["left out by name"] += 1
            continue
        if p.get("k") == "photo":
            counts["photographs"] += 1
            continue
        year = year_of(p)
        if (year is None or year >= RECENT) and f not in LOOKED:
            counts["recent and not looked at"] += 1
            print("snapshot_rows: held, not looked at yet: %s" % f)
            continue
        at = place(p, records, links, register)
        if not at or not at[1]:
            problems.append("%s: cannot tell the book and the place in it from its citation or caption" % f)
            continue
        film, where, view = at
        rows.append((year or 0, {
            "id": re.sub(r"[^a-z0-9]+", "-", os.path.splitext(f)[0].lower()).strip("-"),
            "entry": "", "page": "plates/" + f, "title": p["t"], "film": film, "where": where, "view": view,
            "says": corrected(p, corr) if f in CORRECTED else p["c"],
            "slugs": p.get("who") or [], "captured": "", "note": ""}))
    # oldest first; the page groups them by book in the order the books first appear
    rows.sort(key=lambda x: x[0])
    return [r for _, r in rows], counts, problems


def main():
    rows, counts, problems = build()
    print("snapshot_rows: %d record pictures; left out: %s" %
          (len(rows), ", ".join("%d %s" % (n, k) for k, n in counts.items())))
    for x in problems:
        print("  FAIL", x)
    if problems:
        return 1
    text = json.dumps(rows, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        have = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None
        if have != text:
            print("  FAIL sources/snapshot-rows.json is stale: run `python3 tools/snapshot_rows.py` and commit it")
            return 1
        return 0
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
