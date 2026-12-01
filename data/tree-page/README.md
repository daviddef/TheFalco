# Roots & Routes (the tree page)

Ten views of the people this archive holds who have died: hourglass, fan, whole-tree and close-family maps, Atlas map, movements, kinship, place lanes,
eras, lifespans, an Orphans tab, the five animated views (Night sky, Ink ledger, Household, Generations, Where they lived) and a Surnames cloud.
**23 November 2026: the standalone page at `/roots/` was removed** (the Tree Canvas on recordatlas.org replaced it estate-wide) and `/roots/` redirects to `/trees/`.
The viewer is still built and served bare at `/roots/view.html`, because that is the frame behind «Where they lived» on a person's page; `tree.json` is also read
by the Record Atlas Tree Canvas.

| File | What it is | Edit by hand? |
|---|---|---|
| `tree.json` | people, parent links, years, places | no, generated |
| `place_map.json` | each place string with coordinates, country and Record Atlas id | no, generated (see below) |
| `place-additions.json` | place strings decided by hand, each with its reason | yes, with a reason |
| `atlas-data.json` | the Record Atlas slice: outlines, regimes, flags, events, collections | no, generated |
| `roots.html` | the viewer, whole, served bare at `/roots/view.html` for the frames on a person's page | no, generated |
| `tree.report.json` | counts, the adapter's own numbers, and the 21 people whose estimated birth falls after their recorded death | read it |
| `people.ged`, `slugs.json` | intermediates, not committed | no |

## Rebuild

```bash
python3 tools/build-tree-page.py           # rebuild everything and run the page's own checks
python3 tools/build-tree-page.py --check   # exit 1 if the page is older than the data it was built from
```

Needs the Record Atlas checkout (`RECORD_ATLAS`, default `~/Projects/Family Projects/Record Atlas`), read only. The skill's scripts are vendored in
`tools/tree-page/` (the family-tree-page skill, template 1.7.5), so CI and other sessions do not depend on `~/.claude`.

## Full dates in `tree.json` (`bd`, `dd`)

Per person, optional: `bd` = full birth date, `dd` = full death date, each the archive's own `people.json` `b` / `d` string **byte for byte**, which is what the
person page prints. The shapes are this archive's own, not ISO: `22 Feb 1882` (day, month, year), `Mar 19 1950` and `June 7 1878` (month, day, year). The field
is present **only when a day is known and nothing approximates it**: a year, a month and year, `Circa 1850`, `before 5 Mar 1840` and `dead by ...` get none, and neither does a date that is
a christening or a burial (`by` / `dy` and the `bye` / `dya` / `dye` flags carry those). Dead people only: the builder sees only people `who_is_drawable()` lets through (never `living`, never
living-by-inference), tests `living` again, and refuses to write if a living person carries either field. The Atlas Tree Canvas reads them for its research brief.
Added 16 November 2026.

## The people the maps do not draw (`undrawn` in `tree.json`)

Every dead person the archive publishes who the maps skip is listed in `tree.json` `undrawn` as an unplaced card (the Roots page lists them under «Not drawn yet»,
the Atlas Tree Canvas draws them): `id, name, why, sex, given, sur, by, dy, bye, dye, dya, bd, dd, father, mother, spouse, kids, role, page` and `placeholder: true`
where there is no usable name (the card is «Unknown», with its family links). `why`: `year` (no year at all), `other` (a year, but not drawn), `conflict` (a death
before the estimated birth: the 23 carry the death only, the estimate is dropped). A link names only someone the tree carries. **Living and possibly living (David's rulings of 17 November 2026; first the 47 flagged living, then the 12 beside a living person and the 2 born inside the 110-year floor with no death, 61 in all):** `why: "living"`, `living: true`, and ONLY `id, name, sex, given, sur, father, mother, spouse, kids` (no dates, place, role, page link or count; the builder asserts it and refuses to write them unless `/roots/` and `/roots/view.html` are noindex). Nobody possibly living is left out of `undrawn`. Added 17 November 2026.

## What is and is not on the page

- **No living person is drawn on the maps** (but see `undrawn`: the 47 flagged living are carried there as name-and-family-only cards, and both Roots pages are noindex). The people are `site/src/data/people.json`, less everyone it flags `living` (47), anyone `data/living-by-inference.json` lists, an
  undated person beside a living one, and a person with no name. The converter adds its floor: nobody with no death recorded and a birth year (estimated
  ones included) after 1916. The page's own check fails the build on a living person's name.
- **Not drawn, and why** (of 1,097 in people.json, 708 are drawn): 47 living; 13 held back by this adapter; 300 with no birth year, recorded or estimable
  from a relative, or born after 1916 with no death recorded; 8 with no place; 21 whose estimated birth falls after their recorded death (listed in
  `tree.report.json`, `conflicts`).
- **Colour is the surname family**, from the Record Atlas catalogue (`data/surname-families.json`, read only) where it has the name, and the surname itself
  where it does not. This archive keeps no list of spellings.
- **Sex is stated, never guessed.** people.json has no sex field. The page takes one only where the archive's own data states or entails it: a household
  role such as father, mother, husband or wife (315 people) or the register's own words such as "son of" (10). Everyone else (712 of the 1,037 offered to the
  converter; 521 of the 708 drawn) is `u`, unknown: the fan leaves the slot open and Kinship says "parent", "child", "sibling" and not "father" or "uncle".
  Sex is no longer inferred from the ending of a given name. A sex field in people.json would replace all of this.
- **Places are never guessed.** 181 place strings come from `data/era-ground.tsv` (the town decided for each string as printed, point from
  `data/era-towns.tsv`, country from the Atlas's `geo.country_of`); 3 from `place-additions.json` (Benevento, with the reason). Nothing is taken from the Atlas
  by name alone: `Italy` and `Italia` (a country), a ship or a journey, and two New York strings stay unresolved. A person with no recorded birth place is drawn
  at a relative's (284 people) and marked, in their panel and on the maps, as `place taken from a relative`.
- **A year that is not an exact record is marked.** "c. 1809" (`bye`) is a birth estimated from a parent, child or spouse, an approximate date, or a year
  that rests on a christening; five dates in `people.json` that are not birth days are listed by hand, with their reasons, in `NOT_A_BIRTH_DATE` in the builder.
  `dya` is an approximate death year or one from a burial. "1809–?" (`dye`) is a death year not recorded, which includes a limit in the register
  ("before 1825", "dead by 1878"). An estimated move year is `mye`.
- **A place of death is drawn only where the record names one** (1 December 2026, template 1.7.5). It comes from the family tree's own `dp` in `people.json`
  (unverified, like the rest of the tree), or from a death entry whose quoted words say where the person died (`SAYS_WHERE` in the builder). The town of a
  residence, a burial entry, an index row or a "PROBABLY" attribution is not a place of death. With none, `dp` is null and `dpu` is set: the birth place is
  never drawn in its stead. `dpt` holds the words of a recorded place the map cannot show. `tree.report.json` counts the event places not taken
  (`event_place_not_taken_as_place_of_death`); quoting the act's words in the person's evidence is what restores one.
- **A parent link read in a register is drawn solid; one that only the family tree gives is drawn dashed.** A retracted parentage (`superseded`) and a
  duplicate the archive keeps apart on purpose (`sameAs`) are not drawn.
- **Not in the Record Atlas yet** (grey pins): Capua, Frosinone, Galluccio, Nola, and Napoli (the Atlas has Naples without the Italian name).
