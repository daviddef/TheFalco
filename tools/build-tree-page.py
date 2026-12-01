#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roots & Routes: the tree viewer behind the «Where they lived» frame on a person's page, built from this archive's own committed data.
(23 November 2026: the standalone /roots/ page was removed, and /roots redirects to /trees/. The viewer, its data and this builder stay because
/roots/view.html is the frame a person's page embeds, and the Record Atlas Tree Canvas reads tree.json.)

    python3 tools/build-tree-page.py   # rebuild data/tree-page/ (tree.json, atlas-data.json, roots.html)
    python3 tools/build-tree-page.py --check            # exit 1 if the page is older than the data it was built from

WHERE THE PEOPLE COME FROM. There is no committed GEDCOM (the tree export is private and carries every living person). The people are the ones
site/src/data/people.json holds, which tools/build_people.py writes from the register work and the tree under the living standard (a living person is
there as a name and a relationship, flagged `living`). Those who are not living are turned into a small GEDCOM (data/tree-page/people.ged, not committed)
and handed to the family-tree-page skill's converter, vendored in tools/tree-page/ so CI and other sessions do not depend on ~/.claude. On top of the
archive's own flag this adapter omits (a) anyone data/living-by-inference.json lists, (b) an undated person who has a living parent, spouse or child, and
(c) anyone with no name. The converter then adds its floor: nobody with no death recorded and a birth year (estimated ones included) in the last 110
years is drawn.

WHAT THE ARCHIVE DOES NOT HOLD, AND THIS FILE DOES NOT PRETEND IT DOES. people.json has no sex field. A sex goes to the page only where the archive's own data
states or entails it: the person's role in a register household (father, mother, husband, wife, son, daughter, bride, groom...) or the register's own words
about them (named as mother, "her own stated age", "his daughter's death act"). Everyone else is `u` (unknown), and the viewer then says parent, child, spouse,
sibling, "uncle or aunt" (family-tree-page 1.7.0). A sex is never inferred from a given name. tools/build-tree-page.py counts both.

COLOUR is the surname family from the Record Atlas catalogue (data/surname-families.json, read only, through its own lookup) where the catalogue has the
name, and the surname otherwise: which spellings are one name is the catalogue's to say (surname-variants skill), and this archive keeps no list of them.
The person's catalogue family id is also written as `sk` for the Surnames view.

PLACES are resolved through data/tree-page/place_map.json, never guessed. A place string is taken from data/era-ground.tsv (the town decided for the string
AS PRINTED in people.json) and data/era-towns.tsv (that town's point), its country from the Atlas's own geo.country_of on the point; a string that file
refuses (a country only, a ship, a string that carries another person's birth) stays unresolved. Nothing is accepted from the Atlas by its name alone
(the converter's --accept-unique is not used: it took «Italy», a country, for a place); data/tree-page/place-additions.json holds any decided by hand, each
with its reason.
A person whose own birth place does not resolve is drawn at a relative's birth place and marked `bpe`, which the page says in their panel.

A PLACE OF DEATH AND AN EXACT YEAR ARE STATED ONLY WHERE THE RECORD HAS THEM (family-tree-page 1.7.4 and 1.7.5). A place of death is the family tree's own
(people.json `dp`), or the place of the person's own death event where the words the archive quotes from that record say where they died (`says_where_they_died`:
«è morto nella sua propria casa», «nella casa posta in via ..., è morta», «died at via ...»). A burial, the street a person lived in, an index row, a row whose
attribution is only PROBABLE and an act whose quoted words give no place are not places of death: those people are marked `dpu`, never given their birth place.
A christening or burial date is written to the converter as ABT (the viewer says «c.»), as are the few christening years the archive files as births
(NOT_A_BIRTH_DATE). `dya` is an approximate year of death; `dye` means no year of death is recorded, which includes a limit such as «before 1825».

PARENT LINKS are the archive's `parents`, less a retracted one (`superseded`) and a duplicate it keeps apart on purpose (`sameAs`). A link read in a
register is drawn solid, one that only the (unverified) family tree gives is drawn dashed (`fg`/`mg` 0).
"""
import argparse, collections, datetime, hashlib, io, json, os, re, subprocess, sys, unicodedata

sys.dont_write_bytecode = True      # the Atlas is read only: importing its scripts must not leave a __pycache__ there
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tree-page"))
from gedcom_to_tree import exact_date      # the converter's own test of a plain calendar date, so drawn and undrawn rows are marked alike

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "site", "src", "data")
OUT = os.path.join(ROOT, "data", "tree-page")
TP = os.path.join(ROOT, "tools", "tree-page")
EXT = os.path.join(TP, "painted-lines.ext.html")
HOST = "falco.defranceski.com"
ATLAS_CANDIDATES = [os.environ.get("RECORD_ATLAS", ""), os.path.expanduser("~/Projects/Family Projects/Record Atlas"),
                    os.path.join(os.path.dirname(ROOT), "Record Atlas")]
INPUTS = [os.path.join(DATA, "people.json"), os.path.join(ROOT, "data", "living-by-inference.json"),
          os.path.join(ROOT, "data", "era-ground.tsv"), os.path.join(ROOT, "data", "era-towns.tsv")]

_MON = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
FULLDATE = re.compile(r"^(?:\d{1,2} %s \d{4}|%s \d{1,2} \d{4})$" % (_MON, _MON))   # "22 Feb 1882" | "Mar 19 1950" | "June 7 1878": a day is present and nothing approximates it

def jl(path): return json.load(io.open(path, encoding="utf-8"))
def run(args):
    print("$", " ".join(os.path.relpath(a, ROOT) if os.path.isabs(a) and a.startswith(ROOT) else a for a in args)); r = subprocess.run(args)
    if r.returncode: sys.exit(r.returncode)
def inputs_hash():
    h = hashlib.sha1()
    for n in INPUTS: h.update(io.open(n, "rb").read())
    for n in ("tree-views.template.html", "painted-lines.ext.html", "gedcom_to_tree.py"): h.update(io.open(os.path.join(TP, n), "rb").read())
    h.update(io.open(os.path.abspath(__file__), "rb").read())
    for n in ("place_map.json", "place-additions.json"):
        pm = os.path.join(OUT, n)
        if os.path.exists(pm): h.update(io.open(pm, "rb").read())
    return h.hexdigest()[:16]
def atlas_path():
    for c in ATLAS_CANDIDATES:
        if c and os.path.exists(os.path.join(c, "data", "places.json")): return c
    sys.exit("Record Atlas checkout not found (set RECORD_ATLAS)")

def fold(s): return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()).strip()
def km(a, b, c, d):
    import math
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))
YEAR = re.compile(r"(?<!\d)(1[0-9]{3}|20[0-9]{2})(?!\d)")
def year_of(s):
    m = YEAR.search(str(s or "")); return int(m.group(1)) if m else None
BOUND = re.compile(r"^\s*(before|dead by|died before|by|after)\b", re.I)    # a date that is a limit, not the day

# ---------------------------------------------------------------- the archive's own people
OWN_BIRTH = re.compile(r"^(birth|baptism)\b(?!\s+of\b)", re.I)
OWN_DEATH = re.compile(r"^(death|burial)\b(?!\s+(of|window)\b)", re.I)
def own_events(p, rx): return [e for e in p.get("events") or [] if rx.match(e.get("event") or "") and (e.get("date") or e.get("place"))]
def own_event(p, rx):
    return next(iter(own_events(p, rx)), None)
def kind_of(e): return str(e.get("event") or "").split()[0].lower()      # birth | baptism | death | burial
def first_of(p, rx, kind):
    """The person's own event of the kind asked for (a birth, a death), and only failing that the other one (a baptism, a burial)."""
    es = own_events(p, rx)
    return next((e for e in es if kind_of(e) == kind), es[0] if es else None)

# ---------------------------------------------------------------- is the date the day of the birth or death itself?
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
def date_key(s):
    """(year, month, day) as far as a date string says, in either of this archive's shapes."""
    s = str(s or "").lower()
    m = re.search(r"(?<![a-z])(%s)[a-z]*" % "|".join(MONTHS), s); d = re.search(r"(?<!\d)(\d{1,2})(?!\d)", s)
    return (year_of(s), MONTHS.index(m.group(1)) + 1 if m else None, int(d.group(1)) if d else None)
def only_from(p, rx, field, main, other):
    """True where the date the page prints for this person is that of a baptism (for a birth) or a burial (for a death) and of no birth or death event."""
    if not p.get(field):
        e = first_of(p, rx, main); return bool(e and e.get("date") and kind_of(e) == other)
    kinds = {kind_of(e) for e in own_events(p, rx) if date_key(e.get("date")) == date_key(p[field])}
    return other in kinds and main not in kinds
# Dates filed as a birth that are not one, which no `baptism` row on the same record says. Each is tied to the date it was decided for: if the date changes, the
# row stops applying and the build stops, so it is looked at again.
NOT_A_BIRTH_DATE = {
    "pasquale-falco-of-pasquale-falco-chiara-rivetti": ("24 Jul 1767", "line.json: the day he was baptised"),
    "vincenzo-falco-of-vincenzo-falco-andreana-crisci": ("1 Feb 1792", "line.json: the day he was baptised"),
    "vincenzo-falco-of-pasquale-falco-chiara-rivetti": ("1793", "filed on the naming of him in his own marriage, which quotes no birth"),
    "maria-rosa-carfora": ("4 Nov 1831", "the quoted words give the day the baptism was given"),
    "pietro-carfora-of-raffaele-carfora-francesca-cioffi": ("12 Sep 1831", "the quoted words give the day the baptism was given"),
}
def birth_is_approximate(p):
    hand = NOT_A_BIRTH_DATE.get(p["slug"])
    if hand:
        if p.get("b") != hand[0]: sys.exit("NOT_A_BIRTH_DATE: %s was decided for %r and people.json now says %r: look at it again" % (p["slug"], hand[0], p.get("b")))
        return True
    return only_from(p, OWN_BIRTH, "b", "birth", "baptism")
def death_is_from_a_burial(p): return only_from(p, OWN_DEATH, "d", "death", "burial")

# ---------------------------------------------------------------- where did they die?
def plain(s):
    """The evidence as bare words: no markdown, no reader's note in brackets, the town hall («Casa Comunale») taken out, and no full stop in a time, an initial
    or «no.» to end a sentence early."""
    s = re.sub(r"\([^()]*\)", " ", re.sub(r"[*«»_\[\]…]", " ", str(s or "")))
    s = re.sub(r"\b([A-Z])\.(?= )", r"\1", s)
    s = re.sub(r"(?i)\bcasa\s+comunale", " townhall ", s); s = re.sub(r"(?i)\bdonna\s+di\s+casa\b", " housewife ", s)      # neither is where anyone died
    s = re.sub(r"(?<=\d)\.(?=\d)", ":", s); s = re.sub(r"(?i)\b([ap])\.\s?m\.", r"\1m", s); s = re.sub(r"(?i)\bno\.", " numero ", s)
    return re.sub(r"\s+", " ", s)
_DIED = r"\b(?:died|dead)\b"
SAYS_WHERE = [re.compile(r, re.I) for r in (
    r"\bmort[oa]\b[^.;]{0,40}?\b(?:nella|nel|in)\b[^.;]{0,30}?(?:casa|abitazione|ospedale|masseria|monastero|conservatorio)\b",
    r"\bè mort[oa]\b[^.;]{0,220}?\bnella casa\b",
    r"\bcasa\b[^.;]{0,140}?(?:(?:\bè|\be'|,) mort[oa]\b|\bdied\b)",
    r"\b(?:numero|number) [\w']+ ?,? (?:è )?(?:mort[oa]|died)\b",
    r"\b(?:at|in) (?:via|corso|villaggio|contrada)\b[^.;]{0,110}?(?:\bè mort[oa]\b|\bdied\b)",
    _DIED + r"[^.;]{0,110}?\b(?:at|in) (?:(?:his|her|their|the|a|an) [^.;,]{0,30}?(?:house|home|hospital|ospedale)\b|(?:the )?ospedale\b|(?:via|corso|villaggio|contrada|strada)\b)",
    _DIED + r" (?:in|at|nel) [^.;]{0,25}?(?:house|ospedale|conservatorio)\b",
    r"\bin the house\b[^.;]{0,140}?\bdied\b",
    r"\bhouse (?:in|at|on) [^.;]{0,120}?(?:\bdied\b|\bè mort[oa]\b)",
    r"\bobiit\b[^.;]{0,80}?\bin domo\b|\bin domo\b[^.;]{0,80}?\bobiit\b",
)]
def says_where_they_died(e):
    """Only for a death event (never a burial). False unless the quoted words say where the death happened, so a record nobody has quoted draws no place."""
    t = plain(e.get("evidence"))
    if kind_of(e) != "death" or re.match(r"\W*PROBABLE\b", t): return False
    return any(r.search(t) for r in SAYS_WHERE)
def death_place(p):
    """-> (place as written, "tree" | "record"), or (None, None). Never a burial place, a residence or the birth place."""
    if p.get("dp"): return p["dp"], "tree"
    e = next((e for e in own_events(p, OWN_DEATH) if e.get("place") and says_where_they_died(e)), None)
    return (e["place"], "record") if e else (None, None)

ROLE_SEX = {"father": "m", "grandfather": "m", "great-grandfather": "m", "great-grandfather of the children": "m", "son": "m", "husband": "m", "groom": "m",
            "father of the bride": "m", "father of the groom": "m", "mother": "f", "grandmother": "f", "great-grandmother": "f", "daughter": "f", "wife": "f",
            "bride": "f", "mother of the bride": "f", "mother of the groom": "f", "sister of the bride": "f", "wife of the son": "f", "midwife": "f"}
F_TOK = re.compile(r"\bher\b|\bnamed as (?:the |a )?(?:mother|wife|widow|bride|consenting mother|matrina|levatrice)\b|\bmother and declarant\b", re.I)
M_TOK = re.compile(r"\bhis\b|\bnamed as (?:the |a )?(?:father|husband|groom|consenting father)\b", re.I)
def clean_base(name): return re.sub(r"\s*\([^()]*\)\s*$", "", str(name or "")).strip()
def split_name(p):
    base = clean_base(p["name"]); sur = str(p.get("surname") or "")
    m = re.search(r"\s+" + re.escape(sur.title()) + r"\s*$", base, re.I)
    if m: return base[:m.start()].strip(), base[m.start():].strip()
    toks = base.split()
    f = fold(sur).split()
    if f and len(toks) > len(f) and fold(" ".join(toks[-len(f):])) == " ".join(f): return " ".join(toks[:-len(f)]), " ".join(toks[-len(f):])
    return base, sur.title()
def sex_table(people):
    """-> {slug: (sex, how)} with sex m, f or u. how: role (a household role), event (the register's own words), none (u). Nothing is taken from a given name."""
    out = {}
    for p in people:
        s = ROLE_SEX.get(p.get("role") or "")
        if s: out[p["slug"]] = (s, "role"); continue
        txt = " ".join(e.get("event") or "" for e in p.get("events") or [])
        f, m = bool(F_TOK.search(txt)), bool(M_TOK.search(txt))
        if f and not m: out[p["slug"]] = ("f", "event")
        elif m and not f: out[p["slug"]] = ("m", "event")
        else: out[p["slug"]] = ("u", "none")
    return out

HELD = {"adj": set(), "noname": set()}   # slugs who_is_drawable held back for a living neighbour / for no name; the undrawn list needs them
CONFLICTS = {}                                    # the people drop_conflicts removed, by slug
def who_is_drawable(all_people, rep):
    """The archive's own flag, then the extra belts. Returns the people who may go into the GEDCOM at all."""
    inf = jl(os.path.join(ROOT, "data", "living-by-inference.json"))
    inferred = {str(i) for i in inf.get("ids", [])} | {str(i) for i in inf.get("byHand", [])}
    overridden = {str(i) for i in inf.get("overridden", [])}
    inferred -= overridden
    by = {p["slug"]: p for p in all_people}
    living = {p["slug"] for p in all_people if p.get("living") or str(p.get("treeId")) in inferred}
    rep["living_flag_in_people_json"] = sum(1 for p in all_people if p.get("living"))
    rep["living_by_inference_extra"] = sum(1 for p in all_people if not p.get("living") and str(p.get("treeId")) in inferred)
    def dated(p): return bool(p.get("b") or p.get("d") or own_event(p, OWN_BIRTH) or own_event(p, OWN_DEATH))
    keep, adj, noname = [], 0, 0
    for p in all_people:
        if p["slug"] in living: continue
        if not dated(p) and any(r["slug"] in living for k in ("parents", "spouses", "children") for r in p.get(k) or []):
            adj += 1; HELD["adj"].add(p["slug"]); continue
        if not clean_base(p["name"]) or p.get("surname") in (None, "", "—") or "unnamed" in p["name"].lower():
            noname += 1; HELD["noname"].add(p["slug"]); continue
        keep.append(p)
    rep["undated_beside_a_living_person_omitted"] = adj
    rep["no_name_not_drawn"] = noname
    return keep

def gedcom(people, path, sexes, rep):
    ids = {p["slug"] for p in people}
    bys = {p["slug"]: p for p in people}
    out = ["0 HEAD", "1 CHAR UTF-8"]
    fams, fam_of_child, fam_of_spouse = {}, {}, collections.defaultdict(list)
    def fam(h, w):
        k = (h or "", w or "")
        if k not in fams: fams[k] = "@F%d@" % (len(fams) + 1)
        return fams[k]
    def usable_parents(p):
        ps = [r for r in p.get("parents") or [] if r["slug"] in ids and "superseded" not in r and "sameAs" not in r]
        return ps
    link_via = {}
    same_sex_pairs = 0
    for p in people:
        par = usable_parents(p)
        if not par: continue
        men = [r for r in par if sexes[r["slug"]][0] == "m"]; wom = [r for r in par if sexes[r["slug"]][0] == "f"]
        unk = [r for r in par if sexes[r["slug"]][0] == "u"]
        # prefer a parent read in a register to one only the family tree gives
        rank = lambda r: 0 if set(r.get("vias") or [r.get("via")]) & {"register", "line"} else 1
        men.sort(key=rank); wom.sort(key=rank); unk.sort(key=rank)
        f = men[0] if men else None; m = wom[0] if wom else None
        # a parent of unknown sex fills the free place; the place is only where the page draws them, their sex stays `u`
        if not f and unk: f = unk.pop(0)
        if not m and unk: m = unk.pop(0)
        if not f and not m: continue
        if len(par) >= 2 and (not f or not m): same_sex_pairs += 1
        fam_of_child[p["slug"]] = fam(f and f["slug"], m and m["slug"])
        link_via[p["slug"]] = (rank(f) if f else None, rank(m) if m else None)
    for p in people:
        for s in p.get("spouses") or []:
            if s["slug"] in ids:
                x, y = sexes[p["slug"]][0], sexes[s["slug"]][0]
                if x == y and x != "u": rep["spouse_pairs_same_sex_as_recorded"] = rep.get("spouse_pairs_same_sex_as_recorded", 0) + 1; continue
                # husband slot: the man if one is known, else the woman's partner, else the earlier slug; the slot is where the page draws them, not a claim
                a, b = (p["slug"], s["slug"]) if (x == "m" or y == "f" or (x == "u" and y == "u" and p["slug"] < s["slug"])) else (s["slug"], p["slug"])
                k = fam(a, b)
                if k not in fam_of_spouse[p["slug"]]: fam_of_spouse[p["slug"]].append(k)
    rep["child_links_with_one_parent_only_because_the_pair_came_out_one_sex"] = same_sex_pairs
    bounds = {}
    for p in people:
        g, s = split_name(p)
        out += ["0 @%s@ INDI" % p["slug"], "1 NAME %s /%s/" % (g.replace("/", " "), s.replace("/", " ")), "1 SEX %s" % sexes[p["slug"]][0].upper()]
        b = p.get("b") or (first_of(p, OWN_BIRTH, "birth") or {}).get("date")
        bpl = p.get("bp") or (first_of(p, OWN_BIRTH, "birth") or {}).get("place")
        d = p.get("d") or (first_of(p, OWN_DEATH, "death") or {}).get("date")
        dpl = death_place(p)[0]
        if b or bpl:
            out.append("1 BIRT")
            if b and not BOUND.match(b) and year_of(b): out.append("2 DATE %s%s" % ("ABT " if birth_is_approximate(p) else "", b))
            if bpl: out.append("2 PLAC %s" % bpl)
        # the DEAT line itself says only that the person has died, so it is written whether or not a place of death is
        if d or p.get("dp") or own_event(p, OWN_DEATH):
            out.append("1 DEAT")
            if d and BOUND.match(d) and year_of(d): bounds[p["slug"]] = year_of(d)
            elif d and year_of(d): out.append("2 DATE %s%s" % ("ABT " if death_is_from_a_burial(p) else "", d))
            if dpl: out.append("2 PLAC %s" % dpl)
        if p["slug"] in fam_of_child: out.append("1 FAMC %s" % fam_of_child[p["slug"]])
        for fx in fam_of_spouse.get(p["slug"], []): out.append("1 FAMS %s" % fx)
    for (h, w), fx in fams.items():
        out.append("0 %s FAM" % fx)
        if h: out.append("1 HUSB @%s@" % h)
        if w: out.append("1 WIFE @%s@" % w)
        for cid, f in fam_of_child.items():
            if f == fx: out.append("1 CHIL @%s@" % cid)
    out.append("0 TRLR")
    io.open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    return link_via, bounds

# ---------------------------------------------------------------- places the archive has already placed
def town_points():
    pts = {}
    for line in io.open(os.path.join(ROOT, "data", "era-towns.tsv"), encoding="utf-8"):
        if line.startswith("#") or not line.strip(): continue
        c = line.rstrip("\n").split("\t")
        if len(c) < 3 or c[0] == "town": continue
        pts[c[0]] = (float(c[1]), float(c[2]), c[3] if len(c) > 3 else "")
    return pts

def seed_place_map(atlas, rep):
    """data/era-ground.tsv decided, for every place string AS PRINTED in people.json, the town it belongs to (column 4) and REFUSED a string that is a
    country only, a ship, a journey or a string that carries another person's birth: those rows have no town and stay unresolved here. data/era-towns.tsv
    holds each town's point. The country is the Atlas's own geo.country_of on the point, never a guess from the string; a Record Atlas place is linked
    only where it has the same name within 15 km."""
    sys.path.insert(0, os.path.join(atlas, "scripts")); import geo
    cj = jl(os.path.join(atlas, "data", "countries.json"))["countries"]
    pj = jl(os.path.join(atlas, "data", "places.json"))["places"]
    byname = collections.defaultdict(list)
    for x in pj:
        for nm in [x["name"]] + [n["n"].split(",")[0] for n in x.get("names", [])]: byname[fold(nm)].append(x)
    pm_path = os.path.join(OUT, "place_map.json")
    pm = jl(pm_path) if os.path.exists(pm_path) else {}
    pts = town_points()
    seeded = 0
    for line in io.open(os.path.join(ROOT, "data", "era-ground.tsv"), encoding="utf-8"):
        if line.startswith("#") or not line.strip(): continue
        c = line.rstrip("\n").split("\t")
        if len(c) < 4 or c[0] == "place": continue
        raw, town = c[0], c[3].strip()
        if not town or town not in pts or (pm.get(raw) or {}).get("lat") is not None: continue
        lat, lon, how = pts[town]
        iso = geo.country_of(lat, lon)
        if not iso: continue
        hit = next((x for x in byname.get(fold(town), []) if x.get("country") == iso and km(lat, lon, x["lat"], x["lon"]) <= 15), None)
        pm[raw] = {"name": town, "lat": lat, "lon": lon, "country": cj.get(iso, {}).get("name", iso), "iso": iso, "atlas_id": hit["id"] if hit else None,
                   "how": "data/era-ground.tsv town; point from data/era-towns.tsv (%s); country by the Atlas's geo.country_of" % how}
        seeded += 1
    added = 0
    ap_ = os.path.join(OUT, "place-additions.json")
    if os.path.exists(ap_):
        for k, v in jl(ap_)["places"].items():
            if (pm.get(k) or {}).get("lat") is None: pm[k] = v; added += 1
    io.open(pm_path, "w", encoding="utf-8").write(json.dumps(pm, indent=1, ensure_ascii=False))
    rep["place_strings_from_era_ground"] = seeded; rep["place_strings_from_additions"] = added
    print("place_map: %d place strings from era-ground.tsv, %d from place-additions.json" % (seeded, added))

# ---------------------------------------------------------------- colour from the Atlas catalogue
def surname_groups(atlas, people):
    sys.path.insert(0, os.path.join(atlas, "scripts")); import surname_variants as sv
    cat = sv.load()
    out = {}
    for p in people:
        sur = split_name(p)[1]
        hit = sv.lookup(cat, sur) if sur else None
        if hit and hit[2] == "member": out[p["slug"]] = (hit[0]["id"], hit[0]["name"], True)
        else: out[p["slug"]] = (fold(sur).replace(" ", ""), sur.title() if sur.isupper() else sur, False)
    return out

def build(a, rep):
    os.makedirs(OUT, exist_ok=True)
    allp = jl(os.path.join(DATA, "people.json"))
    rep["people_in_people_json"] = len(allp)
    people = who_is_drawable(allp, rep)
    rep["offered_to_the_converter"] = len(people)
    sexes = sex_table(people)
    rep["sex_from"] = dict(collections.Counter(v[1] for v in sexes.values()))
    rep["sex_counts_offered"] = dict(collections.Counter(v[0] for v in sexes.values()))
    ged = os.path.join(OUT, "people.ged")
    link_via, bounds = gedcom(people, ged, sexes, rep)
    slugs = {p["slug"]: p["slug"] for p in people}
    io.open(os.path.join(OUT, "slugs.json"), "w", encoding="utf-8").write(json.dumps(slugs, ensure_ascii=False))
    atlas = atlas_path(); seed_place_map(atlas, rep)
    tree, pm = os.path.join(OUT, "tree.json"), os.path.join(OUT, "place_map.json")
    cmd = [sys.executable, os.path.join(TP, "gedcom_to_tree.py"), ged, "--out", tree, "--place-map", pm, "--atlas", atlas, "--living", "omit",
           "--lines", "8", "--slugs", os.path.join(OUT, "slugs.json"), "--title", "Roots & Routes",
           "--subtitle", "Explore the family tree ten ways: by generation, place, era and relationship. Click anyone and every view follows."]
    run(cmd)
    t = jl(tree)
    grp = surname_groups(atlas, people)
    counts = collections.Counter(grp[p["id"]][:2] for p in t["people"] if p["id"] in grp)
    top = [g for g, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0][1]))][:7]
    idx = {g: i for i, g in enumerate(top)}
    pmj = jl(pm)
    ok = lambda k: bool(k) and pmj.get(k) and pmj[k].get("lat") is not None and pmj[k].get("name")
    by = {p["slug"]: p for p in people}
    bpe = 0
    for p in t["people"]:
        src = by[p["id"]]
        g = grp[p["id"]]
        p["line"] = idx.get(g[:2], 7)
        if g[2]: p["sk"] = g[0]          # the catalogue's family id, for the Surnames view; a name the catalogue lacks is grouped by its own folded spelling there
        p["page"] = "/people/%s/" % p["id"]
        own_bp = src.get("bp") or (first_of(src, OWN_BIRTH, "birth") or {}).get("place")
        if not ok(own_bp): p["bpe"] = 1; bpe += 1
        fv = link_via.get(p["id"])
        if fv:
            if p.get("father") and fv[0] is not None: p["fg"] = 0 if fv[0] else 2
            if p.get("mother") and fv[1] is not None: p["mg"] = 0 if fv[1] else 2
        if p["id"] in bounds:     # «dead by 1878» / «before 1825» is a limit, not the year of death: no year of death is recorded (dye)
            lim = bounds[p["id"]]
            if p.get("dy") is None or p["dy"] > lim: p["dy"] = lim
            p["dye"] = True; p.pop("dya", None)
        # FULL DATES (bd, dd): people.json's own `b` / `d` string, byte for byte as the person page prints it ("22 Feb 1882", "Mar 19 1950", "June 7 1878"), only where
        # a day is known and nothing approximates it. A year, a month and year, "Circa 1850", "before 5 Mar 1840" or "dead by ..." gets NO field (by / dy and bye / dye
        # carry those). Dead people only: this loop sees only the people who_is_drawable() let through (never living, never living-by-inference); the `living` test is a
        # second belt, and the check after the loop refuses to write if any person carries bd / dd while people.json flags them living.
        if not src.get("living"):
            if FULLDATE.match(str(src.get("b") or "")) and not birth_is_approximate(src): p["bd"] = src["b"]
            if FULLDATE.match(str(src.get("d") or "")) and not death_is_from_a_burial(src): p["dd"] = src["d"]
    # CORRECTIONS COUNT (cx): how many rows of site/src/data/corrections.json name this person in their explicit `who` list (person slugs). A count only, never what a
    # correction says; omitted when 0; never for a living person (a `who` that names one stops the build) and only for people drawn here. The person page prints the same
    # count from the same field, so the two agree.
    cxn = collections.Counter(s for r in jl(os.path.join(DATA, "corrections.json")) for s in (r.get("who") or []))
    unknown = [s for s in cxn if s not in by]
    if unknown: sys.exit("corrections.json `who` names a slug that is not in people.json: %s" % unknown[:5])
    livewho = [s for s in cxn if by[s].get("living")]
    if livewho: sys.exit("corrections.json `who` names a living person: %s" % livewho[:5])
    for p in t["people"]:
        if cxn.get(p["id"]): p["cx"] = cxn[p["id"]]
    rep["people_with_corrections_count"] = sum(1 for p in t["people"] if "cx" in p)
    rep["people_named_in_corrections_but_not_drawn"] = sorted(s for s in cxn if s not in {p["id"] for p in t["people"]})
    leak = [p["id"] for p in t["people"] if ("bd" in p or "dd" in p) and by[p["id"]].get("living")]
    if leak: sys.exit("a living person carries a full date in the tree: %s" % leak[:5])
    rep["people_with_full_birth_date"] = sum(1 for p in t["people"] if "bd" in p)
    rep["people_with_full_death_date"] = sum(1 for p in t["people"] if "dd" in p)
    rep["people_drawn_at_a_relatives_birth_place"] = bpe
    t["lines"] = [{"sur": g[1], "host": HOST} for g in top] + [{"sur": "Other", "host": HOST}]
    t["meta"].update({"rowLabel": "Surname family", "lineLabel": "Surname family"})
    drop_conflicts(t, tree)
    came = {p["id"]: death_place(by[p["id"]]) for p in t["people"]}
    rep["death_places_drawn_from"] = dict(collections.Counter(came[p["id"]][1] for p in t["people"] if p.get("dp")))
    # an event row names a place, and the page does not give it as the place of death: a burial, or quoted words that do not say where they died
    rep["event_place_not_taken_as_place_of_death"] = sorted(i for i, v in came.items() if not v[0] and any(str(e.get("place") or "").strip("— ") for e in own_events(by[i], OWN_DEATH)))
    t["undrawn"] = undrawn_people(allp, t, sexes_all=sex_table(allp), rep=rep)
    io.open(tree, "w", encoding="utf-8").write(json.dumps(t, ensure_ascii=False, separators=(",", ":")))
    rep["colour_families"] = [g[1] for g in top]

def _year(s):
    m = re.search(r"\b(\d{4})\b", str(s or "")); return int(m.group(1)) if m else None

def undrawn_people(allp, t, sexes_all, rep):
    """EVERY dead person the archive publishes who the maps did not draw, as an unplaced card (the Atlas Tree Canvas draws `undrawn` entries that carry details; the
    Roots page lists them under «Not drawn yet»). A person who is living, possibly living (flagged living, held back for a living neighbour, or a birth inside the converter's 110-year floor with no death) is carried only as a name-and-family card with `living: true`, never with a date. Placeholders (no usable name) are drawn as «Unknown» with their family
    links and `placeholder: true`. The 23 whose death precedes their estimated birth carry the death only (the estimate is dropped) and `why: "conflict"`.
    Fields: id, name, why, given, sur, sex, by, dy, bye, dye, bd, dd, father, mother, spouse, kids, role, page, placeholder. Dates are people.json's own strings
    (bd / dd only where a day is known), the same rule as the drawn people."""
    drawn = {p["id"] for p in t["people"]}
    by = {p["slug"]: p for p in allp}
    floor = datetime.date.today().year - 110
    def links(p):
        par = [r["slug"] for r in p.get("parents") or [] if r["slug"] in by]
        men = [s for s in par if sexes_all[s][0] == "m"]; wom = [s for s in par if sexes_all[s][0] == "f"]; unk = [s for s in par if sexes_all[s][0] == "u"]
        f = men[0] if men else (unk.pop(0) if unk else None); m = wom[0] if wom else (unk.pop(0) if unk else None)
        return f, m, [r["slug"] for r in p.get("spouses") or [] if r["slug"] in by], [r["slug"] for r in p.get("children") or [] if r["slug"] in by]
    out, why_n, skipped = [], collections.Counter(), collections.Counter()
    LIVING_IDS = set()
    for p in allp:
        s = p["slug"]
        if s in drawn: continue
        b0, d0 = p.get("b") or "", p.get("d") or ""
        by0 = _year(b0)
        # possibly living: flagged living, held back for a living neighbour, or a birth inside the 110-year floor with no death (and not a recorded conflict)
        poss = bool(p.get("living") or s in HELD["adj"] or (s not in CONFLICTS and not d0 and by0 is not None and by0 > floor))
        if poss:
            # a LIVING CARD (David, 17 Nov 2026; widened the same day to the 12 beside a living person and the 2 inside the floor): name and family links only. No dates, place, role, page link or count; `living: true`. The Roots pages that carry it are noindex.
            g, sur = split_name(p); f, m, sp, kids = links(p)
            e = {"id": s, "name": clean_base(p.get("name")), "why": "living", "sex": sexes_all[s][0], "given": g, "sur": sur,
                 "father": f, "mother": m, "spouse": sp, "kids": kids, "living": True}
            out.append(e); why_n["living"] += 1; LIVING_IDS.add(s); continue
        b, d = p.get("b") or "", p.get("d") or ""
        by_, dy_ = _year(b), _year(d)
        if s in CONFLICTS: why, by_, b = "conflict", None, ""
        elif by_ is None and dy_ is None: why = "year"
        else: why = "other"
        base = clean_base(p.get("name"))
        placeholder = s in HELD["noname"] or not base or "unnamed" in base.lower() or p.get("surname") in (None, "", "—")
        f, m, sp, kids = links(p)
        e = {"id": s, "name": "Unknown" if placeholder else base, "why": why, "sex": sexes_all[s][0]}
        if not placeholder:
            g, sur = split_name(p); e["given"] = g; e["sur"] = sur
        bya = by_ is not None and (birth_is_approximate(p) or not exact_date(b))
        burial = bool(d) and death_is_from_a_burial(p)
        limit = bool(BOUND.match(d))
        dye = dy_ is not None and limit                                    # a limit: no year of death is recorded
        dya = dy_ is not None and not limit and (burial or not exact_date(d))
        # born after 1920: a row that said «year of death not recorded» goes on saying it
        if by_ is not None and by_ > 1920 and dy_ is not None and not FULLDATE.match(d) and not re.fullmatch(r"\d{4}", d.strip()): dye = True
        e.update({"by": by_, "dy": dy_, "bye": bool(bya), "dye": bool(dye),
                  "father": f, "mother": m, "spouse": sp, "kids": kids, "role": p.get("role") or None, "page": "/people/%s/" % s})
        if dya: e["dya"] = True
        if by_ is not None and FULLDATE.match(b) and not birth_is_approximate(p): e["bd"] = b
        if FULLDATE.match(d) and not burial: e["dd"] = d
        if placeholder: e["placeholder"] = True
        why_n[why] += 1; out.append(e)
    rep["undrawn_listed"] = len(out); rep["undrawn_by_why"] = dict(why_n); rep["undrawn_placeholders"] = sum(1 for e in out if e.get("placeholder"))
    rep["undrawn_held_out_and_not_named"] = dict(skipped)
    LIVING_KEYS = {"id", "name", "why", "sex", "given", "sur", "father", "mother", "spouse", "kids", "living"}
    for e in out:
        if e["id"] in LIVING_IDS:
            assert set(e) == LIVING_KEYS and e["living"] is True, "a living card carries more than name and family: %s" % e["id"]
        else:
            assert "living" not in e, "a non-living card is marked living: %s" % e["id"]
    # living cards go out only on pages that are noindex: refuse to write them if the page that carries them is indexable
    if any(e.get("living") for e in out):
        for f_ in ("view.html.js",):
            src_ = io.open(os.path.join(DATA, "..", "pages", "roots", f_), encoding="utf-8").read()
            if "noindex" not in src_: sys.exit("living cards are in tree.json but site/src/pages/roots/%s is not noindex" % f_)
    # a link may only name someone this tree carries: a living relative, or one held back, is not named by id either
    ids = drawn | {e["id"] for e in out}
    for e in out:
        for k in ("father", "mother"):
            if e[k] not in ids: e[k] = None
        e["spouse"] = [x for x in e["spouse"] if x in ids]; e["kids"] = [x for x in e["kids"] if x in ids]
    out.sort(key=lambda e: (e["name"], e["id"]))
    return out

def drop_conflicts(t, tree):
    """A person whose recorded death comes before their birth, or more than 110 years after it, is not one life. They are not drawn, they are named in tree.report.json (conflicts) for the
    research to settle, and every relation to them is removed so the page stays symmetric."""
    bad = {p["id"] for p in t["people"] if p.get("dy") is not None and not 0 <= p["dy"] - p["by"] <= 110}
    rep_path = os.path.splitext(tree)[0] + ".report.json"; rep = jl(rep_path)
    rep["conflicts"] = [{"id": p["id"], "born": p["by"], "died": p["dy"], "birth_is_an_estimate": bool(p.get("bye"))} for p in t["people"] if p["id"] in bad]
    if bad:
        for p in t["people"]:
            if p["id"] in bad: CONFLICTS[p["id"]] = p
        t["people"] = [p for p in t["people"] if p["id"] not in bad]
        for p in t["people"]:
            for k in ("father", "mother"):
                if p.get(k) in bad: p[k] = None; p.pop("fg" if k == "father" else "mg", None)
            p["spouse"] = [x for x in p["spouse"] if x not in bad]; p["kids"] = [x for x in p["kids"] if x not in bad]
        if t.get("focus") in bad: t["focus"] = t["people"][0]["id"]
        print("conflicts: %d people whose death is before their birth (or over 110 years) are not drawn" % len(bad))
    io.open(rep_path, "w", encoding="utf-8").write(json.dumps(rep, indent=1, ensure_ascii=False))

def write_roots_links(tree):
    """site/public/roots-links.json: the people Roots & Routes DRAWS (one id each). A person's page offers «Where they lived» only for those."""
    ids = sorted(p["id"] for p in jl(tree)["people"])
    out = {"note": "The people Roots & Routes draws, by person id (slug). Made by tools/build-tree-page.py; do not edit by hand.", "people": ids}
    io.open(os.path.join(ROOT, "site", "public", "roots-links.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print("roots-links: %d people" % len(ids))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        try: have = jl(os.path.join(OUT, "tree.json"))["meta"]["inputs"]
        except Exception: print("tree page: not built yet. python3 tools/build-tree-page.py"); sys.exit(1)
        if have != inputs_hash(): print("tree page is STALE: the people, the living list, era-ground, the place map or the builder changed since it was built.\n  python3 tools/build-tree-page.py"); sys.exit(1)
        print("tree page is current"); return
    rep = {}
    build(a, rep)
    tree = os.path.join(OUT, "tree.json"); pm = os.path.join(OUT, "place_map.json"); ad = os.path.join(OUT, "atlas-data.json"); page = os.path.join(OUT, "roots.html")
    run([sys.executable, os.path.join(TP, "build_atlas_data.py"), "--atlas", atlas_path(), "--tree", tree, "--place-map", pm, "--out", ad])
    t = jl(tree); t["meta"]["inputs"] = inputs_hash()
    io.open(tree, "w", encoding="utf-8").write(json.dumps(t, ensure_ascii=False, separators=(",", ":")))
    # the adapter's own numbers go beside the converter's in tree.report.json
    rp = os.path.join(OUT, "tree.report.json"); r = jl(rp)
    r["adapter"] = rep
    r["people_drawn"] = len(t["people"])
    io.open(rp, "w", encoding="utf-8").write(json.dumps(r, indent=1, ensure_ascii=False))
    write_roots_links(tree)
    tpl = os.path.join(TP, "tree-views.template.html")
    run([sys.executable, os.path.join(TP, "build_page.py"), "--template", tpl, "--tree", tree, "--atlas-data", ad, "--out", page, "--ext", EXT])
    run([sys.executable, os.path.join(TP, "check_tree_page.py"), "--tree", tree, "--atlas-data", ad, "--page", page])

if __name__ == "__main__": main()
