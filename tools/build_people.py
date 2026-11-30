#!/usr/bin/env python3
"""One person, everything the archive knows about them, and who they belong to.

Until now a person page was built from households.json alone. That file is the
register work — it is excellent on Arienzo before 1850 and nearly empty after
it, because the later generations lived at Arpaia and Brisbane and left civil
records this archive holds as citations, not as reconstructed households. So
Angelo Zampiello's page showed one box: him, in his father's house, with no
wife and no children — while the Ferrara page three clicks away named his wife
and five of his children.

The family tree has those edges. It has 427 people and full parent, spouse,
child and sibling links. It is also unverified, which is why the archive never
let it near a person page.

The answer is not to choose. It is to merge the two and SAY WHICH IS WHICH on
every single edge:

    register   the relationship is written in a record this archive has read
    tree       the relationship comes from the family tree and is unverified
    both       both say so

The merge is where this could go wrong, so the rule is narrow and its basis is
published per person:

  – a household person and a tree person are the same person only when the
    normalised name matches AND either their years agree, or the name is unique
    on both sides;
  – "name and dates" and "name alone" are recorded differently, and the page
    says which it used;
  – if two tree people share the name and neither matches on years, NOTHING is
    merged. Three Maria Falco is the reason this archive exists in this form.

A living person carries a name, their place in the family and their town and
country, and NOTHING ELSE — no dates, no events, no records, no street — under
the living-people standard, version 2, which David set on 16 October 2026. Who
is living is NOT decided here: it is the kit's one rule (kit/tools/living_rule.py,
reached through tools/living_v2.py) — born 80 years ago or less, with no death or
burial recorded, and no public source. The tree's own `alive` flag, which marks a
man born in 1832 as alive, is not the test. A POSSIBLE MINOR is held out: no page,
and not named as anybody's relative. The kit holds out an undated person with a
living parent; since David's ruling of 25 October 2026 this archive adds, through
tools/living_v2.py, a person born 18 years ago or less and an undated person with a
parent born 1975 or later (the kit's own rule still makes the call: see the HELD OUT
step below).
"""
import json, re, collections, os, unicodedata, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import living_v2 as lv
lr = lv.lr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(ROOT, *p)

# AN EVENT IS THIS PERSON'S OWN ONLY IF IT IS *THEIR* BIRTH OR DEATH.
#
# Added 11 October 2026. Six member rows entered that morning used the event
# «birth of his son» and «birth of her son» for the PARENT who declared the
# child. Everything in this file that asks «is this a birth?» asked it with
# `.startswith("birth")`, so the father's row was read as the father's own
# birth and GIUSEPPE FALCO, born about 1842, was published as born on
# 23 February 1885 — the day he walked into the Casa Comunale to register his
# son. The same for Clemente Falco, Pasquale Crisci and three women.
#
# The rows are now written the way the rest of the file writes them —
# «named as father in his son's birth act» — and this is the guard that makes
# the convention enforceable rather than remembered. A row may say «birth»,
# or «birth, …»; it may not say «birth OF somebody else».
def own_event(ev, kind):
    """Is `ev` this person's own birth/death, as opposed to someone else's?"""
    ev = str(ev or "").strip().lower()
    if not ev.startswith(kind): return False
    rest = ev[len(kind):].lstrip()
    return not rest.startswith("of ")

households = json.load(open(path("site/src/data/households.json")))
line       = json.load(open(path("site/src/data/line.json")))
tree       = json.load(open(path("data/myheritage-falco-tree.json")))

# ---------------------------------------------------------------- helpers

def strip_ticks(n):
    """Drop the tree's verification ticks and any punctuation they leave behind.
    The anchor arrives as «David Ivan Defranceski, ✔ ⭐» and the trailing comma
    survived, so his own name failed to match itself between two files."""
    n = re.sub(r"[✔⭐★⚠]", "", str(n or ""))
    return re.sub(r"[,;·\s]+$", "", n).strip()

def clean(s):
    """Drop parenthetical married names and collapse space — the shape the old
    people.js used, kept identical so existing /people/<slug> URLs survive."""
    s = re.sub(r"\s*\(.*?\)\s*", " ", strip_ticks(s))
    return re.sub(r"\s+", " ", s).strip()

def kebab(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", s))

def norm(s):
    return clean(s).lower()

def years(*bits):
    out = set()
    for b in bits:
        for m in re.finditer(r"\b(1[6-9]\d\d|20\d\d)\b", str(b or "")):
            out.add(int(m.group(1)))
    return out

def surname_of(n):
    parts = clean(n).split()
    if len(parts) < 2: return "—"
    if len(parts) > 2 and parts[-2].lower() in {"di","de","del","della","lo","la","d'"}:
        return (parts[-2] + " " + parts[-1]).upper()
    return parts[-1].upper()

def is_placeholder(n):
    n = strip_ticks(n)
    return (not n) or n.lower().startswith("unknown") or "[" in n

# ------------------------------------------------------- the direct line
#
# A generation is NOT identified by its forename. Matching on the name alone
# labelled four different Matteo Falco "Generation 1" — including the
# *possidente* of strada Porta di Sopra, whom this archive has always said is
# unjoined — and three Vincenzo Falco "Generation 3".
#
# line.json names both the ancestor AND their spouse for all nine generations,
# so a generation is identified by THE COUPLE. That is the identification the
# archive already publishes; nothing new is asserted here.

def forms(n):
    """"Andrea / Andreana Crisci" is one woman written two ways."""
    raw = re.sub(r"\s+", " ", strip_ticks(n or "")).strip()
    n = clean(n)
    out = {norm(n)}
    # "Adriana (Andreana) Crisci" is the same thing done with brackets: the
    # archive's line file spells generation three's wife that way and every
    # act spells her ANDREANA CRISCI, so the two never met and generation
    # three went unassigned. Emit the name WITHOUT the bracket, and the name
    # with the bracketed word PUT IN PLACE OF the word before it. Never the
    # bracketed word on its own — "Giuseppa Ferrara (Zampiello)" is a married
    # surname, and "Zampiello" alone would match the wrong people.
    if "(" in raw and ")" in raw:
        m = re.search(r"(\S+)\s*\(([^)]*)\)", raw)
        if m:
            out.add(norm(raw[:m.start(1)] + m.group(2) + raw[m.end(0):]))
    if "/" in n:
        head = n.split("/")[0].strip().split()
        tail = n.split("/")[-1].strip().split()
        # "Pasquale / Pascuale Falco" -> "Pasquale Falco", "Pascuale Falco"
        if tail and len(tail) > 1:
            out.add(norm(" ".join(head[:1] + tail[1:])))
            out.add(norm(" ".join(tail)))
        for piece in n.split("/"):
            out.add(norm(piece))
    return {f for f in out if f}

GEN = []
for g in line:
    GEN.append((g, forms(g["name"]), forms(g.get("spouse"))))

def generation_of(name, spouse_names):
    """The generation whose ancestor AND spouse both match. None otherwise."""
    nm = norm(name)
    sp = {norm(x) for x in spouse_names}
    hits = [g for g, nf, sf in GEN if nm in nf and (sf & sp)]
    return hits[0] if len(hits) == 1 else None

# ---------------------------------------------------- who is really living

by_id = {p["id"]: p for p in tree if p.get("id")}
anchor = next((p for p in tree if p.get("rel") == "This is you"), None)
spouse_of_anchor = None
if anchor:
    for e in anchor.get("relatives") or []:
        if (e.get("rel") or "").lower() in ("your wife", "your husband", "your spouse"):
            spouse_of_anchor = by_id.get(e["id"])

def edges(p, want):
    return [e["id"] for e in (p.get("relatives") or [])
            if (e.get("rel") or "").lower().endswith(want)]

ANCESTORS = set()
# How each of the anchor's wife's ancestors is related to the anchor, in words
# («your wife's grandmother»). A relationship is what a living person is allowed
# to show, so the roster and the person page carry it.
ANCESTOR_REL = {}
if spouse_of_anchor:
    frontier, seen = [(spouse_of_anchor["id"], 0)], {spouse_of_anchor["id"]}
    while frontier:
        pid, depth = frontier.pop(0)
        p = by_id.get(pid)
        if not p: continue
        for want in ("mother", "father"):
            for aid in edges(p, want):
                if aid in seen: continue
                seen.add(aid); ANCESTORS.add(aid); frontier.append((aid, depth + 1))
                d = depth + 1
                ANCESTOR_REL[aid] = (f"your wife's {want}" if d == 1
                                     else f"your wife's grand{want}" if d == 2
                                     else f"your wife's great-grand{want}" if d == 3
                                     else f"your wife's {d - 2}\u00d7 great-grand{want}")

def birth_year(p):
    m = re.search(r"\b(1[6-9]\d\d|20\d\d)\b", str(p.get("b") or ""))
    return int(m.group(1)) if m else None

# line.json marks a generation living in the archive's own words. That
# marking wins over anything the tree says.
LINE_LIVING = {clean(g["name"]).lower() for g in line if g.get("living") is True}
# An explicit `living: false` in line.json is the archive stating that someone
# the tree still flags as alive has died. The tree is not re-exported every
# time somebody dies; this file is the archive's own word and it wins.
LINE_DEAD = {clean(g["name"]).lower() for g in line if g.get("living") is False}

def merge_guard(p):
    """MERGE ELIGIBILITY ONLY, and not the living-people test.

    Whether somebody is living is decided further down by the kit's one rule
    (see classify below). This is the older, deliberately cautious question
    «could this tree row be somebody the registers must not be joined to on a
    guess?», and it is asked only by the couple-pairing and the exact-date merges:
    a tree row that still carries the tree's «alive» flag, and was born in 1920 or
    later or has no birth year, is not offered to a register household by those
    passes. Its behaviour is unchanged from before the standard moved, so the
    graph's merges do not move with it. It decides nothing about publication.
    """
    if is_placeholder(p.get("name")):
        return False
    nm = clean(p.get("name")).lower()
    if nm in LINE_DEAD:
        return False                     # the archive says they have died
    if nm in LINE_LIVING:
        return True
    if not p.get("alive"):
        return False
    by = birth_year(p)
    if by is not None and by < 1920:
        return False
    return True

# households.json does not use one word for a child. It uses «child», but also
# «daughter» and «son», and reading only «child» dropped real children into the
# parents' row — which is how Chiara Rivetti came to have her own father and
# mother listed as her husbands.
#
# «declarant» is the one role that must NEVER become kinship. A declarant is
# the man who walked to the town hall; he is very often a neighbour, and the
# whole point of the 1828 «parente della defunta» find is that the register
# says so explicitly WHEN he is kin. Turning every witness into family would
# throw that away.
PARENT_ROLES = {"father", "mother", "head", "husband", "wife"}
CHILD_ROLES  = {"child", "daughter", "son"}
NOT_KIN      = {"declarant", "—", ""}
# A grandson named after the head of the house is not the head. «Vincenzo Falco
# (of Angelo, of Via Corso)», married 1874, reads as «Vincenzo Falco» once the
# bracket is dropped, and until 30 November 2026 he was numbered generation
# three beside his grandfather and drawn as generation four's father.
NOT_HEAD     = CHILD_ROLES | {"grandchild", "witness", "declarant"}

# ------------------------------------------------- the household side

hh_people = {}        # key -> record
hh_order = []
for h in households:
    for m in h["members"]:
        # IDENTITY IS THE HOUSEHOLD'S id, NOT ITS DISPLAY NAME.
        #
        # Until 23 September 2026 this key was `h["name"] + "|" + person`, so a
        # household's identity WAS the string shown on the page. Renaming one
        # meant rewriting every member's back-reference in lockstep, and a
        # publishing script that appended instead of looking up produced a
        # second household nothing could see — four of them in one night. The
        # name is still parsed for the couple, because "X & Y" is the archive's
        # statement of who the parents are; it is data. It is no longer the key.
        key = h["id"] + "|" + m["person"]
        if key not in hh_people:
            hh_people[key] = {
                "name": strip_ticks(m["person"]), "household": h["name"],
                "hid": h["id"],
                "role": m["role"], "events": [],
            }
            hh_order.append(key)
        p = hh_people[key]
        if m["role"] not in CHILD_ROLES and p["role"] in CHILD_ROLES:
            p["role"] = m["role"]
        if m.get("event") and m["event"] != "—":
            p["events"].append({k: m.get(k) for k in ("event","date","place","evidence","ark")})
        elif m.get("evidence"):
            p["events"].append({"event": "named", **{k: m.get(k) for k in ("date","place","evidence","ark")}})

_pre_join_order = list(hh_order)
_pre_join = {k: (hh_people[k]["name"], hh_people[k]["household"]) for k in hh_order}

# A woman is a daughter in her father's house and a wife in her husband's, and
# households.json keys people by household, so she arrives here as two records.
# Chiara Rivetti was a child in "Nicola Rivetti & Anna di Ruggio" and the head
# of "Pasquale Falco & Chiara Rivetti" — and her husband's page listed her
# twice, as two different wives.
#
# The old design kept them apart on purpose, because this parish has three
# Maria Falco and four Pasquale, and merging on a name is how an archive
# invents people. So the join is only made when the name leaves NO room:
# exactly one child of that name in the whole file, and exactly one head. Where
# a name repeats at all, nothing is joined.
kids_named   = collections.defaultdict(list)
heads_named  = collections.defaultdict(list)
for k in hh_order:
    q = hh_people[k]
    parts = [x.strip() for x in q["household"].split("&")]
    if any(clean(x) == clean(q["name"]) for x in parts):
        heads_named[norm(q["name"])].append(k)
    elif q["role"] in CHILD_ROLES:
        kids_named[norm(q["name"])].append(k)

# Even "exactly one of each name" is not enough, and the proof is in this very
# family. Vincenzo Falco and Andreana Crisci called a son PASQUALE. So did
# half the street. Joining that child record to the one head called Pasquale
# Falco made **generation two his own grandson** — a dead infant promoted into
# the direct line by a name, which is the precise failure the archive was built
# to avoid.
#
# So the name is only a candidate. The test is an invariant: a join is accepted
# only if NOBODY BECOMES THEIR OWN ANCESTOR. Anything that closes a loop in the
# parent graph is refused and counted.
parent_of = collections.defaultdict(set)     # household record -> its parents
for h in households:
    parts = [x.strip() for x in h["name"].split("&")]
    hs, ks = [], []
    for k in hh_order:
        q = hh_people[k]
        if q["household"] != h["name"]: continue
        if (q["role"] or "").lower() in NOT_KIN: continue
        # A NAME MATCH MAKES A HEAD ONLY FOR SOMEONE WHO IS NOT RECORDED AS A
        # DESCENDANT. «Vincenzo Falco (of Angelo, of Via Corso)» is a grandchild
        # row whose parenthesis cleans away to the head's name; counted as a
        # head, he became a second father of Giuseppe Falco.
        _kin_below = (q["role"] or "").lower().startswith(("grand", "great")) or q["role"] in CHILD_ROLES
        if (any(clean(x) == clean(q["name"]) for x in parts) and not _kin_below) or q["role"] in PARENT_ROLES:
            hs.append(k)
        elif q["role"] in CHILD_ROLES:
            ks.append(k)
    for k in ks:
        parent_of[k] |= set(hs)

def makes_cycle(joins):
    """Is anyone their own ancestor once these joins are applied?"""
    ident = dict(joins)
    who = lambda k: ident.get(k, k)
    up = collections.defaultdict(set)
    for k, ps in parent_of.items():
        up[who(k)] |= {who(x) for x in ps if who(x) != who(k)}
    seen_ok = set()
    def walk(n, stack):
        if n in stack: return True
        if n in seen_ok: return False
        stack.add(n)
        for q in up.get(n, ()):
            if walk(q, stack): return True
        stack.discard(n)
        seen_ok.add(n)
        return False
    return any(walk(n, set()) for n in list(up))

# The cycle test alone is not enough, because which join closes the loop
# depends on which was tried first — and tried alphabetically it accepted the
# WRONG one, joining the infant Pasquale to generation two and then refusing
# the Vincenzo join that is actually documented.
#
# The archive's own line breaks the tie. It is argued act by act on
# /direct-line and it says which of these people are which generation, so:
# A PARENT MUST BE AN EARLIER GENERATION THAN THEIR CHILD. The infant
# Pasquale's household is headed by generation three, and generation two
# cannot be generation three's son.
def gen_of_household(hname):
    parts = [x.strip() for x in hname.split("&")]
    for x in parts:
        g = generation_of(x, [y for y in parts if y != x])
        if g: return g["gen"]
    return None

def household_of_head(k):
    return hh_people[k]["household"]

same_person = {}
refused_join = []
cands = []
for nm, ks in kids_named.items():
    hs = heads_named.get(nm) or []
    if len(ks) == 1 and len(hs) == 1:
        cands.append((nm, ks[0], hs[0]))

# AND A THIRD TEST, ADDED 11 OCTOBER 2026, BECAUSE THE FIRST TWO LET A BABY
# HEAD A HOUSEHOLD SEVENTY-SIX YEARS BEFORE HE WAS BORN.
#
# «Domenico Crisci (of Pasquale, b. 1885)» was entered from Arienzo's birth
# register that morning. There was exactly one child of the name and exactly one
# head of the name — «Domenico Crisci & Margarita Falco», documented in 1809 and
# 1812 — so the name test passed. No generation is argued for either household,
# so the generation test abstained. The two men are not related, so no cycle
# closed. **The join was made, the newborn was deleted from the file, and a
# redirect was minted pointing his URL at a stranger.** Nothing printed a warning.
#
# THE INVARIANT IS THE SIMPLEST ONE THERE IS: nobody is documented before they
# are born. It is restricted to a child whose own record is a BIRTH, and that
# restriction is not fussiness — a woman often reaches this file as a child only
# through her DEATH act, decades after she was already heading her husband's
# house. Chiara Rivetti is the case: child record, death 1843; head record,
# married about 1789. A rule written on «earliest year» would refuse her join,
# which is documented and right.
def _years_of(k):
    return years(*[e.get("date") for e in hh_people[k]["events"]])

def _born_in(k):
    ys = years(*[e.get("date") for e in hh_people[k]["events"]
                 if own_event(e.get("event"), "birth")])
    return min(ys) if ys else None

for nm, ck, hk in sorted(cands):
    _b = _born_in(ck)
    if _b is not None:
        _earlier = sorted(y for y in _years_of(hk) if y < _b)
        if _earlier:
            refused_join.append(f"{nm} (born {_b}; the head of that name is documented in "
                                f"{_earlier[0]}, before he was born)")
            continue
    # THE MIRROR OF THE TEST ABOVE, ADDED 18 OCTOBER 2026: NOBODY IS DOCUMENTED
    # AFTER THEY DIED. «Raffaele Morgillo» is a child of Carlantonio Morgillo and
    # Rosa Falco who died on 9 May 1832, and the Nati of 1859 and 1863 name a
    # Raffaele Morgillo as the living husband of Maria Falco. One child, one head,
    # no cycle, no generation argued — so the name test passed and a man dead for
    # twenty-seven years was made the father of children born in 1859 and 1863.
    # Only events that need a LIVING person count (named as a father, mother,
    # declarant or witness); «named as dead» rows after a death are ordinary.
    _dead = years(*[e.get("date") for e in hh_people[ck]["events"]
                    if own_event(e.get("event"), "death")])
    if _dead:
        _alive_later = sorted(
            y for e in hh_people[hk]["events"]
            if re.match(r"named as (a |the )?(father|mother|declarant|witness)",
                        str(e.get("event") or "").strip().lower())
            for y in years(e.get("date")) if y > min(_dead) + 1)
        if _alive_later:
            refused_join.append(f"{nm} (the child record died in {min(_dead)}; the head of that "
                                f"name is named as living in {_alive_later[0]})")
            continue
    g_head = gen_of_household(household_of_head(hk))
    g_par  = gen_of_household(hh_people[ck]["household"])
    if g_head is not None and g_par is not None and g_par >= g_head:
        refused_join.append(f"{nm} (would make generation {g_head} a child of generation {g_par})")
        continue
    trial = dict(same_person); trial[ck] = hk
    if makes_cycle(trial):
        refused_join.append(f"{nm} (would make someone their own ancestor)")
        continue
    same_person = trial

# ------------------------------------------------------------- JOINS SAID OUTRIGHT
#
# Added 13 October 2026. The automatic joins above refuse whenever a name
# repeats, and in this parish every name repeats — which is the right default
# and also why TEN people stood on two pages each: a daughter in her father's
# house and a wife in her husband's, joined by nothing the builder could count.
# In every one of the ten the archive's own rows say so — the head's row names
# the same parents as the child's household, or is the very act that records
# both houses — but nothing could be told so.
#
# site/src/data/person-joins.json is that telling. Every entry carries its
# reason, a record that does not exist is a hard stop (a typo must not become a
# silent no-op), and a join that would make anyone their own ancestor is still
# refused. It is NOT a way round the invariants above: each join is a person
# a human has read twice, and this file is where the reading is written down.
_PJ = path("site", "src", "data", "person-joins.json")
_pj = json.load(open(_PJ, encoding="utf-8")).get("joins", []) if os.path.exists(_PJ) else []
_pj_done = 0
_no_child_edge = set()   # joined records that are NOT a child in their own house
for _j in _pj:
    if _j.get("kind") != "child-head":
        continue
    _ck, _hk = _j["child"], _j["head"]
    for _k in (_ck, _hk):
        if _k not in hh_people:
            raise SystemExit(f"person-joins.json: no household record «{_k}» — fix the key, "
                             "nothing is joined on a guess")
    if _ck == _hk or _ck in same_person:
        continue
    _trial = dict(same_person); _trial[_ck] = _hk
    if makes_cycle(_trial):
        print(f"  EXPLICIT JOIN REFUSED — would make someone their own ancestor: {_ck} -> {_hk}")
        continue
    same_person = _trial
    _pj_done += 1
    if _j.get("recordedAs") in ("grandparent", "kin-named"):
        # The joined record is a grandparent (or other kin) named in the house,
        # not a child of it. It must NOT make the person a child of that house's
        # couple: «alsoChildIn» is what the parent edges are read from. (Rosa
        # Ceglia is the grandmother in her son Sabatino's house; without this
        # the join made her Sabatino's child and the build refused to write.)
        _no_child_edge.add(_ck)
print(f"  joins said outright, register to register: {_pj_done}")

for child_k, head_k in same_person.items():
    head, kid = hh_people[head_k], hh_people[child_k]
    head["events"] += kid["events"]
    if child_k not in _no_child_edge:
        head.setdefault("alsoChildIn", kid["household"])
hh_order = [k for k in hh_order if k not in same_person]
for k in list(hh_people):
    if k in same_person: del hh_people[k]
print(f"  households: {len(same_person)} people were one person recorded in two houses"
      + (f"; {len(refused_join)} REFUSED: " + "; ".join(refused_join) if refused_join else ""))

# Every address the previous scheme handed out, so none of them is orphaned
# when two half-records become one person.
old_slug = {}
_c = collections.Counter(kebab(clean(_pre_join[k][0])) for k in _pre_join_order)
_u = set()
for k in _pre_join_order:
    _b = kebab(clean(_pre_join[k][0]))
    _s = _b if _c[_b] == 1 else f"{_b}-of-{kebab(_pre_join[k][1])[:34]}"
    while _s in _u: _s += "-2"
    _u.add(_s); old_slug[k] = _s

# A PERSON'S URL IS MINTED ONCE AND NEVER RECOMPUTED.
#
# The scheme below is better than most in the estate — it disambiguates by
# HOUSEHOLD, which is data, rather than by position. It still moves. The
# branch `base if counts[base] == 1` flips a person from `maria-porrino` to
# `maria-porrino-of-...` the moment a SECOND Maria Porrino is read, and the
# `+= "-2"` fallback is pure iteration order. Seventeen URLs moved that way
# between 61cf9ae and f6cc705.
#
# site/src/data/person-slugs.json is the ledger, keyed on the identity this
# file already has: the frozen household id plus the person string for a
# register person, `tree:<treeId>` for a tree-only one. Read first, used
# unchanged, appended to only for a key never seen. Never edited and never
# deleted, because a published URL is a promise.
_LEDGER = path("site/src/data/person-slugs.json")
try:
    _ledger_doc = json.load(open(_LEDGER, encoding="utf-8"))
except Exception:
    _ledger_doc = {"_why": ["Written by tools/build_people.py"], "slugs": {}}
_frozen = _ledger_doc["slugs"]
_minted = []
_displaced = []   # tree halves that lost a frozen slug to their register half

counts = collections.Counter(kebab(clean(hh_people[k]["name"])) for k in hh_order)
used = set(_frozen.values())
for k in hh_order:
    p = hh_people[k]
    if k in _frozen:
        p["slug"] = _frozen[k]; used.add(p["slug"]); continue
    base = kebab(clean(p["name"]))
    slug = base if counts[base] == 1 else f"{base}-of-{kebab(p['household'])[:34]}"
    while slug in used: slug += "-2"
    used.add(slug); p["slug"] = slug
    _minted.append((k, slug))

def similar(a, b):
    """One forename spelled two ways. The tree writes CONSTANZA Maione where
    line.json writes COSTANZA; the surname is identical and one letter differs.
    Refusing that would drop a generation over an n. A difference of more than
    one letter is not accepted, and the page says a variant was used."""
    if a == b: return True
    pa, pb = a.split(), b.split()
    if len(pa) != len(pb) or not pa: return False
    if pa[-1] != pb[-1]: return False           # the surname must be exact
    diff = 0
    for x, y in zip(pa, pb):
        if x == y: continue
        if abs(len(x) - len(y)) > 1: return False
        # one insertion, deletion or substitution
        if len(x) == len(y):
            d = sum(1 for i, j in zip(x, y) if i != j)
        else:
            lo, hi = sorted((x, y), key=len)
            d = 0 if any(hi[:i] + hi[i+1:] == lo for i in range(len(hi))) else 2
        if d > 1: return False
        diff += 1
    return diff <= 1

# The spine as the family tree draws it — walked as a SINGLE CHAIN from the
# anchor's own spouse, because at each step the two people found are the two
# parents of one child, which is to say the couple. That matters: generation
# seven's Carmine Antonio Falco has no «wife» edge in the tree at all, and
# reading his partner off the child is the only way to identify the couple.
spine_tree = {}
spine_variant = set()
cur, depth = spouse_of_anchor, 0
while cur is not None and depth < 12:
    depth += 1
    rents = [by_id[i] for w in ("mother", "father") for i in edges(cur, w) if i in by_id]
    if not rents:
        break
    gen_no = 10 - depth
    g = next((x for x in line if x["gen"] == gen_no), None)
    nxt = None
    if g:
        nf, sf = forms(g["name"]), forms(g.get("spouse"))
        for q in rents:
            if not (forms(q["name"]) & nf):
                continue
            others = set()
            for o in rents:
                if o is not q: others |= forms(o["name"])
            for i in edges(q, "wife") + edges(q, "husband"):
                if i in by_id: others |= forms(by_id[i]["name"])
            exact = bool(sf & others)
            variant = exact or any(similar(a, b) for a in sf for b in others)
            # the ancestor's name AND the couple must both agree, or nothing
            # is claimed for this generation
            if variant:
                spine_tree[q["id"]] = g
                if not exact:
                    spine_variant.add(q["id"])
                nxt = q
            break
    if nxt is None:
        # The walk stops agreeing with line.json at generation one: the tree
        # still carries AGOSTINO FALCONE at the head, the ancestor this archive
        # discarded and replaced with Matteo Falco. Generation one is therefore
        # taken from the registers alone and the tree's own head of line is
        # left unlabelled. See /method.
        falco = [q for q in rents if "falco" in norm(q.get("name")) or "falco" in norm(q.get("last") or "")]
        nxt = falco[0] if len(falco) == 1 else None
    cur = nxt


# ------------------------------------------------------------- the merge

# One woman is written "Chiara (Clara) Rivetti" by a clerk and "Chiara Rivetti
# / Rivotti (Falco)" by the tree. Matching on the exact string left her on the
# page twice, as her own husband's two wives. Both spellings are indexed.
hh_by_name = collections.defaultdict(set)
for k in hh_order:
    for f in forms(hh_people[k]["name"]): hh_by_name[f].add(k)
# THE TREE WRITES A WOMAN WITH A SECOND SURNAME IN CLOSING BRACKETS, and the
# surname her husband gave her is not the name an Italian record calls her by.
# «Francesca Falco (Crisci)» is a Falco by birth; the registers' «Francesca
# Crisci» is a Crisci by birth. forms() puts a bracketed word in place of the
# word before it, so the two met, and on 30 November 2026 an audit found
# generation one's wife merged "on name alone" with a woman born 1813 who died
# in 1876. A form made out of that closing bracket now matches only a register
# name that closes with the same bracket. A bracket inside a name («Adriana
# (Andreana) Crisci») is a second forename and still counts.
def _closing_bracket(n):
    m = re.search(r"\(([^()]*)\)\s*$", strip_ticks(n or "").strip())
    return norm(m.group(1)) if m else None

tr_by_name = collections.defaultdict(set)
married_forms = {}      # tree id -> forms that exist only because of the bracket
for p in tree:
    if not is_placeholder(p.get("name")):
        _fs = forms(p["name"])
        for f in _fs: tr_by_name[f].add(p["id"])
        _woman = any(str(r.get("rel") or "").startswith("Her ") for r in p.get("relatives") or [])
        if _woman and _closing_bracket(p["name"]):
            _own = re.sub(r"\s*\([^()]*\)\s*$", "", strip_ticks(p["name"]).strip())
            married_forms[p["id"]] = _fs - forms(_own)

_TREE_YIELDED = []   # (slug, field, what the registers said, what the tree said)
_INFERRED = lv.inferred_living_ids()
merge = {}      # tree id -> household key
basis = {}      # tree id -> why
refused = []
# A "split" in person-joins.json is a human saying two records are NOT one
# person although a name would join them. The name-alone pass reads it. It is
# the exact opposite of a join and carries its reason like one; a key that does
# not exist is a hard stop. (Added 15 Nov 2026: the tree's «Filomena Falco
# (Crisci)», born 1839, answers to «Filomena Crisci» in forms(), and a bride of
# 1906 with that name and no birth act would have taken her address.)
_SPLIT = set()
for _j in _pj:
    if _j.get("kind") != "split":
        continue
    if _j["record"] not in hh_people:
        raise SystemExit(f"person-joins.json: no household record «{_j['record']}» — fix the key")
    if str(_j["tree"]) not in {str(i) for i in by_id}:
        raise SystemExit(f"person-joins.json: no tree person {_j['tree']} — fix the id")
    if not _j.get("reason"):
        raise SystemExit("person-joins.json: a split carries its reason")
    _SPLIT.add((str(_j["tree"]), _j["record"]))

for nm in sorted(tr_by_name):
    tids = sorted(tr_by_name[nm] - set(merge))
    hks = sorted((hh_by_name.get(nm) or set()) - set(merge.values()))
    if not tids or len(hks) != 1:
        continue
    hk = hks[0]
    tids = [t for t in tids if (str(t), hk) not in _SPLIT
            and (nm not in married_forms.get(t, ())
                 or _closing_bracket(by_id[t]["name"]) == _closing_bracket(hh_people[hk]["name"]))]
    if not tids:
        continue
    hy = years(*[e.get("date") for e in hh_people[hk]["events"]],
               *[e.get("evidence") for e in hh_people[hk]["events"]])
    scored = [(len(hy & years(by_id[t].get("b"), by_id[t].get("d"))), t) for t in tids]
    best = max(s for s, _ in scored)
    top = [t for s, t in scored if s == best]
    if best > 0 and len(top) == 1:
        merge[top[0]] = hk; basis[top[0]] = "name and dates"
    elif best == 0 and len(tids) == 1:
        # "NAME ALONE" IS USED EXACTLY WHEN THE YEARS FAILED TO OVERLAP —
        # `best == 0` says so. Until 23 September 2026 it merged anyway, and it
        # fused two women: the tree's ANGELA MARIA FALCO, born 1772 to Francesco
        # Falco and Maddalena Siciliatto, and the register's ANGELA MARIA FALCO,
        # born 19 January 1822 to Giuseppe Falco and Antonia di Guida. One page,
        # four parents, fifty years.
        #
        # The first repair refused wherever the years failed to overlap and cost
        # TEN merges to save ONE. Nine were correct: Alessandra Crisci has a
        # tree birth of 1817 and a register marriage of 1834, years that never
        # overlap and never contradict, BECAUSE A BIRTH YEAR AND A MARRIAGE YEAR
        # NEVER DO. Absence of agreement is not disagreement.
        #
        # So compare LIKE WITH LIKE: the household's BIRTH event against the
        # tree's `b`, its DEATH event against the tree's `d`, and refuse only
        # when one of those pairs both exists and disagrees. Everything else —
        # a silent side, a marriage year, a baptism against nothing — still
        # merges on the name, which is what "name alone" was always for.
        _t = by_id[tids[0]]
        _clash = []
        for _kind, _fld in (("birth", "b"), ("death", "d")):
            _hy = years(*[e.get("date") for e in hh_people[hk]["events"]
                          if own_event(e.get("event"), _kind)])
            _ty = years(_t.get(_fld))
            if _hy and _ty and not (_hy & _ty):
                _clash.append(f"{_kind} {sorted(_hy)} vs tree {sorted(_ty)}")
        # AND THE CROSS PAIR, WHICH IS IMPOSSIBILITY AND NOT DISAGREEMENT.
        #
        # The like-with-like test above compares birth against birth and death
        # against death, and is silent whenever one side of a pair is missing.
        # That is right for a marriage year against a birth year — they never
        # overlap and never contradict. It is NOT right when the tree gives a
        # BIRTH and the register gives a DEATH, because those two CAN
        # contradict: nobody dies before they are born.
        #
        # It let two records through and the kit's `check:kin` found them on
        # 27 September 2026: CARMINA FALCO, born in the tree on 8 July 1891 and
        # dead in the register on 19 December 1832; PASQUALINA FALCO, born
        # 1 February 1877 and dead 14 September 1836. Fifty-nine years and
        # forty-one years the wrong way round — two women each, welded on a
        # name because neither side could see the other's kind of date.
        #
        # This is not the rule that cost ten merges. That one refused ABSENCE
        # of agreement; this one refuses only a pair that cannot both be true.
        for _bset, _dset, _why in (
                (years(_t.get("b")),
                 years(*[e.get("date") for e in hh_people[hk]["events"]
                         if own_event(e.get("event"), "death")]),
                 "tree birth after register death"),
                (years(*[e.get("date") for e in hh_people[hk]["events"]
                         if own_event(e.get("event"), "birth")]),
                 years(_t.get("d")), "register birth after tree death")):
            if _bset and _dset and min(_bset) > max(_dset):
                _clash.append(f"{_why} — born {min(_bset)}, died {max(_dset)}")
        # AND THE TREE'S OWN CHILDREN, WHICH ARE IMPOSSIBILITY TOO.
        #
        # 13 November 2026: the register's ANGELO MARTONE, born 17 November
        # 1891 at Corso Caudino 87 to Francescantonio Martone and Carmela
        # Falco, merged "on name alone" with the tree's undated ANGELO MARTONE,
        # husband of Giuseppa Crisci and father of ANNA MARTONE, born 1846 —
        # a baby of 1891 drawn as his own supposed daughter's father forty-five
        # years earlier, and the tree man's published page address taken from
        # under him. The tree person had no dates of his own, so neither pair
        # above could see it; his CHILD's birth year could. A parent cannot be
        # born after his child, so when the register's birth year for this
        # person is later than the birth year of any child the tree gives him,
        # the two are not the same man.
        _hb = years(*[e.get("date") for e in hh_people[hk]["events"]
                      if own_event(e.get("event"), "birth")])
        if _hb:
            for _r in (_t.get("relatives") or []):
                if str(_r.get("rel", "")).strip().lower().split(" ")[-1] in ("son", "daughter", "child"):
                    _cb = years((by_id.get(_r.get("id")) or {}).get("b"))
                    if _cb and min(_hb) > max(_cb):
                        _clash.append(f"register birth {min(_hb)} is after the tree child's birth {max(_cb)}")
                        break
        # AND A LIVING CHILD. 30 November 2026: a register infant who died in
        # 1873 aged eight days was merged "on name alone" with an undated tree
        # profile of the same name whose children are living; the infant's
        # father went the same way. The tree rows carry no dates, so nothing
        # above could see it. A child who is living (the tree's flag, or
        # data/living-by-inference.json) was born within living memory, and a
        # parent of theirs is not somebody the registers first record more than
        # 140 years ago.
        _hall = years(*[e.get("date") for e in hh_people[hk]["events"]])
        if _hall and min(_hall) < lv.THIS_YEAR - 140:
            for _r in (_t.get("relatives") or []):
                _c = by_id.get(_r.get("id")) or {}
                if (str(_r.get("rel", "")).strip().lower().split(" ")[-1] in ("son", "daughter", "child")
                        and not _c.get("b") and not _c.get("d")
                        and (_c.get("alive") or _r.get("id") in _INFERRED)):
                    _clash.append(f"the tree gives this person a living child; the register record "
                                  f"begins in {min(_hall)}")
                    break
        if _clash:
            refused.append((nm + " — " + "; ".join(_clash), len(tids)))
        else:
            merge[tids[0]] = hk; basis[tids[0]] = "name alone"
    else:
        refused.append((nm, len(tids)))

# The couple identifies the generation on BOTH sides, so a register head and a
# tree person carrying the same generation are the same person — that is the
# identification the direct-line page already publishes, not a new one. This is
# what puts the register's cited acts and the tree's children on one page.
hh_gen = {}
for k in hh_order:
    p = hh_people[k]
    parts = [x.strip() for x in p["household"].split("&")]
    if p["role"] not in NOT_HEAD and any(clean(x) == clean(p["name"]) for x in parts):
        g = generation_of(p["name"], [x for x in parts if clean(x) != clean(p["name"])])
        if g:
            hh_gen.setdefault(g["gen"], k)
for tid, g in spine_tree.items():
    hk = hh_gen.get(g["gen"])
    if hk and tid not in merge and hk not in merge.values():
        merge[tid] = hk
        basis[tid] = "the same generation of the direct line — name and spouse both agree"

# ...and the same for the WIVES. Generation three's page drew Andreana Crisci
# twice — once as the register's household head and once as the tree's
# "Andrea / Andreana Crisci (Falco)" — because the tree holds two women of that
# name and the plain name test refuses to choose between them.
#
# The couple chooses. line.json names generation three's wife; exactly one of
# the two is married to the spine's Vincenzo; exactly one heads the register
# household beside him. Those are the same woman, on the archive's own
# published identification.
for tid, g in list(spine_tree.items()):
    sp_forms = forms(g.get("spouse") or "")
    if not sp_forms:
        continue
    cands = [i for i in edges(by_id[tid], "wife") + edges(by_id[tid], "husband")
             if i in by_id and (forms(by_id[i]["name"]) & sp_forms)]
    hk = hh_gen.get(g["gen"])
    if not hk or len(cands) != 1:
        continue
    parts = [x.strip() for x in hh_people[hk]["household"].split("&")]
    hh_sp = [k for k in hh_order
             if hh_people[k]["household"] == hh_people[hk]["household"]
             and (forms(hh_people[k]["name"]) & sp_forms)
             and any(clean(x) == clean(hh_people[k]["name"]) for x in parts)]
    if len(hh_sp) != 1:
        continue
    if cands[0] in merge or hh_sp[0] in merge.values():
        continue
    merge[cands[0]] = hh_sp[0]
    basis[cands[0]] = ("the same generation of the direct line — she is the wife the line names, "
                       "on both sides")

# --------------------------------------------- A HOUSEHOLD HEAD AND HIS WIFE
#
# The passes above match a CHILD: they want both parents and a date. A household
# HEAD has neither — the register knows him as half of a couple, with events and
# no `b` or `d` at all — so he was matched by the name test or by the direct-line
# generations, and off the spine he usually was not matched at all. The result
# was that the tree's copy of a head and the register's stood as two people, and
# every child of that couple carried the SAME FATHER TWICE. Sixteen people were
# in that state on 23 September 2026.
#
# THE COUPLE IS THE IDENTIFICATION, and it is the one this archive already
# publishes: the direct-line passes below say so in terms — «the couple
# identifies the generation on BOTH sides». This applies the same argument off
# the spine. A tree person and a register head are one person when the tree
# person's SPOUSE and the household's other half agree, and when that pairing is
# unique in both directions. Nothing is claimed from a name alone: a Matteo
# Falco matches only a Matteo Falco whose wife is also an Alessandra Crisci.
# THE ITALIAN PARTICLE IS HOW A CLERK WROTE THE NAME, NOT WHICH FAMILY IT IS.
# This archive has already published that decision: /families/guida/ is filed
# under GUIDA while its people are recorded DI GUIDA, and an exact match found
# none of the eighteen, so both sides drop a leading di/de/della/del/lo/la
# before comparing. Without it here, the tree's «Antonia Guida / Guido» and the
# register's «Antonia di Guida» are two women, and Giuseppe Falco stands twice
# on the pages of his own children. It is a PARTICLE rule and nothing else is
# normalised — two names must still agree word for word after it.
# The particle sits BETWEEN the forename and the surname — «Antonia di Guida»,
# «Claudia di Lucia» — so it is a standalone token to drop, not a prefix. The
# first version of this anchored at the start of the string and therefore did
# nothing at all, which is why Giuseppe Falco still stood twice after it.
_PART = {"di", "de", "del", "della", "dello", "dei", "lo", "la", "d'"}
def _pforms(n):
    out = set()
    for f in forms(n):
        out.add(f)
        stripped = " ".join(w for w in f.split() if w not in _PART)
        if stripped and stripped != f:
            out.add(stripped)
    return {x for x in out if x}

_hh_head = {}
for k in hh_order:
    q = hh_people[k]
    if q["role"] not in ("father", "mother", "head", "husband", "wife"):
        continue
    parts = [x.strip() for x in q["household"].split("&")]
    if len(parts) != 2:
        continue
    me = [x for x in parts if _pforms(x) & _pforms(q["name"])]
    other = [x for x in parts if not (_pforms(x) & _pforms(q["name"]))]
    if len(me) != 1 or len(other) != 1:
        continue
    _hh_head[k] = (_pforms(q["name"]), _pforms(other[0]))

_tr_head = {}
for q in tree:
    if is_placeholder(q.get("name")) or q["id"] in merge or merge_guard(q):
        continue
    sp = [by_id[i] for i in edges(q, "wife") + edges(q, "husband") + edges(q, "spouse")
          if i in by_id and not is_placeholder(by_id[i].get("name"))]
    if len(sp) != 1:
        continue
    _tr_head[q["id"]] = (_pforms(q["name"]), _pforms(sp[0]["name"]))

_hp = []
for tid, (tn, ts) in _tr_head.items():
    for hk, (hn, hs) in _hh_head.items():
        if hk in merge.values():
            continue
        if (tn & hn) and (ts & hs):
            _hp.append((tid, hk))
_ct = collections.Counter(t for t, _ in _hp)
_ch = collections.Counter(h for _, h in _hp)
_heads = 0
for tid, hk in _hp:
    if _ct[tid] != 1 or _ch[hk] != 1 or tid in merge or hk in merge.values():
        continue
    merge[tid] = hk
    basis[tid] = ("the couple — his own name AND his wife's agree on both sides, and the pairing "
                  "is unique in each direction")
    _heads += 1
print(f"  household heads joined by the couple, off the direct line: {_heads}")

# ...and the tree side of the same telling: a tree person and a register record
# that a human has identified, where the tree carries no dates for the builder
# to count. See person-joins.json above.
_pj_tree = 0
_tree_ids = {str(i): i for i in by_id}
for _j in _pj:
    if _j.get("kind") != "tree-register":
        continue
    _tid, _hk = _tree_ids.get(str(_j["tree"])), _j["record"]
    if _tid is None:
        raise SystemExit(f"person-joins.json: no tree person {_j['tree']} — fix the id")
    if _hk not in hh_people:
        raise SystemExit(f"person-joins.json: no household record «{_hk}»")
    if _tid in merge or _hk in merge.values():
        print(f"  EXPLICIT JOIN SKIPPED — already joined another way: tree {_j['tree']} / {_hk}")
        continue
    merge[_tid] = _hk
    basis[_tid] = "stated outright in person-joins.json — " + _j.get("reason", "")
    _pj_tree += 1
print(f"  joins said outright, tree to register: {_pj_tree}")

# ------------------------------------- BOTH PARENTS AND AN EXACT BIRTH OR DEATH DATE
#
# The name test above requires exactly ONE household candidate for a name and
# exactly one tree candidate. Where a name is ambiguous on either side it says
# nothing and moves on — silently, until 23 September 2026, when it was found
# that LUIGI FALCO was on this site twice. The register knows him as «Luigi
# (Aloysius) Falco», baptised December 1819 to Vincenzo Falco and Andreana
# Crisci and dead on 16 December 1864, married to Carolina Cimmino; the tree
# knows him as «Luigi Falco», born 1823, died Dec 16 1864 at Arienzo, wife
# Carolina Cimmino. One man, two pages. The name test skipped him because this
# archive holds a SECOND household Luigi Falco, of Sebastiano Falco and Colomba
# Montefusco, so `len(hks) != 1`.
#
# This pass never looks at the name. It asks for BOTH PARENTS and an exact
# death date — day, month and year — and refuses unless the pairing is unique
# in both directions. That is a stricter test than «name alone», which the
# merge above already accepts, so it loosens nothing.
def _dmy(s):
    s = str(s or "")
    y = re.search(r"\b(1[6-9]\d\d|20\d\d)\b", s)
    d = re.search(r"\b(\d{1,2})\b(?!\d)", re.sub(r"\b(1[6-9]\d\d|20\d\d)\b", " ", s))
    mo = re.search(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", s.lower())
    if not (y and d and mo):
        return None
    return (int(d.group(1)), mo.group(1), int(y.group(1)))

# A BIRTH DATE IS AS GOOD AS A DEATH DATE, AND ON 23 SEPTEMBER 2026 IT HAD TO BE.
# Publishing a SECOND register Antonio Falco that night — born 5 January 1813 to
# Giuseppe Falco and Gelsomina Vigliotta — made the name test ambiguous for the
# FIRST, born 13 May 1843 to Vincenzo Falco and Andreana Crisci, and silently
# unmerged him from a tree record that had matched him on «name and dates». The
# tree's «May 13 1843» and the register's «13 May 1843» are the same day. So
# this pass takes either date, keyed by kind so a birth is never matched to a
# death.
_hh_par = {}
for k in hh_order:
    p = hh_people[k]
    if p["role"] not in CHILD_ROLES:
        continue
    parts = [x.strip() for x in p["household"].split("&")]
    if len(parts) != 2:
        continue
    dts = {}
    for kind in ("birth", "death"):
        dd = {_dmy(e.get("date")) for e in p["events"]
              if own_event(e.get("event"), kind)} - {None}
        if len(dd) == 1:
            dts[kind] = dd.pop()
    if not dts:
        continue
    _hh_par[k] = (forms(parts[0]), forms(parts[1]), dts)

_tr_par = {}
for q in tree:
    if is_placeholder(q.get("name")) or q["id"] in merge or merge_guard(q):
        continue
    fa = [by_id[i] for i in edges(q, "father") if i in by_id]
    mo = [by_id[i] for i in edges(q, "mother") if i in by_id]
    dts = {k: v for k, v in (("birth", _dmy(q.get("b"))), ("death", _dmy(q.get("d")))) if v}
    if len(fa) != 1 or len(mo) != 1 or not dts:
        continue
    _tr_par[q["id"]] = (forms(fa[0]["name"]), forms(mo[0]["name"]), dts)

_pairs = []
for tid, (tf, tm, td) in _tr_par.items():
    for hk, (hf, hm, hd) in _hh_par.items():
        if hk in merge.values():
            continue
        if not ((tf & hf) and (tm & hm)):
            continue
        if any(k in hd and hd[k] == v for k, v in td.items()):
            _pairs.append((tid, hk))
_by_t = collections.Counter(t for t, _ in _pairs)
_by_h = collections.Counter(h for _, h in _pairs)
_joined = 0
for tid, hk in _pairs:
    if _by_t[tid] != 1 or _by_h[hk] != 1 or tid in merge or hk in merge.values():
        continue
    merge[tid] = hk
    basis[tid] = ("both parents and an exact birth or death date — the name was never used, "
                  "and this archive holds more than one person of it")
    _joined += 1
print(f"  merged on both parents and an exact date, never on the name: {_joined}")

# ------------------------------------------------- one record per person

people = {}       # slug -> record
slug_of_tree = {}
EVIDENCE = {}     # slug -> (tree id, birth year, death RECORDED, citations, bare death flag); never written out
KNOWN_COUNTRY = lv.learn_countries([x.get("bp") for x in tree] + [x.get("dp") for x in tree])

# THE YOUNGEST CHILD (17 October 2026). The kit's rule treats an UNDATED person with no recorded death and no
# public source as living when their youngest child with a known birth year was born 60 years ago or less (a
# parent is about twenty years older than a child, so is 80 or younger). The child's year is the tree's, or,
# where the tree has none, the birth or baptism the registers give the household person the tree row is merged
# with. Children come from the tree's own labels (lv.child_ids); nothing else decides it.
def _child_birth_year(tid):
    t = by_id.get(tid)
    if not t:
        return None
    y = lv.year_of(t.get("b"))
    if y is None and tid in merge:
        ys = sorted(lv.year_of(e.get("date")) for e in hh_people[merge[tid]]["events"]
                    if (own_event(e.get("event"), "birth") or own_event(e.get("event"), "baptism"))
                    and lv.year_of(e.get("date")))
        y = ys[0] if ys else None
    return y
YOUNGEST_CHILD = lv.youngest_child_years(tree, _child_birth_year)
# UNDATED PEOPLE TREATED AS LIVING BY INFERENCE (David, 17 October 2026): data/living-by-inference.json, by tree id.
# The kit calls an undated person not living; for a tree-only branch whose recorded ancestors were born in the
# 1920s that is almost certainly wrong, and a dead person shown with a name is a smaller harm than a living
# person's page indexed. Until David rules otherwise they are said to be living, and the kit's rule does the rest.
SAID_LIVING = lv.inferred_living_ids()
print(f"  treated as living by inference (data/living-by-inference.json): {len(SAID_LIVING)}")

for k in hh_order:
    p = hh_people[k]
    people[p["slug"]] = {
        "slug": p["slug"], "name": p["name"], "surname": surname_of(p["name"]),
        # `household` is the LABEL, and person slugs are derived from it, so it
        # must not move. `hid` is the IDENTITY — a consumer that needs to know
        # which household this is should follow the id, not the string.
        "household": p["household"], "hid": p.get("hid"),
        "role": p["role"], "events": p["events"],
        "sources": ["register"], "living": False,
        "parents": [], "spouses": [], "children": [], "siblings": [],
    }

for p in tree:
    if is_placeholder(p.get("name")): continue
    tid = p["id"]
    if tid in merge:
        slug = hh_people[merge[tid]]["slug"]
        slug_of_tree[tid] = slug
        r = people[slug]
        r["sources"].append("tree")
        r["mergedOn"] = basis[tid]
    else:
        _tkey = "tree:" + str(tid)
        if _tkey in _frozen and _frozen[_tkey] not in people:
            slug = _frozen[_tkey]
        elif _tkey in _frozen:
            # THE LEDGER FREEZES A MERGE DECISION, AND A MERGE CAN BE WITHDRAWN.
            #
            # 34 slugs in person-slugs.json are frozen to TWO keys: a household
            # key and a tree key. That is correct while the two halves are
            # merged — one person, one address. It becomes a trap the moment a
            # merge is refused, because both halves then claim the same slug
            # and this branch, which had no collision guard, let the tree half
            # OVERWRITE the register half in `people`.
            #
            # It destroyed two documented deaths on 27 September 2026 —
            # CARMINA FALCO, 19 December 1832, and PASQUALINA FALCO,
            # 14 September 1836 — silently, while the build printed nothing and
            # the record simply ceased to exist. The refusal that exposed it was
            # correct; this was a latent fault underneath it.
            #
            # THE REGISTER HALF KEEPS THE ADDRESS. It is the half with an act
            # behind it; the tree half is the unevidenced one, and this archive
            # ranks a document above a tree everywhere else.
            base = kebab(clean(p["name"])) or ("person-" + str(tid))
            slug = base; n = 2
            while slug in people or slug in used:
                slug = f"{base}-{n}"; n += 1
            # REPOINT THE LEDGER, do not add a second key beside the wrong one.
            # The entry `tree:<id> -> carmina-falco` is now FALSE: that address
            # belongs to the register half. Leaving it standing makes the
            # collision recur on every build and leaves this slug recomputed
            # rather than frozen, so a later person could move it again. The
            # ledger's promise is that an address never changes silently — it
            # is not a promise that a withdrawn merge stays mis-recorded.
            _displaced.append((_frozen[_tkey], slug, strip_ticks(p["name"])))
            _frozen[_tkey] = slug
        else:
            base = kebab(clean(p["name"])) or ("person-" + str(tid))
            slug = base
            n = 2
            while slug in people or slug in used:
                slug = f"{base}-{n}"; n += 1
            _minted.append((_tkey, slug))
        used.add(slug)
        slug_of_tree[tid] = slug
        people[slug] = {
            "slug": slug, "name": strip_ticks(p["name"]),
            "surname": (strip_ticks(p.get("last")) or surname_of(p["name"])).upper(),
            "household": None, "role": None, "events": [],
            "sources": ["tree"], "living": False,
            "parents": [], "spouses": [], "children": [], "siblings": [],
        }
    r = people[slug]
    r["treeId"] = tid
    # WHO IS LIVING, by the kit's one rule and by nothing of this archive's own.
    # The inputs are read off the tree row and the register events the merge has
    # already attached to this record; nothing here decides the age bound.
    _by = lv.year_of(p.get("b"))
    # A death RECORD (a date, a Death or Burial fact, a register line) is recorded_dead; the tree's bare
    # `alive: false` and the line's bare `living: false` are FLAGS and go in as undated_dead (the kit, 25 Oct 2026):
    # for anyone born inside the window a flag frees nobody.
    _dead = lv.tree_death_record(p) or any(lv.event_is_death(e.get("event")) for e in r["events"])
    _flag = lv.tree_death_flag(p)
    if _by is None:
        # no tree birth: the register's own birth or baptism year, if a record gave one
        _ys = sorted(lv.year_of(e.get("date")) for e in r["events"]
                     if (own_event(e.get("event"), "birth") or own_event(e.get("event"), "baptism"))
                     and lv.year_of(e.get("date")))
        _by = _ys[0] if _ys else None
    _g = spine_tree.get(tid)
    if _g and _g.get("died"):
        _dead = True                       # the archive's own line records the death
    elif _g and _g.get("living") is False:
        _flag = True                       # the line says only that the person is no longer living
    _cites = lv.citation_strings(r["events"])
    EVIDENCE[slug] = (tid, _by, _dead, _cites, _flag)
    r["living"] = bool(lr.is_living(_by, _dead, _cites, lv.THIS_YEAR, youngest_child_year=YOUNGEST_CHILD.get(tid),
                                    said_living=(tid in SAID_LIVING), undated_dead=_flag))
    if r["living"]:
        # a name, the place in the family (the edges, below) and a town and
        # country. Deliberate, and nothing else: no b, d, bp, dp, no events.
        r["place"] = lv.town_country(p.get("bp"), KNOWN_COUNTRY)
        r["rel"] = ("you" if p.get("rel") == "This is you"
                    else ANCESTOR_REL.get(p["id"])
                    or (str(p.get("rel") or "").lower() if str(p.get("rel") or "").lower().startswith("your ")
                        else "relative"))
    else:
        # THE TREE FILLS BLANKS. IT DOES NOT OVERWRITE THE REGISTERS.
        #
        # This loop used to assign unconditionally, so on a merged record the
        # tree's value replaced whatever the acts had given. It was invisible
        # until Luigi Falco was merged on 23 September 2026 and his birth went
        # from «21 Dec 1819» — the parish baptism, «nominatus est Aloysius»,
        # read from the image — to «1823», which is the tree's own guess with
        # no document behind it.
        #
        # The archive already ranks its sources for relationship edges:
        # line 0, register 1, tree 2. Dates now obey the same order.
        for src, dst in (("b","b"),("d","d"),("bp","bp"),("dp","dp")):
            if not p.get(src):
                continue
            if r.get(dst):
                if strip_ticks(p[src]) != r[dst]:
                    _TREE_YIELDED.append((r["slug"], dst, r[dst], strip_ticks(p[src])))
                continue
            r[dst] = strip_ticks(p[src])
            r.setdefault("dateFrom", {})[dst] = "tree"

# ----------------------------------------------------------- the edges

REL = {"parents": ("father", "mother"), "children": ("son", "daughter"),
       "spouses": ("wife", "husband", "spouse"), "siblings": ("brother", "sister")}

# How much a source is worth, strongest first. `line` is the archive's own
# argued identification; `register` is a clerk's own words; `tree` is
# unverified. An edge keeps ALL of its sources — knowing that two independent
# sources agree is worth more than either alone, and the page shows both.
RANK = {"line": 0, "register": 1, "tree": 2}

def put(rec, bucket, slug, name, via):
    for e in rec[bucket]:
        if e["slug"] == slug:
            if via not in e["vias"]:
                e["vias"] = sorted(set(e["vias"] + [via]), key=lambda v: RANK[v])
                e["via"] = e["vias"][0]
            return
    rec[bucket].append({"slug": slug, "name": name, "via": via, "vias": [via]})

# from the family tree
for p in tree:
    if is_placeholder(p.get("name")): continue
    me = people.get(slug_of_tree.get(p["id"]))
    if not me: continue
    for e in (p.get("relatives") or []):
        other = by_id.get(e.get("id"))
        if not other or is_placeholder(other.get("name")): continue
        oslug = slug_of_tree.get(other["id"])
        if not oslug or oslug == me["slug"]: continue
        rel = (e.get("rel") or "").lower()
        for bucket, words in REL.items():
            if any(rel.endswith(w) for w in words):
                put(me, bucket, oslug, strip_ticks(other["name"]), "tree")
                break

_inlaw_edges = []
# from the registers: a household name is "Father & Mother", its children the
# members marked child. These are relationships a clerk wrote down.
for h in households:
    parts = [s.strip() for s in h["name"].split("&")]
    heads, kids, inlaws = [], [], []
    for k in hh_order:
        p = hh_people[k]
        here = p["household"] == h["name"] or p.get("alsoChildIn") == h["name"]
        if not here: continue
        if p["household"] != h["name"] and p.get("alsoChildIn") == h["name"]:
            # she is a child in THIS house and a head in her own
            kids.append(p); continue
        if (p["role"] or "").lower() in NOT_KIN:
            continue                       # a witness is not a relative
        _rl = (p["role"] or "").lower()
        # ONLY A PARENT. «sister of the bride» ends in the same three words and
        # is not a parent of anybody; the first draft of this rule made CARMELA
        # CRISCI her own sister's mother, which the build printed and this line
        # exists to stop. The role must SAY father or mother.
        if (("of the groom" in _rl or "of the bride" in _rl)
                and (_rl.startswith("father") or _rl.startswith("mother")
                     or "consenting father" in _rl or "consenting mother" in _rl)):
            # A MARRIAGE ACT NAMES BOTH SPOUSES' PARENTS, and this archive
            # records them in the couple's own household under «father of the
            # groom», «mother of the bride» and the like. Until today the
            # builder made no edge from those roles, so PASQUALE FALCO and
            # CHIARA RIVETTI of generation two stood on their own pages with
            # no line to their son VINCENZO, whose marriage act of 15 October
            # 1814 names them — work-list row 97.
            inlaws.append((p, "groom" if "of the groom" in _rl else "bride"))
            continue
        _kin_below = (p["role"] or "").lower().startswith(("grand", "great")) or p["role"] in CHILD_ROLES
        if (any(clean(x) == clean(p["name"]) for x in parts) and not _kin_below) or p["role"] in PARENT_ROLES:
            heads.append(p)
        elif p["role"] in CHILD_ROLES:
            kids.append(p)
    # THE EDGE IS DRAWN ONLY WHERE IT IS FREE, which is what row 97 asked for.
    #
    # «father of the groom» names a relationship; it does not say WHICH record
    # on this site is the other end of it, and this archive holds several
    # Pasquale Falco. So nothing is matched across the archive by name. The
    # groom is taken from THIS household's own name — «X & Y» is the archive's
    # own statement of who the couple are, husband first — and the edge is made
    # only when exactly one head of this household carries that name. Where the
    # name is ambiguous or the household is not a couple, nothing is drawn and
    # the page keeps saying so.
    for _p, _side in inlaws:
        _want = parts[0] if _side == "groom" else (parts[1] if len(parts) > 1 else None)
        if not _want: continue
        # MATCH THE PERSON STRING, NOT A CLEANED NAME.
        #
        # `clean()` strips brackets so that old URLs keep working, and this
        # archive's way of telling two people of one name apart is exactly a
        # bracketed qualifier — «Vincenzo Falco (of Angelo, of Via Corso)»
        # cleans to «Vincenzo Falco» and collides with his own grandfather.
        # The first draft of this rule matched on clean() and so drew no edge
        # at all in the household row 97 was raised about. So: the exact string
        # first, and the cleaned form only as a fallback when it is unambiguous.
        _cand = [q for q in heads if q["name"] == _want]
        if len(_cand) != 1:
            _cand = [q for q in heads if clean(q["name"]) == clean(_want)]
        if len(_cand) != 1: continue
        _child = _cand[0]
        if _child["slug"] == _p["slug"]: continue
        put(people[_p["slug"]], "children", _child["slug"], _child["name"], "register")
        put(people[_child["slug"]], "parents", _p["slug"], _p["name"], "register")
        _inlaw_edges.append((h["id"], _p["name"], _side, _child["name"]))
    for a in heads:
        for b in heads:
            if a is not b: put(people[a["slug"]], "spouses", b["slug"], b["name"], "register")
        for c in kids:
            put(people[a["slug"]], "children", c["slug"], c["name"], "register")
            put(people[c["slug"]], "parents", a["slug"], a["name"], "register")
    for c in kids:
        for d in kids:
            if c is not d: put(people[c["slug"]], "siblings", d["slug"], d["name"], "register")

for r in people.values():
    tid = r.get("treeId")
    if tid and tid in spine_tree:
        g = spine_tree[tid]
        r["gen"] = g["gen"]; r["line"] = g
        if tid in spine_variant:
            r["spouseVariant"] = True
        continue
    if r["household"] and r["role"] not in NOT_HEAD:
        parts = [x.strip() for x in r["household"].split("&")]
        if any(clean(x) == clean(r["name"]) for x in parts):
            g = generation_of(r["name"], [x for x in parts if clean(x) != clean(r["name"])])
            if g:
                r["gen"] = g["gen"]; r["line"] = g

# --------------------------------------- the line itself, as its own edges
#
# The direct line is the archive's own published identification, argued act by
# act on /direct-line. It is not in the tree (the tree still heads the line
# with Agostino Falcone) and it is only partly in the households. So it is
# written in as edges of its own, marked `line`, and the nine generations
# become walkable from any one of them.
_per_gen = collections.defaultdict(list)
for r in people.values():
    if r.get("gen"):
        _per_gen[r["gen"]].append(r["slug"])
_twice = {g: v for g, v in _per_gen.items() if len(v) != 1}
if _twice:
    raise SystemExit(f"a generation of the direct line is numbered on more than one record: {_twice}")
gen_slug = {r["gen"]: r["slug"] for r in people.values() if r.get("gen")}
for n in sorted(gen_slug):
    child = people[gen_slug[n]]
    par = people.get(gen_slug.get(n - 1))
    if par:
        put(child, "parents", par["slug"], par["name"], "line")
        put(par, "children", child["slug"], child["name"], "line")
    # the spouse the line names, where that person has a record here
    g = child.get("line") or {}
    sp = clean(g.get("spouse") or "")
    if sp:
        cand = [r for r in people.values()
                if r["slug"] != child["slug"] and (forms(r["name"]) & forms(sp))]
        if len(cand) == 1:
            put(child, "spouses", cand[0]["slug"], cand[0]["name"], "line")
            put(cand[0], "spouses", child["slug"], child["name"], "line")

# ------------------------------- claims the archive has already superseded
#
# The family tree gives PASQUALE FALCO of generation two a father called
# AGOSTINO FALCONE. That is the ancestor this archive examined and DISCARDED —
# the whole of /method's first section is about replacing him with Matteo
# Falco. Drawing him as Pasquale's father without a word would quietly put a
# retracted claim back on the site.
#
# So: for a generation of the line, a tree parent who is not the generation
# before it is marked superseded, and the page says so instead of hiding it.
for n in sorted(gen_slug):
    if n < 2:
        continue
    child = people[gen_slug[n]]
    prev = gen_slug.get(n - 1)
    prev_sp = None
    g_prev = people.get(prev, {}).get("line") or {}
    for e in child["parents"]:
        if e["via"] != "tree":
            continue
        if e["slug"] == prev:
            continue
        if g_prev and (forms(e["name"]) & forms(g_prev.get("spouse") or "")):
            continue          # that is the previous generation's own wife
        e["superseded"] = (
            f"The family tree makes this person a parent of generation {n}. "
            f"This archive does not: it identifies generation {n - 1} as "
            f"{people[prev]['name'] if prev else 'someone else'}. "
            "The reasoning is on the Method page."
        )

# ------------------------------------------------- DISPLAY DATES FROM THE ACTS
#
# 22 September 2026. A person known ONLY from the registers had no `b` and no
# `d` — those two fields are copied from the tree and from the register index,
# and a household EVENT never reached them. So the archive's best work, the
# acts read off the image, produced person pages with no dates on them, while
# the unverified tree produced pages with dates and no acts.
#
# It showed up three ways at once: Mariantonia Carfora, whose birth act and
# marriage act were both published, was `first: null, last: null` in
# married-in.json; sixty-eight people carried a dated BIRTH event and an empty
# `b`, and a hundred and three a dated DEATH event and an empty `d`; and SIX
# Antonio Falco stood on the people index, two of them — one from an act of
# 13 May 1843 and one from the tree at 13 May 1843 — obviously the same man.
#
# THIS RUNS AFTER EVERY MERGE AND EVERY EDGE IS SETTLED, on purpose. It fills
# a blank field for DISPLAY and cannot change who is joined to whom: the merge
# decisions above have already been taken, and this only writes where the tree
# and the register both said nothing. Anything else would be a graph change
# dressed up as a cosmetic one, and this archive has been badly burnt by one of
# those. The living-people strip below still runs after it.
_ACT_DATE = 0
_ACT_OVER_TREE = []
_DATE_CONFLICT = []
for r in people.values():
    for _f, _kind in (("b", "birth"), ("d", "death")):
        # An ACT DISPLACES A TREE DATE. Luigi Falco was merged on 23 September
        # 2026 and his birth became «1823», the tree's undocumented guess,
        # over «21 Dec 1819» — the parish baptism read from the image. The
        # tree filled the field before this pass ran, so the blanks-only rule
        # let it stand. The registers outrank the tree here as they do on
        # every relationship edge.
        # A WINDOW IS NOT A DATE. «before 2 Feb 1845» is where a household row says a man was already dead when
        # his daughter married; when his own death act has since been read, the act must replace it. Found by the
        # drift audit of 18 October 2026: Gennaro Morgillo's page said he died «before 2 Feb 1845» beside his own
        # death act of 4 Aug 1843, because a register-sourced value was never allowed to be displaced.
        _window = bool(re.match(r"\s*(before|after|by|circa|c\.)\b", str(r.get(_f) or ""), re.I))
        if r.get(_f) and (r.get("dateFrom") or {}).get(_f) != "tree" and not _window:
            continue
        # EXACT DATES FIRST. A «death window» row («before 2 Feb 1845») is also an own-death event; taken in file
        # order it beat the act dated 4 Aug 1843 that stood after it. A window is used only if nothing exact exists.
        _isw = lambda e: bool(re.match(r"\s*(before|after|by|circa|c\.)\b", str(e.get("date") or ""), re.I))
        _evs = sorted(r.get("events") or [], key=_isw)
        for _e in _evs:
            if not own_event(_e.get("event"), _kind):
                continue
            _dt = str(_e.get("date") or "").strip()
            if not _dt or _dt == "\u2014" or not re.search(r"\b1[6-9]\d\d\b", _dt):
                continue
            # A DATE, NOT PROSE. The register carries strings like
            # «1897 — NO ACT FOUND», which state the absence of a record and
            # contain a year. Writing that into `b` would turn a careful nil
            # into a birth date.
            if len(_dt) > 24 or re.search(r"[a-z]{3,}", _dt.lower()) and not re.search(
                    r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", _dt.lower()):
                continue
            # AN ACT MAY REFINE A TREE DATE. IT MAY NOT SILENTLY CONTRADICT IT.
            # «Angela Maria Falco» had 1772 from the tree and an act of 19
            # January 1822 — fifty years apart, which is not a better date for
            # one person but a sign that the merge joined two. Where the years
            # disagree the tree's value STAYS and the disagreement is reported,
            # because it is a question about identity and not about display.
            if (r.get("dateFrom") or {}).get(_f) == "tree" and r.get(_f):
                if not (years(r[_f]) & years(_dt)):
                    # THE ACT WINS, AND THE CONTRADICTION IS REPORTED ANYWAY.
                    # The archive ranks its sources line > register > tree on
                    # every relationship edge; dates follow. A document beats
                    # an undated tree entry even when they disagree by fifty
                    # years — but a fifty-year disagreement is not a date
                    # problem, it is a sign the MERGE joined two people, and
                    # no date rule can repair that. It is printed on every
                    # build so it cannot go quiet.
                    _DATE_CONFLICT.append((r["slug"], _f, r[_f], _dt))
            if r.get(_f) and r[_f] != _dt:
                _ACT_OVER_TREE.append((r["slug"], _f, r[_f], _dt))
            r[_f] = _dt
            r.setdefault("dateFrom", {})[_f] = "act"
            _ACT_DATE += 1
            break
print(f"  display dates taken from acts: {_ACT_DATE} (after merging, never before)")
print(f"  acts that displaced a tree date: {len(_ACT_OVER_TREE)}")
if _DATE_CONFLICT:
    print(f"  ACTS THAT CONTRADICT A TREE DATE — the act is used, the MERGE is suspect: {len(_DATE_CONFLICT)}")
    for _s, _f, _tree, _act in _DATE_CONFLICT:
        print(f"      {_s} {_f}: tree said {_tree!r}, act says {_act!r} — same person?")
for _s, _f, _tree, _act in _ACT_OVER_TREE:
    print(f"      {_s} {_f}: the tree said {_tree!r}, the act says {_act!r}")

# A LIVING PERSON KEEPS A NAME, THEIR RELATIONSHIPS AND A TOWN AND COUNTRY.
# Anything a merged register record attached to them — events, dates, the
# household label it was filed under, the role, the join basis, the line's own
# notes — is dropped here, after every merge, so nothing leaks through a join.
_LINE_KEEP = ("gen", "name", "spouse", "confidence", "living")
for r in people.values():
    if r["living"]:
        r["events"] = []
        for f in ("b","d","bp","dp","dateFrom","mergedOn","alsoChildIn","spouseVariant"):
            r.pop(f, None)
        r["household"] = None; r["role"] = None; r.pop("hid", None)
        if r.get("line"):
            r["line"] = {k: v for k, v in r["line"].items() if k in _LINE_KEEP}

# ------------------------------------------------------------- HELD OUT
#
# An undated person who might be a child is not published at all — no page, and
# not named as anyone's relative: not recorded dead, no public source, no birth
# year, and a living parent. The kit's rule decides;
# this applies it to the graph that has just been built, so «a living parent» is
# the parent as the graph records them (tree, register or line).
#
# 25 OCTOBER 2026, THE POSSIBLE-MINOR SUPPLEMENT. The kit's rule does not hold out a child whose birth year is known,
# and David's later ruling is that a possible minor is not published at all. The kit is not edited from here, so
# tools/living_v2.py says who the extra possible minors are (born 18 years ago or less; or undated with a parent born
# 1975 or later) and this passes them to the kit's is_held_out as held_ids: the kit still decides, the archive only
# names the people the kit's rule leaves out.
_held_slugs, _held_tids = set(), set()
_minor_tids = set()
for _s, (_tid, _by, _dead, _cites, _flag) in EVIDENCE.items():
    _pys = [EVIDENCE[e["slug"]][1] for e in people[_s]["parents"] if e["slug"] in EVIDENCE]
    if lv.is_possible_minor(_by, _dead, _pys, lv.THIS_YEAR):
        _minor_tids.add(_tid)
for _s, (_tid, _by, _dead, _cites, _flag) in EVIDENCE.items():
    _r = people[_s]
    _parent_living = any(people[e["slug"]]["living"] for e in _r["parents"] if e["slug"] in people)
    if lr.is_held_out(_tid, _by, _dead, _cites, _parent_living, held_ids=_minor_tids, today_year=lv.THIS_YEAR,
                      youngest_child_year=YOUNGEST_CHILD.get(_tid), undated_dead=_flag):
        _held_slugs.add(_s); _held_tids.add(_tid)
for _s in sorted(_held_slugs):
    if people[_s]["household"] or people[_s]["events"] or people[_s].get("gen"):
        raise SystemExit("a held-out person is also a register or direct-line record — "
                         "stop and look: " + _s)
for _s in _held_slugs:
    del people[_s]
for _tid in list(slug_of_tree):
    if _tid in _held_tids: del slug_of_tree[_tid]
for _r in people.values():
    for _b in ("parents", "spouses", "children", "siblings"):
        _r[_b] = [e for e in _r[_b] if e["slug"] not in _held_slugs]
print(f"  held out (undated with a living parent, or a possible minor: no page and no name anywhere): {len(_held_slugs)} ({len(_minor_tids)} by the 25 October possible-minor supplement)")

# ------------------------------------------------------------- self-check
#
# A genealogy that contradicts itself is worse than one with gaps, and these
# checks exist because every one of them caught something real while this file
# was being written: a witness turned into a husband, a daughter filed as a
# parent, a wife listed twice as two women, and an infant son merged into his
# own grandfather so that generation two became generation three's child.
import sys as _sys
_sys.setrecursionlimit(6000)

def self_check(recs):
    ix = {r["slug"]: r for r in recs}
    problems = collections.Counter()
    detail = collections.defaultdict(list)
    def bad(kind, what):
        problems[kind] += 1
        if len(detail[kind]) < 4: detail[kind].append(what)
    for r in recs:
        me = r["slug"]
        for b in ("parents", "spouses", "children", "siblings"):
            for e in r[b]:
                if e["slug"] == me: bad("a person joined to themselves", f"{r['name']} ({b})")
                if e["slug"] not in ix: bad("an edge to nobody", f"{r['name']} -> {e['slug']}")
        for e in r["parents"]:
            q = ix.get(e["slug"])
            if q and not any(c["slug"] == me for c in q["children"]):
                bad("a parent who does not have the child back", f"{r['name']} <- {e['name']}")
        for e in r["spouses"]:
            q = ix.get(e["slug"])
            if q and not any(c["slug"] == me for c in q["spouses"]):
                bad("a marriage only one of them is in", f"{r['name']} ~ {e['name']}")
        ps = {e["slug"] for e in r["parents"]}
        if ps & {e["slug"] for e in r["children"]}: bad("parent AND child of one person", r["name"])
        if ps & {e["slug"] for e in r["spouses"]}: bad("parent AND spouse of one person", r["name"])
        if r["living"] and (r.get("b") or r.get("d") or r.get("bp") or r.get("dp") or r["events"]):
            bad("A LIVING PERSON CARRYING DATES", r["name"])
    def is_own_ancestor(sl, stack):
        for e in ix[sl]["parents"]:
            if e["slug"] in stack: return True
            if is_own_ancestor(e["slug"], stack | {e["slug"]}): return True
        return False
    for r in recs:
        if is_own_ancestor(r["slug"], {r["slug"]}):
            bad("somebody is their own ancestor", r["name"])
    return problems, detail

# ------------------------------------------- the register's own prose
#
# The register carries 2,768 rows that say, in words, "named as a parent of X"
# and 544 that say "named as the spouse of X". Until now the graph ignored all
# of them, which is why thirteen people sat in this archive joined to nobody
# while a clerk had written down exactly who they belonged to.
#
# It is read under the SAME rule the rest of the site uses for a name: an edge
# is made only when BOTH sides answer to exactly ONE person in the graph. Where
# a name is shared the join is refused and counted, because a guess dressed as
# an edge is worse than an isolate. This is why the yield is small relative to
# the 2,768 — most of those rows name people the graph does not hold.
import re as _re

_by_name = collections.defaultdict(list)
for _r in people.values():
    _by_name[clean(_r["name"]).lower()].append(_r)

def _only(nm):
    """The one person of this name, or None if none or several."""
    hits = _by_name.get(clean(strip_ticks(nm or "")).lower(), [])
    return hits[0] if len(hits) == 1 else None

_prose_added, _prose_refused = 0, collections.Counter()
for _row in json.load(open(path("site/src/data/register.json"), encoding="utf-8")):
    _d = _row.get("detail") or ""
    _who = _only(_row.get("name"))

    _m = _re.match(r"named as a parent of ([^,;·]+)", _d)
    if _m:
        _child = _only(_m.group(1))
        if _who and _child and _who["slug"] != _child["slug"]:
            put(_who,   "children", _child["slug"], _child["name"], "register")
            put(_child, "parents",  _who["slug"],   _who["name"],   "register")
            _prose_added += 1
        else:
            _prose_refused["parent-of: a name answering to none or several"] += 1
        continue

    # A third phrasing, and the one that kept Silvestro Quotolo alone: the row
    # says "named as ANNA's father" — the child by FORENAME ONLY — and appends
    # the household, "Don Nicola Rivetti & Donna Anna Quotolo". A bare forename
    # is not an identification, so it is resolved against THAT HOUSEHOLD and
    # nowhere else, and only when exactly one member of it answers to the name.
    _m = _re.match(r"named as ([A-Z][\w'’]+)(?:'s|’s) (father|mother)\b", _d)
    if _m:
        _fore, _role = _m.group(1), _m.group(2)
        _house = [h.strip() for h in _re.split(r"\s*&\s*", _d.split("·")[-1])]
        _cands = [_only(h) for h in _house]
        _cands = [c for c in _cands
                  if c and clean(c["name"]).lower().split()[-1:] != []
                  and _fore.lower() in clean(c["name"]).lower().split()]
        _cands = [c for c in _cands if c and (not _who or c["slug"] != _who["slug"])]
        if _who and len(_cands) == 1:
            _child = _cands[0]
            put(_who,   "children", _child["slug"], _child["name"], "register")
            put(_child, "parents",  _who["slug"],   _who["name"],   "register")
            _prose_added += 1
        else:
            _prose_refused["forename-only: the household does not answer to it"] += 1
        continue

    _m = _re.match(r"named as the spouse of ([^,;·]+)", _d)
    if _m:
        _sp = _only(_m.group(1))
        if _who and _sp and _who["slug"] != _sp["slug"]:
            put(_who, "spouses", _sp["slug"], _sp["name"], "register")
            put(_sp,  "spouses", _who["slug"], _who["name"], "register")
            _prose_added += 1
        else:
            _prose_refused["spouse-of: a name answering to none or several"] += 1

print(f"  register prose read: {_prose_added} edges added, "
      f"{sum(_prose_refused.values())} refused for an ambiguous name")

out = sorted(people.values(), key=lambda r: (r["surname"], clean(r["name"])))

# ------------------------------------------- verdicts on a tree DATE
#
# A tree date can be shown to be impossible by a document that gives no date of
# its own. Vittoria Cimmino is the case: the tree has her born 1877 and dead
# 1857, mother of a son born 1807; the parish marriage act of 16 May 1796
# (read from the image, notes/gioacchino-vittoria-marriage-1796.md) has her
# marrying Gioacchino Falco, so she was born long before 1877. That act has no
# age in it, so there is nothing to put in the field instead — and this archive
# does not repair a source by guessing the digit it thinks was meant.
#
# So the date is RETIRED and not replaced: the field is emptied, and the value
# and the reason are kept on the record as `retiredDates`, printed on the page,
# beside the chart, where a correction is shown rather than swapped. A verdict
# whose value the tree no longer carries is reported, never applied.
_tpath = path("site/src/data/tree-date-verdicts.json")
if os.path.exists(_tpath):
    _by_tid = {r.get("treeId"): r for r in people.values() if r.get("treeId")}
    _tapplied = _tmissed = 0
    for _tv in json.load(open(_tpath, encoding="utf-8")).get("verdicts", []):
        _rec = _by_tid.get(_tv["treeId"])
        _f = _tv["field"]
        if (not _rec or _rec.get(_f) != _tv["value"]
                or (_rec.get("dateFrom") or {}).get(_f) != "tree"):
            _tmissed += 1; continue
        _rec.pop(_f)
        _rec["dateFrom"].pop(_f, None)
        _rec.setdefault("retiredDates", {})[_f] = {"value": _tv["value"], "reason": _tv["reason"]}
        _tapplied += 1
    print(f"  tree dates retired       : {_tapplied}" + (f", {_tmissed} no longer match the tree" if _tmissed else ""))

# ---------------------------------------------------- line.json OWNS the line.
#
# `line.json` is this archive's own argued statement about the nine generations
# of the direct line, and until 27 September 2026 NOTHING READ ITS DATES. The
# person graph took `b` and `d` from the family tree and the registers only, so
# the file the archive treats as most authoritative was the one source that
# could not reach a person page.
#
# It showed as a contradiction between two pages of the same site. CARMINE
# FALCO of generation eight died in 2026 — family knowledge, given by David on
# 10 September 2026 and recorded in line.json that day — and `/people/
# carmine-falco/` went on saying he had no death at all. `check:kin` counted
# him among the birth-only, and a work-list row was written on the premise
# that this archive held no death for him. It held one, on the other page.
#
# The estate's ranking is line > register > tree. So: fill a blank from
# line.json, and where line.json and the existing value DISAGREE, print it
# every build rather than silently choosing — a disagreement between the
# archive's own argument and its sources is a finding, not a merge conflict.
_LINE_ONLY_DATE = re.compile(r"^\s*(\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4}|[A-Za-z]{3,9}\s+\d{1,2},?\s+\d{4}|\d{4})\s*$")
_by_gen = {}
for _r in out:
    if _r.get("gen"):
        _by_gen.setdefault(_r["gen"], []).append(_r)
_line_filled, _line_clash = [], []
for _g in (line if isinstance(line, list) else (line.get("generations") or [])):
    _cands = _by_gen.get(_g.get("gen")) or []
    if len(_cands) != 1:
        continue                      # never guess which person a generation is
    _p = _cands[0]
    for _src, _dst in (("born", "b"), ("died", "d")):
        # «18 July 1802 — Arienzo, buried …» is a date with its place after a
        # dash; «about 1747 — …» is not a date and still fills nothing.
        _v = str(_g.get(_src) or "").split(" — ")[0].strip()
        if not _LINE_ONLY_DATE.match(_v):
            continue
        _cur = str(_p.get(_dst) or "").strip()
        if not _cur:
            _p[_dst] = _v
            _line_filled.append(f"{_p['name']} {_dst}={_v}")
        elif years(_cur) and years(_v) and not (years(_cur) & years(_v)):
            _line_clash.append(f"{_p['name']} {_dst}: line.json {_v!r} vs {_cur!r}")
if _line_filled:
    print(f"  line.json filled {len(_line_filled)} date(s) the person graph did not have: "
          + "; ".join(_line_filled))
if _line_clash:
    print(f"  LINE.JSON DISAGREES WITH THE PERSON GRAPH on {len(_line_clash)} date(s) — "
          f"the archive's own argument against its own sources, left standing and printed:")
    for _c in _line_clash:
        print("      " + _c)


# ---------------------------------------------------------------- why a page
# draws no chart at all.
#
# 111 of this archive's person pages draw NO family chart, and a page that
# draws nothing makes a claim in silence — which is the one thing this archive
# does not do in words. The kit's PersonTree hides the figure when every tier
# is empty; passing `always` shows it with a caption instead, and the caption
# has to state the TRUE reason, which differs per person.
#
# The classification is made here, in the data, rather than in the template,
# so that it is visible to the gates and so the template holds only prose.
# The reasons are not interchangeable: an ancestor named inside somebody
# else's act, a witness who is not kin at all, and a child whose parents are
# named in the HOUSEHOLD NAME but hold no record of their own are three
# different statements, and only the third is a gap this archive could close.
_ANCESTOR = {"grandfather", "grandmother", "great-grandfather", "great-grandmother",
             "great-grandfather of the children", "great-grandmother of the children"}
_ATTENDED = {"witness", "declarant", "midwife"}
_members_in = collections.Counter()
for _h in households:
    for _m in _h["members"]:
        _members_in[_h["name"]] += 1
for _r in out:
    if _r["parents"] or _r["spouses"] or _r["children"] or _r["siblings"]:
        continue
    _role = (_r.get("role") or "").strip().lower()
    _hh = _r.get("household")
    if _r.get("living"):
        _r["noKin"] = "living"
    elif _role in _ANCESTOR:
        _r["noKin"] = "ancestor-in-another-act"
    elif _role in _ATTENDED:
        _r["noKin"] = "attended-the-act"
    elif _hh and _members_in.get(_hh, 0) <= 1 and "&" in _hh:
        # The household NAME asserts a couple; the member list holds one row.
        _r["noKin"] = "kin-named-only-in-the-household-name"
    elif _role == "married in":
        _r["noKin"] = "married-in"
    elif "of the bride" in _role or "of the groom" in _role or "consenting" in _role:
        # THE ACT STATES A RELATIONSHIP AND THIS ARCHIVE HAS NOT DRAWN IT.
        # «father of the groom» in the groom's own household is a statement of
        # parentage; PASQUALE FALCO of the direct line stands here as an
        # edge-less record under exactly that role. These are not absences —
        # they are edges the builder does not yet make, and saying "nothing is
        # recorded" on such a page would be false. Work-list row 97.
        _r["noKin"] = "stated-but-not-drawn"
    else:
        _r["noKin"] = "no-edge-recorded"
if _inlaw_edges:
    print(f"  marriage-act parents joined to their own child: {len(_inlaw_edges)}")
    for _hid, _who, _side, _ch in _inlaw_edges:
        print(f"      {_who} -> {_ch}   ({_side}, {_hid})")
else:
    print("  marriage-act parents joined to their own child: 0")
print("  pages that will draw an EMPTY chart with a stated reason: "
      + ", ".join(f"{_v} {_k}" for _k, _v in
                  collections.Counter(r["noKin"] for r in out if r.get("noKin")).most_common()))
_p, _d = self_check(out)
if _p:
    print("  SELF-CHECK FAILED:")
    for k, n in _p.most_common():
        print(f"    {n:4}  {k}   e.g. {'; '.join(_d[k])}")
    raise SystemExit("refusing to write a contradictory genealogy")
# ---------------------------------------------------------- old addresses
#
# Joining two half-records into one person changes that person's address.
# Chiara Rivetti used to live at two URLs — one per household — and now lives
# at one. Both old addresses are kept alive as redirects: a public archive
# that renumbers its own people and lets the old links rot is not much of an
# archive.
# REDIRECTS ARE KEPT, NEVER REBUILT FROM SCRATCH.
#
# This dict used to be assembled fresh on every run from the same-person joins
# alone, and written over whatever was there. So a URL retired for any OTHER
# reason — a household merged away, a person merged into another, a slug
# re-minted because its ledger key changed — lost its redirect the next time
# anything else ran. On 23 September 2026 eighteen published URLs were 404ing
# for exactly that reason, and the repairs would have been wiped by the next
# build. A published URL is a promise; this file is where the promises live.
_AP = path("site/src/data/people-aliases.json")
try:
    alias = json.load(open(_AP, encoding="utf-8"))
except Exception:
    alias = {}
_before = len(alias)
for ck, hk in same_person.items():
    new_slug = hh_people[hk]["slug"]
    for k in (ck, hk):
        if k in old_slug and old_slug[k] != new_slug:
            alias[old_slug[k]] = new_slug
# A redirect must never outlive its destination, and must never shadow a live page.
_live = set(people)
alias = {k: v for k, v in alias.items() if k not in _held_slugs}
_dangling = sorted(k for k, v in alias.items() if v not in _live)
_shadow = sorted(k for k in alias if k in _live)
for k in _shadow:
    del alias[k]
alias = {k: v for k, v in sorted(alias.items()) if v in _live}
json.dump(alias, open(_AP, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"  {len(alias)} old person URLs kept alive as redirects "
      f"({len(alias) - _before:+d} this run)")

# ---------------------------------------------------------------------------
# THE LEDGER OF EVERY SLUG THIS ARCHIVE HAS EVER BUILT.
#
# Added 11 October 2026, the third time a published person URL has gone dark.
# The redirect block above only knows about the CHILD-to-HEAD join; it cannot
# see a person who existed as a TREE-ONLY record at `/people/clementina-falco/`
# and then merged into a household record at `/people/clementina-falco-2/`.
# The first address simply stopped existing, and nothing said so: the build
# printed «+0 this run» and every gate passed.
#
# A slug is a promise. This file is the list of promises, it only grows, and a
# build that breaks one of them stops here and names it. The repair is an entry
# in people-aliases.json, which is where the other promises already live.
# NAME IT UNIQUELY. `_LEDGER` was already taken, two hundred lines further up,
# for `site/src/data/person-slugs.json` — and reusing it here sent that file's
# contents to this path instead, on the first run, silently. A module-level
# single-underscore name is not a private name; it is a global.
_SLUG_LOG = path("data", "slug-ledger.txt")
_known = set()
if os.path.exists(_SLUG_LOG):
    with open(_SLUG_LOG, encoding="utf-8") as fh:
        _known = {l.strip() for l in fh if l.strip() and not l.startswith("#")}
# A HELD-OUT PERSON'S ADDRESS IS NOT A PROMISE THIS ARCHIVE KEEPS. The ledger is
# a public file, and a slug is a name: leaving a held-out person's here would
# publish them. Their slugs are removed from the ledger, from the frozen-slug
# file and from the redirects (counts only are printed), and their old URLs
# simply stop existing. That is the purpose of holding them out.
_pre = len(_known)
_known -= _held_slugs
_ledger_dropped = _pre - len(_known)
_dark = sorted(s for s in _known if s not in _live and s not in alias)
if _dark:
    print("\n  SLUGS THAT WERE PUBLISHED AND ARE NOW NEITHER LIVE NOR REDIRECTED:")
    for s in _dark:
        print(f"      /people/{s}/")
    print("  Add each one to site/src/data/people-aliases.json pointing at the\n"
          "  page that now holds that person, then run this again.")
    raise SystemExit(1)
_new_slugs = sorted((_known | _live) - _known)
with open(_SLUG_LOG, "w", encoding="utf-8") as fh:
    fh.write("# Every person slug this archive has ever built. Append-only.\n"
             "# A slug here that is not live must be in people-aliases.json.\n")
    for s in sorted(_known | _live):
        fh.write(s + "\n")
print(f"  held-out addresses dropped from the slug ledger: {_ledger_dropped}")
print(f"  slug ledger: {len(_known | _live)} promise(s) kept"
      + (f", {len(_new_slugs)} new this run" if _new_slugs else ""))
if _dangling:
    print(f"    dropped {len(_dangling)} redirect(s) whose destination no longer exists: "
          + ", ".join(_dangling[:5]))
if _shadow:
    print(f"    dropped {len(_shadow)} redirect(s) shadowing a live page: "
          + ", ".join(_shadow[:5]))

print("  self-check: clean — no cycles, no one-sided marriages, no dates on the living")

# ------------------------------------------- verdicts on contested parents
#
# Some people carry more than two parents. That is not always a disagreement:
# it can be a correction this archive keeps visible, a second record of one
# person it refuses to merge on a name, or a claim it examined and dropped.
# The chart cannot tell those apart from the edge alone, so the verdict is
# written down beside the edge instead of being argued only in prose.
#
#   retired  -> superseded, with the reason this archive disproved it
#   same-as  -> the same person as another parent already listed, left unmerged
_vpath = path("site/src/data/parent-verdicts.json")
if os.path.exists(_vpath):
    _v = json.load(open(_vpath, encoding="utf-8"))
    _applied = _missed = 0
    for _vd in _v.get("verdicts", []):
        _rec = people.get(_vd["child"])
        if not _rec:
            _missed += 1; continue
        for _e in _rec["parents"]:
            if _e["slug"] != _vd["parent"]:
                continue
            if _vd["verdict"] == "retired":
                _e["superseded"] = _vd["reason"]
            elif _vd["verdict"] == "same-as":
                _e["sameAs"] = _vd.get("sameAs")
                _e.pop("superseded", None)
                _e["kept"] = _vd["reason"]
            _applied += 1
            break
        else:
            _missed += 1
    print(f"  parent verdicts applied  : {_applied}" + (f", {_missed} no longer match an edge" if _missed else ""))

# The ledger is written EVERY run and deterministically — byte-identical when
# nothing new was minted — so a stamp or an orphan check can account for it. A
# file that is only sometimes written looks exactly like a file whose
# generator has been deleted; the Blazevic archive's own gate caught that.
for _k in [k for k in _frozen if k.startswith("tree:") and k[5:] in {str(t) for t in _held_tids}]:
    del _frozen[_k]
_minted = [(k, v) for k, v in _minted if v not in _held_slugs]
for _k, _s in _minted:
    _frozen.setdefault(_k, _s)
_ledger_doc["slugs"] = dict(sorted(_frozen.items()))
open(_LEDGER, "w", encoding="utf-8").write(
    json.dumps(_ledger_doc, ensure_ascii=False, indent=1) + "\n")
if _minted:
    print(f"  person-slugs.json: {len(_minted)} new slug(s) frozen")
# A SLUG TAKEN AWAY FROM SOMEBODY MUST NEVER BE SILENT. When a merge is
# withdrawn, the register half keeps the frozen address and the tree half is
# moved; before 27 September 2026 the tree half instead OVERWROTE the register
# half and two documented deaths vanished with no line of output at all.
if _displaced:
    print(f"  SLUGS DISPLACED BY A WITHDRAWN MERGE: {len(_displaced)} — the register half kept")
    print(f"  the frozen address because it has an act behind it; the tree half moved:")
    for _was, _now, _nm in _displaced:
        print(f"      {_nm}: tree half /{_was}/ -> /{_now}/")

json.dump(out, open(path("site/src/data/people.json"), "w"), ensure_ascii=False, indent=0)

# --------------------------------------------------------------- report
edge_via = collections.Counter(
    e["via"] for r in out for b in ("parents","spouses","children","siblings") for e in r[b])
print(f"{len(out)} people written")
print(f"  from the registers only : {sum(1 for r in out if r['sources'] == ['register'])}")
print(f"  from the tree only      : {sum(1 for r in out if r['sources'] == ['tree'])}")
print(f"  merged from both        : {sum(1 for r in out if len(r['sources']) > 1)}"
      f"  ({collections.Counter(r.get('mergedOn') for r in out if r.get('mergedOn'))})")
print(f"  living, name+place only : {sum(1 for r in out if r['living'])}")
print(f"  with any relationship   : {sum(1 for r in out if any(r[b] for b in ('parents','spouses','children','siblings')))}")
print(f"  relationship edges      : {dict(edge_via)}")
print(f"  the tree deferred to the registers on {len(_TREE_YIELDED)} date(s):")
for _s, _f, _was, _tree in _TREE_YIELDED:
    print(f"      {_s} {_f}: kept {_was!r}, declined the tree's {_tree!r}")
print(f"  merges refused (same name, no date agreement): {len(refused)}")
for nm, n in refused[:6]: print(f"      {nm} — {n} in the tree")
