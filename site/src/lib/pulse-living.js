/* WHO /whats-new/ MUST NOT NAME: the guard handed to buildPulse({ living }) (kit/docs/whats-new.md, "Version 3", items 3 and 4).
   It is built from this archive's OWN published people file at build time and holds no name of its own: a person is withheld when
   people.json marks them `living`, which is the flag tools/build_people.py writes with the kit's one rule (the living-people
   standard, version 2) and the same flag every person page, tree view and check:living gate reads (src/lib/people.js isLiving).
   - paths / slugs: each living person's page, /people/<slug>/.
   - names: each living person's name as the archive writes it, with a bracketed maiden or family name taken off («Name (Maiden)» is
     also withheld as «Name») and a quoted nickname taken off and kept apart, so a free-text row or feed line that says the name is caught.
   - cutoffYear: the kit's living line (this year minus 80, 1946 in 2026), the same derived value the person pages use; a was / now chip that
     carries a year on or after it is dropped. (Falco's corrections carry no chips yet; this is ready for the day they do.)
   Pure: it takes the people array, so site/tools/pulse_living_test.mjs can run it on a made-up fixture. */
import { cutoffYear } from "@daviddef/archive-kit/lib/person.js";

const tidy = (s) => String(s || "").replace(/\s+/g, " ").trim();

export function namesOf(person) {
  const raw = tidy(person && person.name);
  if (!raw) return [];
  const noBrackets = tidy(raw.replace(/\s*\([^)]*\)\s*/g, " "));
  const noNick = tidy(noBrackets.replace(/\s*["“”][^"“”]*["“”]\s*/g, " "));
  return [...new Set([raw, noBrackets, noNick].filter((n) => n.length >= 3))];
}

export function livingGuard(people, todayYear = null) {
  const living = (Array.isArray(people) ? people : []).filter((p) => p && p.living === true && p.slug);
  return {
    paths: living.map((p) => `/people/${p.slug}/`),
    slugs: living.map((p) => p.slug),
    names: [...new Set(living.flatMap(namesOf))],
    cutoffYear: cutoffYear(todayYear),
  };
}
