# -*- coding: utf-8 -*-
"""Falco's adapter for the Archive Kit's tools/build_looked.py («Where we have looked», the #looked section of a person page).

    python3 -I site/node_modules/@daviddef/archive-kit/kit/tools/build_looked.py --root . --adapter tools/looked_adapter.py     (needs the Record Atlas checkout, read-only)

What it reads: site/src/data/searched.json (a list; each row {src, what, got, outcome, when, searchedOn, tags[], url, waypoint, ...}), site/src/data/people.json
(surname; places from bp, dp, place and every event), data/tree-page/atlas-data.json and place_map.json (the Atlas volumes by place), and, for the living guard
only, private/living-links.json (git-ignored; tools/build_names_index.py writes it) together with the `living` flag of people.json. None of the living names is
published: they are read here to refuse a register row whose text names one, and are not an input the build hashes.

Outcome words. Falco's `outcome` is one of: found, yield, nothing, nil, «no Falco», blocked, pending, «not there», «not searched».
  found, yield                 -> yield     (the row found what it was hunting, or something about the name)
  nothing, nil, «no Falco»     -> nothing   (the Kit draws «looked, nothing found» only where the Atlas catalogue's cover would exit 0 for the spellings the
                                             row itself names; otherwise «not under every spelling» or «unknown»)
  blocked                      -> blocked
  pending                      -> pending
  «not there»                  -> NOT SHOWN: these rows say that a book has no usable index or a volume is not on the film, a finding about the BOOK and not an
                                  absence of the name, and a row of that kind must never be drawn as a nil
  «not searched»               -> NOT SHOWN: a source the archive decided not to spend time on, not a search
Dates. In Falco `when` is the year (or years) of the RECORD, not the day it was searched; the day is `searchedOn` (ISO), on 188 of 311 rows. The row's date is
`searchedOn` written «8 Oct 2026». A row with no `searchedOn` has no date, rather than a record year drawn as if it were the day of the search.
Surnames. people.json carries a surname for 99% of people; where it is not a word (a number, a dash) the surname is the last word of the name before any comma or
bracket, so «Maria Falco, 16 (of …)» is a Falco. Living. A person is living when people.json says so (`living`, written by tools/build_people.py with the kit's
one rule); the page never passes a living person to the lookup.
"""
import io, json, os, re, unicodedata

OUT = "site/src/data/looked.json"
INPUTS = ["site/src/data/searched.json", "site/src/data/people.json",
          "data/tree-page/atlas-data.json", "data/tree-page/place_map.json"]
PLACE_ALIAS = {}
NOT_WANTED = ()

OUTCOME = {"found": "yield", "yield": "yield", "nothing": "nothing", "nil": "nothing", "no Falco": "nothing", "blocked": "blocked", "pending": "pending"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _jl(root, rel):
    with io.open(os.path.join(root, rel), encoding="utf-8") as fh:
        return json.load(fh)


def _fold(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())


def surname_of(p):
    """people.json's surname when it is a word; else the last word of the name before a comma or a bracket"""
    s = str(p.get("surname") or "").strip()
    if re.search(r"[A-Za-zÀ-ÿ]", s):
        return s
    core = re.split(r"[,(]", str(p.get("name") or ""))[0].strip()
    last = core.split()[-1] if core.split() else ""
    return last if re.search(r"[A-Za-zÀ-ÿ]", last) else ""


def iso_to_day(iso):
    m = re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)", str(iso or "").strip())
    if not m or not 1 <= int(m.group(2)) <= 12:
        return ""
    return "%d %s %s" % (int(m.group(3)), MONTHS[int(m.group(2)) - 1], m.group(1))


def living_names(root, people):
    """full names (two words or more) of the living and the held-out: the archive's own living list plus the living people of people.json (a bracket dropped).
    A one-word entry (a first name, a nickname) is not a name a row can be said to name, and as a substring it would refuse rows at random."""
    out = set()
    lp = os.path.join(root, "private", "living-links.json")
    if os.path.exists(lp):
        for n in _jl(root, "private/living-links.json"):
            if isinstance(n, str) and not n.startswith("/"):
                out.add(n.strip())
    else:
        print("  NOTE  private/living-links.json is not here: only the living flag of people.json guards the rows")
    for p in people:
        if p.get("living"):
            for n in (str(p.get("name") or ""), re.sub(r"\s*\(.*?\)", "", str(p.get("name") or ""))):
                out.add(n.strip())
    return sorted(n for n in out if len(n.split()) >= 2)


def load(root):
    raw = _jl(root, "site/src/data/people.json")
    people = []
    for p in raw:
        places = [p.get("bp"), p.get("dp"), p.get("place")] + [e.get("place") for e in (p.get("events") or [])]
        people.append({"surname": surname_of(p), "places": [x for x in places if x and str(x).strip()]})
    people = [x for x in people if x["surname"]]
    rows = []
    for r in _jl(root, "site/src/data/searched.json"):
        v = OUTCOME.get(r.get("outcome"))
        if v is None:
            continue
        rows.append({"src": r.get("src") or "", "what": r.get("what") or "", "when": iso_to_day(r.get("searchedOn")), "outcome": v,
                     "tags": [str(t) for t in (r.get("tags") or [])], "url": r.get("url") or "", "waypoint": r.get("waypoint") or "", "key": ""})
    living = living_names(root, raw)
    # the builder checks src and what for the rows it draws against a surname; a row it shows to anyone at a place (pending or blocked, no surname tag) it does not check,
    # so every row is checked here, on the text that would be published
    fl = [_fold(n) for n in living]
    kept, refused = [], 0
    for r in rows:
        text = _fold(" ".join([r["src"], r["what"], r["url"]]))
        if any(n and n in text for n in fl):
            refused += 1
            continue
        kept.append(r)
    if refused:
        print("  %d register rows refused by the adapter: their source or scope line names a living or held-out person" % refused)
    fams, seen = [], set()
    for p in people:
        k = _fold(p["surname"])
        if k and k not in seen:
            seen.add(k)
            fams.append({"slug": k, "label": p["surname"].title()})
    return {"rows": kept, "holdings": [], "people": people, "families": fams, "living_names": living,
            "atlas_places": _jl(root, "data/tree-page/atlas-data.json")["places"], "place_map": _jl(root, "data/tree-page/place_map.json")}
