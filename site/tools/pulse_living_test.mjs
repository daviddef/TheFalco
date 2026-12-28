/* The living guard on /whats-new/ (src/lib/pulse-living.js), tested two ways. Run by `npm run check:pulse-living` (part of `npm run build`).
   1. A MADE-UP fixture: invented people, one marked living, one dead namesake-free neighbour. The living one must not show in the people strip,
      a row's «found for» chips, a was / now chip or the Atom feed, however the row names them (a page link, free text, a chip); and with the
      guard removed they DO show (so the test fails if the guard is ever dropped).
   2. THE REAL DATA: the guard built from people.json holds every living slug, and the real search log put through buildPulse with it
      shows no living page in the strip or the feed. No name is printed. */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { buildPulse } from "@daviddef/archive-kit/lib/pulse.js";
import { peopleOf, feedEntries, atomFeed } from "@daviddef/archive-kit/lib/wn.js";
import { livingGuard, namesOf } from "../src/lib/pulse-living.js";

const here = path.dirname(fileURLToPath(import.meta.url));
const TODAY = "2026-12-28";
const fails = [];
const t = (id, ok) => { if (!ok) fails.push(id); };

/* ---- 1. made-up people: nobody real ---- */
const PEOPLE = [
  { slug: "zeta-quillon-1975", name: 'Zeta "Zee" Quillon (Marlowe)', living: true },
  { slug: "orrin-vale-1971", name: "Orrin Vale", living: true },
  { slug: "dara-pell-1850", name: "Dara Pell", living: false },
  { slug: "wick-ember-1812", name: "Wick Ember" },
];
const g = livingGuard(PEOPLE);
t("guard-paths", g.paths.join() === "/people/zeta-quillon-1975/,/people/orrin-vale-1971/");
t("guard-slugs", g.slugs.length === 2 && !g.slugs.includes("dara-pell-1850") && !g.slugs.includes("wick-ember-1812"));
t("guard-names", ["Zeta Quillon", 'Zeta "Zee" Quillon', "Orrin Vale"].every((n) => g.names.includes(n)) && !g.names.some((n) => /Pell|Ember/.test(n)));
t("guard-names-fold", namesOf({ name: 'Zeta "Zee" Quillon (Marlowe)' }).includes("Zeta Quillon"));
t("guard-cutoff-derived", g.cutoffYear === new Date().getFullYear() - 80 && livingGuard(PEOPLE, 2026).cutoffYear === 1946);
t("guard-empty-people", livingGuard([]).paths.length === 0 && livingGuard(undefined).names.length === 0);

const day = (back) => new Date(Date.parse(TODAY + "T00:00:00Z") - back * 864e5).toISOString().slice(0, 10);
const row = (back, x) => ({ src: "Antenati: Testville, Births 1850", what: "read", searchedOn: day(back), outcome: "found", ...x });
const searched = [
  row(1, { src: "A: one", what: "found", for: [["/people/zeta-quillon-1975/", "Zeta Quillon"], ["/people/dara-pell-1850/", "Dara Pell"]] }),
  row(2, { src: "A: two", what: "found", for: [["/people/orrin-vale-1971/", "Orrin Vale"], ["/people/wick-ember-1812/", "Wick Ember"]] }),
  row(3, { src: "A: three", what: "saw Orrin Vale at the register" }),
  row(4, { src: "A: four", what: "found", for: [["/people/somebody-else/", "Zeta Quillon (Marlowe)"]] }),
];
const corrections = [
  { when: day(1), what: "a correction", was: "x", wasChip: "the tree says 1850", nowChip: "the register says 1851" },
  { when: day(2), what: "second", wasChip: "Zeta Quillon", nowChip: "the register says Zita" },
  { when: day(3), what: "third", wasChip: "born 1990", nowChip: "born 1991" },
];
const fields = { when: ["searchedOn"] };
const feedOf = (p) => atomFeed(feedEntries(p, { guard: p.guard, at: (e) => "https://x.test/whats-new/#d" + e.iso }), { site: "https://x.test/", title: "T", self: "https://x.test/whats-new.atom", page: "https://x.test/whats-new/" });
const LIVING_BITS = /zeta|quillon|zita|orrin|vale|zeta-quillon-1975|orrin-vale-1971/i;

const withG = buildPulse({ searched, corrections, today: TODAY, fields, living: g });
const strip = peopleOf(withG.entries, withG.guard);
const xml = feedOf(withG);
t("strip-no-living", !LIVING_BITS.test(JSON.stringify(strip)));
t("strip-keeps-the-dead", strip.map((x) => x[0]).join() === "/people/dara-pell-1850/,/people/wick-ember-1812/");
t("rows-no-living-people", !LIVING_BITS.test(JSON.stringify(withG.entries.flatMap((e) => (e.people ? e.people.list : [])))));
t("feed-no-living", !LIVING_BITS.test(xml));
t("feed-has-the-work", /A: one/.test(xml) && /A: two/.test(xml) && /A: four/.test(xml));
t("chips-both-or-neither", (() => {
  const c = withG.entries.filter((e) => e.kind === "corrected");
  const by = (h) => c.find((e) => e.head === h);
  return by("a correction").wasChip === "the tree says 1850" && by("second").wasChip === "" && by("second").nowChip === "" && by("third").wasChip === "" && by("third").nowChip === "";
})());

/* the same rows with NO guard show the living person: so this test cannot pass if the guard is dropped */
const bare = buildPulse({ searched, corrections, today: TODAY, fields });
t("fixture-would-leak-without-the-guard", LIVING_BITS.test(JSON.stringify(peopleOf(bare.entries, bare.guard))) && LIVING_BITS.test(feedOf(bare)));

/* ---- 2. the real data ---- */
const data = (f) => JSON.parse(fs.readFileSync(path.join(here, "..", "src", "data", f), "utf8"));
const people = data("people.json");
const real = livingGuard(people);
const livingSlugs = people.filter((p) => p.living === true).map((p) => p.slug);
t("real-guard-holds-every-living-slug", livingSlugs.length > 0 && livingSlugs.every((s) => real.slugs.includes(s) && real.paths.includes(`/people/${s}/`)));
t("real-guard-no-dead-slug", real.slugs.length === livingSlugs.length);
const rp = buildPulse({ searched: data("searched.json"), corrections: data("corrections.json"), today: TODAY, fields, living: real });
const rstrip = peopleOf(rp.entries, rp.guard);
const bad = (p) => livingSlugs.some((s) => p.includes(`/people/${s}/`));
t("real-strip-no-living-page", !rstrip.some(([h]) => bad(h)));
t("real-rows-no-living-page", !rp.entries.some((e) => e.people && e.people.list.some(([h]) => bad(h))));
const rxml = feedOf(rp);
t("real-feed-no-living-page", !livingSlugs.some((s) => rxml.includes(s)));
t("real-feed-has-entries", /<entry>/.test(rxml));

if (fails.length) { console.error("pulse_living_test: FAILED: " + fails.join(", ")); process.exit(1); }
console.log(`pulse_living_test: ok (made-up fixture + real data: ${livingSlugs.length} living people withheld, ${rstrip.length} people in the real strip, ${(rxml.match(/<entry>/g) || []).length} feed entries)`);
