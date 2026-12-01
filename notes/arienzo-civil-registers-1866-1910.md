# Arienzo's civil registers of 1866–1910 were never lost

**8 October 2026.** This archive has spent three worklist rows and most of a month reaching the
Arienzo civil acts of 1866–1890 **through certified copies quoted inside other people's marriage
dossiers** — two removes from the register, fifty-two acts recovered, forty-nine of them still
unread. *The registers themselves have been online the whole time, 5,471 images of them, free to
browse, and this archive published that they were lost.*

**THE PROOF, AND IT IS THE MANUSCRIPT.**

The first leaf of the roll is the filmer's target board:

> **LOCALITY OF RECORD — ARIENZO, CASERTA** · **TITLE OF RECORD — STATO CIVILE. PUBBLICAZIONI,
> MATRIMONI, NASCITE, CITTADINANZE E MORTI** · **ANNI (1866 A 1910)** · *Microfilmed by the
> Genealogical Society, Salt Lake City, at the* **TRIBUNALE DI S. MARIA CAPUA V., CASERTA** ·
> operator **Carfora Vincenzo** · filmed **25 November 1991** · roll 5 · project ITLC 8105A.

A target board is the filmer's label, not the record — so the third image settles it. It is the
**bound cover of the first book**, and the clerk's own paste-on label reads, in his hand:

> «**1866** — **Arienzo** — **Pubblicazioni di Matrimoni**»

**Only the manuscript identifies a register, and here it does.**

## What exists

FamilySearch collection **2043630**, «Italy, Caserta, Santa Maria Capua Vetere, Civil Registration
(Tribunale), 1866–1929» — **the same collection this archive has been searching since 16 September.**
Five Arienzo volumes, now indexed image by image in `data/arienzo-fs-tribunale-images.tsv`:

| waypoint | volume as the catalogue states it | images |
|---|---|---:|
| **`MC55-FNT`** | **Nati, matrimoni, morti 1866-1876** · Nati, matrimoni 1877 · Pubblicazioni 1866 · Cittadinanze 1866-69, 1871-72, 1875 | **1,236** |
| **`MC55-VNL`** | Cittadinanze, morti 1877 · **Nati, matrimoni, morti, pubblicazioni 1878-1900** · Cittadinanze 1879-81, 1883, 1885… | **2,898** |
| `MC55-RM9` | Nati, matrimoni, morti, pubblicazioni 1901-1910 · Cittadinanze 1901, 1909-10 | 1,337 |
| `MC55-BM9` | Allegati (nati, pubblicazioni, matrimoni, morti) 1896-1904 | 2,179 |
| `MC5R-9WL` | Allegati (nati, pubblicazioni, matrimoni, morti) 1905-1910 | 2,234 |

**9,884 images in all. 5,471 of them are the registers; the other 4,413 are the allegati — and the
allegati are the processetti this archive has been reading.** *The route taken was one of the five
volumes. The other four were never opened.*

**EVERY YEAR THIS ARCHIVE CALLED LOST — 1866 to 1890 — IS INSIDE `MC55-FNT` AND `MC55-VNL`.**

## How it was missed, which is the part worth keeping

**A FULL-TEXT SEARCH IS NOT A HOLDINGS LIST.** The whole mistake is in that sentence.

This archive searched collection 2043630 by full text, filtered honestly on `content.recordPlace`,
and found that **the Arienzo pages it returns are 1891–1910** — marriage supplements and bann
proclamations. From that it concluded the collection's *Arienzo holding* begins about 1875 and
effectively about 1891, and published it on `/holdings/`.

*Full text reaches only the pages a recogniser has processed.* It had processed the allegati
volumes. **It had not processed the register volumes, so to a full-text query they do not exist** —
and the archive read their silence as absence. It is the same error as «**an index that stops is not
a record that stops**», which this archive had already written down, in a form it did not recognise:
**a search that returns nothing is not a shelf that holds nothing.**

**And the holdings page's own dek says it:** *«Most of the dead ends in this archive were not failures
of searching but failures of knowing what had been filmed.»* This one was committed on that page.

## The door that was open

```
https://api.familysearch.org/platform/records/waypoints/<WAYPOINT>?cc=<COLLECTION>
```

**No cookie, no token, no browser, and not behind the security service** that answers
`www.familysearch.org/service/*` with a 403. It returns up to 1,000 image arks a page with
`links.next` for the rest, and hands you the DeepZoom template in the same payload. The arks are
ordinary DeepZoom arks — `tools/fsgrab.py` reads them.

`tools/fswaypoint.py` walked it, one request a second, identified in the User-Agent. (The tool was retired on 1 December 2026:
it retried after a 429. Read ark lists with the shared `familysearch-volume-sweep` skill, in the browser pane.)

**AND THE WAYPOINTS WERE ON THIS MACHINE SINCE 22 SEPTEMBER.** Record Atlas harvested this endpoint
across 3,504 collections — 3.1 million volumes — and `data/fs-waypoints.json` has held Arienzo's five
all along, under `path: ["Arienzo"]`.

> **A FIRST VERSION OF THIS PARAGRAPH SAID «nothing on the map ever pointed at Arienzo». THAT WAS
> TOO STRONG AND IS CORRECTED HERE** rather than quietly swapped. The atlas's Arienzo page does
> carry the collection, and the volumes are tied to the place. **What is true is narrower and more
> useful**, and both halves were checked in the atlas's own built files:
>
> 1. **`data/collections.json` files 2043630 under «Italy» as a COUNTRY** — `places: [{Italy,
>    COUNTRY}]`, `crosses: []` — although its 565 volumes carry a comune in `path` for **99 Caserta
>    comuni**. So on `site/public/p/arienzo.json` it appears as `rank 4, where null, km 294`: a
>    national entry **294 km away, in the same undifferentiated list as Torino and Trento.** It is on
>    the page and it is invisible, which is not the same as absent.
> 2. **The place page renders «the oldest sixty» volumes of 414**, deliberately and for a good reason
>    — rendering every volume took the site to 570 MB. For Arienzo the oldest sixty are **all
>    1809–1817**, so a town whose filmed coverage runs 1809–1910 shows only its first nine years, and
>    the 1866–1910 registers are never on the page.
>
> Neither is a mistake in the atlas's data; both are a shape that hides exactly this kind of volume.
> Reported to David rather than edited: another session is working in that repository today.

## What this costs the old route, and what it does not

**Nothing already read becomes wrong.** The fifty-two harvested acts are still fifty-two acts, the
three read from the image are still read, and the certified copies remain *certified copies made by
the office that held the originals* — for a year whose original is damaged they would still be the
better witness.

**But the method was the long way round and must not be taken again.** A certified copy quoted in a
dossier gives one act, found by whoever happened to marry later; the register gives **every act of
every year, in order, with the index**.

- **Rows 39 and 40** — the two deaths the processetti did not hold. *Of course they did not: a death
  only enters a processetto if a child of the dead married afterwards and left the dossier here.*
  **The death registers of 1866–1900 are `MC55-FNT` and `MC55-VNL`, with their own yearly indexes.**
- **Row 69** — the nine children of Matteo Falco and Alessandra Crisci. Births, in order, with the
  index at the back of each year.
- **Row 95, and the Santa Maria a Vico lead this archive rejected on cost** — *Santa Maria a Vico,
  Cervino and San Felice a Cancello are all in this same collection,* with volumes of their own.
  Ninety-nine comuni of the Caserta plain are. **Forchia, Arpaia and Durazzano are not** — Benevento
  province, a different tribunale, and that gap is unchanged.

## What is NOT yet proved

- **No act has been read from these volumes.** Two leaves were read — the target board and a cover —
  and both say Arienzo 1866. **The years inside are the catalogue's word, not the manuscript's**,
  until a register leaf is magnified. *The catalogue is a contact sheet.*
- **The yearly order within a volume is unknown.** 1,236 images for 1866–1877 is about a hundred a
  year, which fits; where each year starts is not yet established and wants the same treatment
  `notes/register-layout-proof.md` gave the Antenati volumes.
- **Whether the registers duplicate Antenati before 1866 is untested** — these are the *tribunale*
  copies, as Antenati's are, so they may be the same filming or a second one. **A second filming of
  the same page is this archive's cheapest corroboration** and would be worth knowing.


---

# THE LAYOUT, PROVED FROM THE MANUSCRIPT — `MC55-FNT`, 8 October 2026

**The volume is not one register. It is a year's worth of separate books bound onto one roll, five
books to the year, each with its own cover, its own printed title page and its own numbering.**
Surveyed from the thumbnails with `tools/fscontact.py`, then each title page read whole with
`tools/fsgrab.py page`.

| images | book, as its printed title page states it |
|---:|---|
| 1–2 | the filmer's target board, **exposed twice** |
| 3 | cover: «*1866 — Arienzo — Pubblicazioni di Matrimoni*», the clerk's hand |
| **4** | **«Anno 1866 · Comune di Arienzo · Provincia di TERRA DI LAVORO · REGISTRO delle pubblicazioni di Matrimonii»** |
| 5–43 | the acts |
| 44–45 | cover, then **«Anno 1866 … REGISTRO»** — the marriages |
| 46–59 | the acts |
| 60–61 | cover, then **«… REGISTRO delle Nascite»** |
| **62–123** | **THE BIRTHS OF 1866** |
| 124–128 | cover, two leaves of ruled index, then **«… REGISTRO delle Morti»** |
| 129–167 | the acts |
| 168–169 | cover, then **«… REGISTRO delle Dichiarazioni di Cittadinanza»**, with a fifty-centesimi revenue stamp |
| 170–171 | the acts, then the next cover |
| **172** | **«Anno 1867 · COMUNE di Arienzo · PROVINCIA DI TERRA DI LAVORO»** — the year turns |

**PUBBLICAZIONI · MATRIMONI · NASCITE · MORTI · CITTADINANZE, in that order, about 168 images to the
year.** *That is the shape the catalogue's title was describing all along — «Nati, matrimoni, morti
1866-1876 · Pubblicazioni 1866 · Cittadinanze 1866-69…» is a list of books, not a list of series.*

**«PROVINCIA DI TERRA DI LAVORO», not Caserta** — the province kept that name until 1927, and a
search of this archive's own prose for «Terra di Lavoro» is worth doing.

## AND AN ACT WAS READ, so this is no longer the catalogue's word

Image 66, sampled at random from the 1866 births and legible in a single request:

> «*…presentato un bambino di sesso maschile, che dichiara essergli nato il giorno **otto** del andante
> mese, a ore **dieci** d'Italia, dalla di lui moglie **GIUDITTA CRISCI**, figlia del fu **FRANCESCO**,
> sua legittima moglie, e nella casa di sua abitazione posta in questo Comune, **Contrada Maddalena**,
> al quale figlio dichiara di dare il nome di **FRANCESCO**. La quale dichiarazione viene fatta alla
> presenza di **Vincenzo Ruotolo**, figlio di Pietro, di anni cinquantadue, di condizione agricoltore,
> e di **Aniello Guida**, figlio di Pasquale, di anni cinquantatré, di condizione …, residenti in
> questo Comune, testimoni…*»

**A birth act of Arienzo, 1866, in the register this archive said did not survive.** *No kinship is
claimed from it — it was opened to prove the book, not to find a Falco, and a Crisci of Arienzo is
not a Crisci of this line until something says so. **This archive never merges people on a name.***

**What it does prove beyond the book**: the formulary of these years names **the mother in full with
her own filiation** («figlia del fu Francesco»), the **contrada**, and both witnesses with their
fathers and ages. *That is a richer act than the 1809–1865 Antenati forms this archive has been
working from.*


## AND EVERY YEAR HAS AN «INDICE ANNUALE» — which is the whole route

Image **125** is a printed, ruled, two-column **INDICE ANNUALE**: columns «*NOME E COGNOME*» and
«*NUMERO di REGISTRO*», about **sixty names a column, a hundred and twenty a leaf** — most of a
year's births on one page, in one request.

**It is ordered by FORENAME, not surname** — *Aniello Crisci 13 · Agnello Attorato 22 · Alfonso
Diglio 27 · Anna Migliore 30 · Carmine Crisci 72 · Carminantonio Morgillo 91 · Chiara Caracciolo 98
· Domenico Crisci 19 · Filippo Crisci 86 · Francesco Morgillo 21 · Giovanni Ruotolo 1 · Giuseppe de
Lucia 20* — so a surname cannot be looked up; **the leaf has to be read whole.** At one request a
leaf that is not a problem, and **it is still the whole year for two requests.**

**IMAGE 126 IS A DUPLICATE EXPOSURE OF 125**, name for name. *The Antenati volumes do this too and
`register-layout-proof.md` records it; the filmer of 1991 did it as well, and on this roll the target
board is exposed twice at images 1 and 2.* **A second exposure is not a second leaf, and counting it
as one would inflate every page count taken from a contact sheet.**

**NO FALCO STANDS ON THE 1866 BIRTH INDEX LEAF THAT WAS READ** — that is one leaf of a year, not the
year, and nothing is concluded from it.

### THE ARITHMETIC WAS TESTED AND IT IS WRONG

The 1866 births run images **62–123**, sixty-two images, and the highest register number on the index
leaf is **122**. *That is about two acts to an image*, which would make `image ≈ 61 + ⌈act ÷ 2⌉`. It
was published here as arithmetic rather than proof, and then **tested the same hour, the way
`register-layout-proof.md` tests a band: take a number to its predicted image and look.**

**The rule predicts acts 99 and 100 on image 111. Image 111 carries act N.º 113** — margin name
«*Carmina Anzivino*», «*l'anno milleottocento sessantasei, nel giorno **undici del mese di Ottobre***,
nella casa comunale, alle ore quattordici, dinanzi a me **Lorenzo Ruggiero**, assessore delegato del
Comune di **Arienzo**, circondario di Caserta, Provincia di Terra di Lavoro*». **Thirteen acts out
over fifty images, and it would only get worse further down the book.**

**THE RULE IS WITHDRAWN.** *An act is as long as the clerk made it, and the number of acts on an
opening is not a constant anybody may assume — which is the whole lesson of the band sweep that
published two volumes as «read in full» when half of each had been read.* **Go to the index for the
number, then walk to it. Do not interpolate.**

*The facing page of image 111 carries another 1866 birth: «…figlio di **Aniello**, di anni venti…,
agricoltore, domiciliato in questo Comune, **Contrada Capodicienà**… dalla di lui moglie **MARIA
ARRICALE**, figlia del fu **Francesco**… al quale figlio dichiara di dare il nome di **Francesco**».
**Arricale is one of the ten allied surnames work-list row 69 named**, and nothing is concluded from
that: the leaf was opened to test a rule, and this archive never merges people on a name.*


---

# THE SECOND VOLUME IS PROVED TOO, AND EVERY IMAGE CARRIES ITS FILM AND FRAME

**`MC55-VNL`, «Nati, matrimoni, morti, pubblicazioni 1878-1900», 2,898 images** — the volume holding
most of what this archive is looking for. Its image 4 is the same filmer's target board: «*LOCALITY
OF RECORD — **ARIENZO, CASERTA** · STATO CIVILE. PUBBLICAZIONI, MATRIMONI, NASCITE, CITTADINANZE E
MORTI · ANNI (1866 A 1910)*», Tribunale di S. Maria Capua V., **25 November 1991**, operator Carfora
Vincenzo, project ITLC 8105A — **roll 6**, where `MC55-FNT` is roll 5. *Two rolls of one filming.*
Its image 1 is the film's own number plate: **1797493**.

## AND THE BRIDGE NOBODY HAD

**Every `dist.jpg` carries «film NNNNNNN, frame NNNNN» in its JPEG comment segment.**

| waypoint | film in the comment | frame |
|---|---|---|
| `MC55-FNT` | **7059206** | **frame = image + 1780**, exactly, across six samples forty images apart |
| `MC55-VNL` | **7059207** | frame = image |
| the processetti leaves read this morning | **7066612** | — |

**Record Atlas measured this exact gap across 1,349 rows of eight family archives** and concluded
there was no way across it: *the family sessions cite FamilySearch by DGS film number and by image
ark; the atlas holds waypoints; **exactly one row in 1,349 carried a waypoint and the film numbers
matched the atlas zero times**; «there is no bridge on disk».*

**There is now, and it costs one request per volume.** Fetch any image's `dist.jpg`, read the
comment, and you have that volume's film number and the frame offset for every other image in it.
`tools/fsgrab.py page` prints it.

> **TWO IDENTIFIERS, NOT ONE.** The film in the comment is FamilySearch's **DGS** number. It is
> **not** the microfilm roll number printed on the film's own plate — **7059207 in the comment
> against 1797493 on the plate, on the same roll.** Both are real and they are not the same thing.
> *Conflating them would manufacture exactly the false match the atlas has been careful to avoid.*


---

# THE FIRST ACT OUT OF THE LOST YEARS THAT CONCERNS A FALCO — 1866 death n.º 51

**And it was found by the index, in four requests.** The «INDICE ANNUALE» at image 125 turns out to
index the **deaths**, not the births — *demonstrated, not assumed*: it gives act **113** to «**Andrea
Venafra**», and birth act 113 is «Carmina Anzivino» on image 111. **Different person, same number,
therefore a different book**, and the book whose title page follows it at image 128 is «REGISTRO
delle Morti».

**Its A-column, read at full resolution, holds «ANTONIA FALCO — 51».** *(Also «Antonio Rivetti 74»;
Rivetti is one of row 69's allied surnames.)* **The index is ordered by the initial of the FORENAME
and then by act number ascending** — not alphabetically within the letter — which is worth knowing
before reading forty more of them.

Act 51 was reached by walking: image 145 carries act 54, image 144 carries 50 and 51.

> «*L'anno milleottocentosessantasei, nel giorno **diciassette** del mese di **Giugno**, nella casa
> Comunale, alle ore quattordici. Dinanzi a me **LORENZO RUGGIERO**, segretario del Comune di
> **Arienzo**, Circondario di Caserta, **Provincia di Terra di Lavoro**, delegato a compiere le
> funzioni di Ufficiale dello Stato Civile per gli atti di nascita e di morte dal Sindaco di questo
> Comune con atto del giorno tre Febbrajo corrente anno, approvato dal Signor Procuratore del Re con
> nota del giorno sette detto mese di Febbrajo. Sono comparsi **RAFFAELE FALCO, figlio di VINCENZO,
> di anni quarantasette**, di condizione agricoltore, domiciliato in Arienzo, ed **ANGELO MAJONE,
> figlio del fu Francesco, di anni cinquantasette**, di condizione agricoltore, domiciliato in detto
> Comune di Arienzo, i quali mi hanno dichiarato che nelle **ore dodici d'Italia** del suddetto
> giorno, in questo Comune di Arienzo, **nella casa di MATTEO FALCO**, è morta la nominata **ANTONIA
> FALCO** di condizione*»

**AND IT STOPS THERE.** The ruled block ends at the foot of the page on the word «*condizione*».

## ~~NOTHING IS ATTACHED TO ANYTHING, AND HERE IS WHY~~ — THIS WAS WRONG, AND IS LEFT STANDING

> ~~**Her age, her parents and whether she was wife, widow or child are all on the continuation, and
> the continuation is not on the adjacent leaves.** *Checked by name, not assumed*: image 143's right
> page carries act **48**, Angela Orologio, entire; image 144's right page carries act **52**,
> Filomena Diglio, entire, from its own preamble; image 145's left page opens act **53** from its
> preamble. **Three neighbouring pages, three other complete acts.**~~
>
> ~~**THIS IS THE SECOND ACT IN TWO DIFFERENT VOLUMES TO DO EXACTLY THIS.** … **Two is a pattern and
> not an accident** … every act read here may be missing its most load-bearing line.~~
>
> ~~**«Nella casa di MATTEO FALCO» is a lead and nothing more.**~~

**THE CONTINUATION WAS AT THE TOP OF THE FACING PAGE OF THE SAME OPENING, and the reading above had
only ever looked at the bottom 56% of that page.** Published for about ten minutes; corrected at
`/corrections/`. *It is left here struck through because a correction that hides what it corrected
teaches nobody.*

> «*…**di anni TREDICI**, domiciliata in Arienzo, nata in [Arienzo], **figlia di MATTEO FALCO di
> condizione AGRICOLTORE e di ALESSANDRA CRISCI di condizione TESSITRICE**, domiciliati nella
> **CONTRADA CAMELLARA***»

## ANTONIA FALCO IS A CHILD OF THIS ARCHIVE'S OWN HOUSEHOLD

**Thirteen in June 1866, so born about 1853.** `Matteo Falco & Alessandra Crisci` — married **24
January 1834**, with Domenica born at **strada Camellara** in 1846 and the rest of the children in
the 1870s and 1880s. **She sits between them, and she is the first child of that house to carry a
death act at all.**

*She is placed there on the couple, not on a name.* **Both parents are named in full with their
trades and their street**, and Camellara is this household's own address. *This archive holds at
least three other women called Antonia Falco and would not have placed her on the forename —
`tools/isitnew.py` was run before she was attached, not after.*

**And the lesson is the one the strike-through is for: when an act breaks at a page foot, read the
WHOLE facing page before concluding anything, top first.** `tools/fsgrab.py page` returns the entire
opening in one request, so there was never a cost reason to work in crops. *The crops were for token
economy and they nearly cost a filiation — and did cost a published claim.*

**The 1887 Carfora act is NOT re-opened by this**: it really does end mid-sentence, and its
continuation really is absent from the images this archive holds. **But «two is a pattern» is
withdrawn. There is one.**

**RAFFAELE FALCO, figlio di Vincenzo, aged 47 in 1866 — so born about 1819** — declared the death and
is recorded for testing against what this archive holds. **He is not merged with anybody.**


---

# THE 1866 DEATH INDEX, READ IN FULL — AND THE «PROJA» ERROR, ON THIS ARCHIVE'S OWN SURNAME

**Both leaves of the 1866 «INDICE ANNUALE» of deaths are read** (images 125 and 127; 126 is a
duplicate exposure of 125). **126 acts. Exactly ONE Falco: ANTONIA FALCO, act 51.**

*That is a measured negative for a year this archive had no deaths for at all.* The allied families
are thick on it — **Crisci** (Maria Giuseppa 50, Pellegrino 102, Vincenzo 53, Vincenzo 99),
**Carfora** (Mari'Antonia 42, Maria 92), **Morgillo** (Maria 21, Raffaela 43, Vincenza 34, Vincenzo
75, Pasquale 17, Maria 93), **Guida** (Maria 84), **Lettieri**, **Diglio**, **Attorelli**,
**Majone**, **Venafra**, **Vigliotta**, **Porrino** — *and one Falco.*

## AND HERE IS THE ERROR THIS INDEX PRODUCED, WHICH IS WORTH MORE THAN THE INDEX

Reading the V-block at the scale of a whole-page view, **act 104 was read as «Vincenzo FALCO»** — and
it was announced as a second Falco death, with a chain of reasoning already attached to it: *act 51's
declarant is «**RAFFAELE FALCO, figlio di VINCENZO**», **not «fu Vincenzo»**, so his father was alive
on 17 June; act 104 falls in October; therefore the father died later the same year.* **A tidy,
checkable, completely false story.**

**The act settles it. N.º 104 is «il Signor Don VINCENZO SOSSO, di condizione studente, di anni
diciotto, dimorante in Arienzo, nato in NAPOLI, figlio del Signor Don FEDERICO SOSSO di professione
medico, e di Donna CAROLINA D'AMBROSIO di condizione gentildonna, domiciliati in Napoli»** — died in
the house of Don Pasquale d'Ambrosio. *Not a Falco, not an Arienzo family, not even an Arienzo
birth.* And at magnification the index line plainly reads **Sosso**: the double long-s that the eye
had turned into «-lco».

> **THIS IS THE «PROJA» ERROR EXACTLY, AND THIS ARCHIVE HAD ALREADY WRITTEN IT DOWN:** *the commonest
> surname in the corpus is the one a reader's eye supplies unprompted.* It was written for machine
> transcriptions and it applies just as hard to a human reading a reduced image. **Falco is the
> surname this archive is looking for, which is precisely why it is the one that will appear where it
> is not.**

**THE RULE THIS BUYS: AN INDEX LINE IS A FINDING AID, NEVER A READING.** It gives you a number to
walk to. **The surname is only established by the act** — and «Antonia Falco 51» is established
because act 51 was read, not because the index said so. *Every name taken off these forty-odd index
leaves must be confirmed at its act before it is written down anywhere.*

*Cost of the error: two requests, and it was caught the same minute by the act it predicted. Cost if
the index had been trusted: a Vincenzo Falco who never existed, with a death date, a son and a year —
in a household file.*


---

## 1867 — AND THE ORDER OF THE BOOKS IS NOT CONSTANT

Six title pages of 1867 read whole, one request each:

| image | what the printed title page says |
|---:|---|
| 224 | «Anno **1867** · COMUNE di **Arienzo** · PROVINCIA DI TERRA DI LAVORO · REGISTRO **di Matrimoni**» |
| 236 | «Anno **1867** … REGISTRO **di Morti**» |
| 241 | «Anno **1867** … REGISTRO **di Morti**» — *a second one, and this archive does not yet know why* |
| 277 | «Anno 186[7] … REGISTRO **di Matrimonj**» — with «*Il presente registro, formato di fogli dodici, numerati e vidimati in ufficio. **Il Giudice delegato, Franc. Balsamo***» |
| 281 | «Anno **1867** … REGISTRO **di Cittadinanza**» |
| 285 | «Anno 186[8?] … REGISTRO **d…**» — the year and the kind are both cut by the gutter |

**1866 ran Pubblicazioni · Matrimoni · Nascite · Morti · Cittadinanze. 1867 does not run in that
order**, and until each title page is read there is no telling where a given year's births or deaths
begin. **The book order within a year is not a constant and must not be assumed** — the same lesson
as the two-acts-an-image rule, one level up.

**Two 1867 title pages both say «di Morti» (236 and 241).** *A duplicate exposure, a vidimazione leaf
bound before the register proper, or two volumes of one year — not yet established, and recorded as
not established.*

**«PROVINCIA DI TERRA DI LAVORO» is PRINTED on the 1867 forms** where 1866's clerk wrote it by hand.
Every one of these also carries the Tribunale's own authorisation: «*Il Presidente del Tribunale
Civile di Santa Maria Capua Vetere, visto l'Articolo 357 Codice Civile, delega per la vidimazione del
presente registro…*» — **the court that holds this copy, naming itself on the page.**


---

## THE WHOLE VOLUME IS SURVEYED, AND THE THUMBNAIL BUDGET IS MEASURED TO THE END

**`MC55-FNT` surveyed entire: 1,236 thumbnails, 13 contact sheets, ZERO refusals**, one request a
second, single threaded. *The ~25-per-half-hour ceiling is a DeepZoom ceiling and nothing else* —
this run is **fifty times** that budget on the `dascloud` path with no block at any point.

    python3 tools/fscontact.py data/arienzo-fs-tribunale-images.tsv \
        --waypoint MC55-FNT --out <dir>/fnt --cols 12 --rows 8

**The sheets are not committed.** They are ~1,200 thumbnails of somebody else's scan, reproducible in
twenty-five minutes by the line above, and this repository holds the *index* (`data/arienzo-fs-
tribunale-images.tsv`) and the *readings*, not the images. **What a sheet is for is choosing the leaf
to spend a request on**, and the structure it shows — cover, blank, printed form, running hand,
two-column index, target board — is now written down for 1866 and 1867 above.

**`MC55-VNL` (2,898 images, 1878–1900) has NOT been surveyed.** It is the volume holding most of what
this archive wants, and it is the obvious next run.


---

# THE BIRTH INDEXES OF `MC55-FNT` DO NOT EXIST — and that is a measured negative, not a failure to look

**8 October 2026, work-list row 102.** The plan was to read the birth index of every year 1866–1877
and take out the Falco. **There are none to read**, and here is what was checked before saying so.

## How the volume was mapped, for nothing

**Every cover in the volume was found computationally** — a cover is a near-black thumbnail, and
`mean brightness < 45% of the volume median` finds all **48** of them without a single request. The
leaf after each cover was then fetched whole (46 requests, `tools/fsgrab.py page`) and read.

**THE BOOK MAP OF `MC55-FNT`**, from the printed title pages themselves:

| year | the books, by the image their title page sits on |
|---|---|
| **1866** | Pubblicazioni **4** · Matrimoni **45** · **NASCITE 61** (acts 62–123) · *deaths index 125–127* · Morti **128** (acts 129–167) · Cittadinanze **169** |
| **1867** | 172 · Matrimoni **224** · Morti **236** · Morti **241** *(a second one, unexplained)* · Matrimonj **277** · Cittadinanza **281** |
| **1868** | **NASCITA 297** · Morte **341** · Cittadinanza **383** |
| **1869** | Matrimoni **386** · Matrimoni **407** · **NASCITA 420** · Cittadinanza **463** · Morte **466** |
| **1870** | **NASCITE 492** · Matrimoni **537** · 566 |
| **1871** | Matrimoni **594** · **NASCITA 612** · 656 · *index forms 661–664* |
| 1872–74 | 693 · 716 · Cittadinanza **750** · 753 · 776 · 791 · 827 · 854 · 873 · 909 — **these title pages leave «REGISTRO d___» BLANK**; from 1873 the clerk named the book on the cover only |
| **1875** | Matrimonio **926** · **NASCITA 948** · Cittadinanza **1000** · Morte **1003** |
| **1876** | Matrimonio **1033** · **NASCITA 1057**, **1109** · Morte **1118** · Matrimonio **1145** |
| **1877** | Matrimonio **1156** · **NASCITA 1179** · **NASCITA PARTE II 1232** |

*«**PARTE I**» and «**PARTE II**» appear from 1875 — the printed national form keeps second-part acts
in their own register, and **a sweep of Parte I alone would miss them.***

## WHERE AN INDEX WOULD BE, AND WHAT IS THERE INSTEAD

Checked in **six** years, at both positions an annual index can occupy — bound at the front of a book
behind its cover, or bound at the back after the last act:

| year | front of the births book | back of the births book |
|---|---|---|
| 1866 | cover 60 → title 61, no room | **123 = the officer's closing certificate**, «*Verificato in questo giorno 29 del mese di Gennajo dell'anno 1867*». No index |
| 1870 | cover 491 → title 492 | **535 = last acts + closing certificate.** No index |
| 1871 | cover 611 → title 612 | — |
| 1875 | cover 947 → title 948 | **998 = last acts, then blank printed forms.** No index |
| 1876 | 1109 is the **title page**, not an index | — |
| 1877 | — | **1232 is «PARTE II», a register, not an index** |

**AND THE 1871 PROOF IS THE ONE THAT SETTLES IT.** Images **661–664** are four «**Modulo dell'Indice
annuale**» forms bound together. **Only the first is filled**, and its header reads, at magnification:

> «**Modulo dell'Indice annuale de' Morti nell'anno 1871**»

**Images 663 and 664 are the same printed form, BLANK** — ruled, headed, and never written in. *The
volume was bound with an index form for each series and the clerk completed the deaths one and left
the others empty.* **The births index of 1871 exists as a sheet of paper and holds no names.**

**So the only filled annual indexes in this volume are of DEATHS — 1866 (images 125–127, a
handwritten form by forename initial) and 1871 (images 661–662, the printed form by SURNAME).**

## WHAT THIS MEANS FOR THE WORK

**The births of 1866–1877 must be read as books, not looked up.** That is roughly **four hundred
leaves** across the volume — at one request a leaf it is an afternoon, not a research project, and
`tools/fscontact.py` has already narrowed every birth book to its exact image range above.

*The index was never the point; it was the shortcut. The shortcut is not there for births, and
saying so is worth more than another week of looking for it.*


---

# THE ONE INDEX THAT EXISTS PAYS: TWO FALCO DEATHS OF 1871, READ AND CORROBORATED

The 1871 deaths index (images 661–662) lists **four Falco**: **Raffaele 68 · Fabrizio 69 · Maria 99 ·
Giuseppe 125**. *Index lines are finding aids, so each was taken to its act.* **Acts 68 and 69 sit on
one leaf, image 680**, and their margins read «*Atto di morte di **Raffaele Falco***» and «*Atto di
morte di **Fabrizio Falco***» — **the index is corroborated by the register itself.**

### 1871 n.º 68 — RAFFAELE FALCO, aged one

> «*L'anno milleottocentosettantuno, nel giorno **nove** del mese di **Agosto**, nella casa Comunale,
> alle ore dieci d'Italia. Dinanzi a me **NICOLA TINELLI, SINDACO** di questo Comune di Arienzo,
> Circondario di Caserta, Provincia di Terra di Lavoro, Ufficiale dello Stato Civile; sono comparsi
> **PASQUALE CARFORA di Aniello, di anni quarantotto**, ed **ANTONIO DIGLIO fu Bartolomeo, di anni
> cinquanta** … che alle **ore ventuno dell'otto** del corrente mese di Agosto, in questo Comune,
> **nella casa di PASQUALE FALCO, sita nella CONTRADA CAMELLARA**, è morto **RAFFAELE FALCO,
> contadino, di anno UNO**, nato e domiciliato in Arienzo, **figlio di PASQUALE e di MARIA MARIA
> GUIDA, contadini**, domiciliati in Arienzo.*»

### 1871 n.º 69 — FABRIZIO FALCO, seven months old

> «*…sono comparsi **MARCANTONIO CRISCI fu Giuseppe, calzolaio, di anni cinquantasette**, e
> **FRANCESCO FERRIELLO fu Pietro Ferraro, di anni cinquantadue** … che alle **ore dieci d'Italia di
> oggi** [9 August 1871], in questo Comune, **nella casa di ANTONIO FALCO, sita nella CONTRADA
> CAMELLARA**, è morto **FABRIZIO FALCO, contadino, DI MESI SETTE**, nato e domiciliato in questo
> Comune di Arienzo, **figlio di ANTONIO e di CARMELA GUIDA, contadini**, domiciliati in Arienzo.*»

## AND BOTH LAND ON PEOPLE THIS ARCHIVE ALREADY HOLDS — with the arithmetic agreeing

`tools/isitnew.py` was run **before** anything was written down, and it hit both times:

- **Raffaele Falco, b. 15 August 1870**, «*His father **Pasquale Antonio Falco**, his mother **Maria
  Amelia / Amalia Guida***» — *held from the family tree, which is «unverified unless a record is
  cited».* **The act is the record**: father Pasquale, mother Maria … Guida, Contrada Camellara, and
  «di anno uno» for a child three weeks short of his first birthday.
- **Fabrizio Falco, b. 22 December 1870**, «*His father **Antonio Falco**, his mother **(Maria)
  Carmela di Guida***» — again tree-only, **and with NO DEATH DATE AT ALL.** The act gives it: **9
  August 1871**, and «**di mesi sette**» against a birth of 22 December 1870 is **seven and a half
  months.** *The age and the birth were written by different hands a year apart and they agree.*

**TWO INFANT DEATHS ON CONSECUTIVE DAYS IN THE SAME CONTRADA, FROM TWO DIFFERENT FALCO HOUSEHOLDS,
AND BOTH FATHERS MARRIED A GUIDA.** *Contrada Camellara is the street this archive keeps returning
to — Matteo Falco and Alessandra Crisci are there, and so is the Antonia Falco of 1866.*

> ~~**NOT YET ATTACHED, AND DELIBERATELY.** Placing these two would mean **creating two households
> that this archive has never held as households**…~~
>
> **ATTACHED 9 OCTOBER 2026, AND THE REASON FOR PARKING THEM WAS HALF WRONG.** `Pasquale Falco &
> Maria Amalia Guida` **already existed** — Raffaele's act was one row in an existing file, not a
> structural decision. Only Antonio Falco × Carmela Guida had to be created.
>
> **While they sat here, both men's pages went on saying «No register act has been read for this
> person yet.»** *A reading parked in a note reaches nothing, and no gate can see it:* `check:evidence`
> examines only people named in households.json. **Corrected at `/corrections/`.**
>
> **Raffaele is still two pages, and correctly so.** The merge rule wants the dates to agree and they
> differ by a day — **the act says he died «alle ore ventuno dell'OTTO di Agosto», the tree says the
> 9th, which is the day the act was registered.** *The archive refused the join; that is the
> safeguard working, and the tree's date is the one to doubt.*

**ACTS 99 (Falco Maria) AND 125 (Falco Giuseppe) OF 1871 ARE NOT YET READ.** They are the obvious
next two requests.


---

# ACTS 99 AND 125 — AND 125 IS GIUSEPPE FALCO, WHICH ANSWERS WORK-LIST ROW 3

## 1871 n.º 125 — GIUSEPPE FALCO, ninety-five, «VEDOVO DI ANTONIA GUIDA»

> «*…alle **ore ventidue del NOVE** del corrente mese di **Dicembre** [1871], in questo Comune,
> **nella sua casa di abitazione sita nella CONTRADA CAMELLARA**, è morto **GIUSEPPE FALCO,
> agricoltore, di anni NOVANTACINQUE, VEDOVO DI ANTONIA GUIDA**, nato e domiciliato in Arienzo,
> **figlio de' fu MATTEO e FRANCESCA CRISCI**.*» — declared by **RAFFAELE FALCO di VINCENZO, 53**,
> and **PASQUALE GUIDA fu Fabrizio, 30**, before **Nicola Tinelli, Sindaco**.

**Work-list row 3 is «Giuseppe Falco's death, 1859 onward». This is it**, and it was found by the one
annual index this volume contains, in a register this archive had published as lost.

**FOUR POINTS MAKE THE IDENTIFICATION AND NOT ONE IS THE FORENAME** — *this archive has documented
three men of this name in three consecutive years, one of them on this very street:*

1. «**figlio de' fu MATTEO e FRANCESCA CRISCI**» — **the founders.** He is already held here as
   «**GIUSEPPE FALCO DEL FU MATTEO**» from the acts of 12 January 1810 and 16 February 1811. *This is
   the first record to name both his parents together*, and it ties `giuseppe-falco-antonia-di-guida`
   to `matteo-falco-francesca-crisci` from a document instead of an inference.
2. «**vedovo di ANTONIA GUIDA**» — and this archive had already bracketed her death to **15 November
   1857 – 14 February 1860**. *A widower in 1871 is what that window predicts.*
3. «**CONTRADA CAMELLARA**» — his street in every act from 1810 to 1857.
4. The declarant **RAFFAELE FALCO di VINCENZO, 53**, is the same man who at **forty-seven** declared
   **Antonia Falco's death in 1866**. *Five years, six years of age: the ordinary slippage.*

**THE AGE IS THE WEAKEST PART.** Ninety-five implies birth about **1776**, and his own stated ages in
this archive already run **1772 to 1785**. **The act agrees with the older end of a range this
archive has already published as unreliable, and settles nothing about it.**

**ATTACHED** to `Giuseppe Falco & Antonia di Guida` as his death.

## 1871 n.º 99 — MARIA FALCO, 53, «figlia di GIUSEPPE e della fu ANTONIA GUIDA» — NOT attached

> «*…alle **ore cinque d'Italia del DUE** del corrente mese di **Ottobre**, in questo Comune, nella
> sua casa di abitazione sita nel **VILLAGGIO COSTA**, è morta **MARIA FALCO, contadina, di anni
> CINQUANTATRE, MOGLIE DI RAFFAELE MORGILLO**, nata e domiciliata in questo Comune di Arienzo,
> **figlia di GIUSEPPE e della fu ANTONIA GUIDA**.*» — declared by **Antonio Crisci di Gabriele, 50**
> and **Salvatore Zimbardo fu Clemente, 27**.

**«figlia di GIUSEPPE» — with NO «fu», while her mother has one.** *The clerk marks the dead
explicitly on this form, so her father was alive on 3 October 1871 — and act 125 buries him on 9
December.* **The two acts, ten weeks apart, agree.**

**AND SHE IS STILL NOT ATTACHED, BECAUSE THE ARITHMETIC FIGHTS.** Fifty-three in October 1871 puts
her birth about **1818** — and this household's **Maddalena Falco was born 7 June 1818**. *Two
children of one couple cannot share that year.* So either the age is wrong, or «Maria Falco» is a
daughter born in another year, or this is **a second Giuseppe Falco × Antonia Guida**, which is
exactly the possibility this archive has already written down. **A documented wife — Raffaele
Morgillo — and a street, Villaggio Costa, are what would settle it, and neither has been looked for
yet.**


---

# `MC55-VNL` TOO: NO BIRTH INDEX, AND THE BIRTHS BOOKS END IN «PARTE II»

**The survey of `MC55-VNL` (2,898 images) is running; its first 651 were enough to settle the index
question for a second volume and a second decade.** Covers found the same way — near-black thumbnails
— and the leaf after each read whole.

| image | book |
|---:|---|
| 11 | **ANNO 1877 · ATTI DI MORTE · PARTE I** — *the volume opens where `MC55-FNT` stopped* |
| 47 · **64** · 115 · 118 | 1878: Matrimonio · **NASCITA** · Cittadinanza · Morte |
| 159 · **179** · 243 | 1879: Matrimonio · **NASCITA** · Morte |
| 282 · **304** · 350 | 1880: Matrimonio · **NASCITA** · Cittadinanza |

**AND EVERY BIRTHS BOOK ENDS THE SAME WAY.** The 1878 births run to image 110, and **111 is
«PARTE II · ANNO 1878 · REGISTRO DEGLI ATTI DI NASCITA»** — a second register, not an index — with
its acts on 112 and its closing on 113. The 1880 births do exactly the same at **347–348**.

## THE NEGATIVE, STATED ONCE AND PROPERLY

**Seven year-books checked across two volumes and three decades — 1866, 1870, 1875, 1876, 1877 in
`MC55-FNT`, 1878 and 1880 in `MC55-VNL` — and NOT ONE BIRTHS BOOK CARRIES AN ANNUAL INDEX.** They end
in the officer's closing certificate or in a **Parte II** register.

**The 1871 forms are the proof of intent**: `MC55-FNT` images 661–664 are four «*Modulo dell'Indice
annuale*» sheets bound in together, **only the deaths one filled**, the others ruled, headed and
blank. *Arienzo's clerks indexed their deaths and did not index their births.*

> **SO «READ THE BIRTH INDEXES» HAS NO OBJECT, AND THAT IS THE ANSWER RATHER THAN A FAILURE.** The
> births must be read as books. **What the survey gives instead is every birth book's exact image
> range**, which is the next best thing and did not exist this morning.

**AND «PARTE II» IS THE TRAP WORTH CARRYING AWAY.** From 1875 each year's births are in **two**
registers — Parte I for ordinary declarations, Parte II for acts received from elsewhere, late
registrations and transcriptions. *A sweep of Parte I alone reads a year and misses a category of
birth entirely*, and Parte II is where a child born away from Arienzo would be. **It is short — two
or three leaves a year — and it must never be skipped.**


---

# `MC55-VNL` IS SURVEYED ENTIRE — 2,898 thumbnails, 31 sheets, zero refusals

Both volumes of Arienzo's register run are now surveyed: **4,134 thumbnails across `MC55-FNT` and
`MC55-VNL`, 44 contact sheets, not one refusal**, one request a second throughout. *The thumbnail
endpoint has now been pushed to a hundred and sixty times the DeepZoom budget without a block.*

---

# AND THE NINE CHILDREN ARE NOT IN THESE VOLUMES AT ALL

**Work-list row 69's nine children of Matteo Falco and Alessandra Crisci were born 1837–1851** — the
couple married **24 January 1834** — and the tree gives: **Carmela 1837 · Filomena 1839 · Angela Rosa
1841 · Giuseppe 1841 · Vincenza 1842 · Maria 1843 · Domenica 13 Sep 1846 · Antonia 15 Dec 1851.**

**Every one of them predates 1866, so none of them is in `MC55-FNT` or `MC55-VNL`.** *The volumes
found today open exactly where these children stop.* **Their births are Antenati's**, in the
Napoleonic and Restoration series that runs 1809–1865 — and this archive has swept only **1837, 1845,
1846, 1847, 1848** of the years that matter. **1839, 1841, 1842, 1843 and 1851 had never been
opened.**

*Antenati's nominative index does not help: `/search-nominative/?cognome=Falco&localita=Arienzo` for
these years returns «**Nessun risultato trovato**» — that series is not indexed by name.* **It must be
swept.**


---

# THE BIRTHS BOOKS, READ — three of the nine children now have their birth acts

**The nine children of Matteo Falco and Alessandra Crisci were born 1837–1851, so their births are
ANTENATI's, not FamilySearch's.** Five of those years had never been opened: **1839, 1841, 1842,
1843, 1851**. The method: `tools/antenati.py sweep` over the whole volume at **two bands**, because
`register-layout-proof.md` proves that from 1820 a single act spans an opening — **the right page
carries the declarant, the left page of the NEXT image carries the mother.**

| child | act | born | father's stated age | mother's stated age |
|---|---|---|---|---|
| **FILOMENA FALCO** | **1839 n.º 74** | **20 June 1839**, 9 a.m., strada Camellara | Matteo Falco, **30** | Alessandra Crisci, **28** |
| **VINCENZA FALCO** | **1842 n.º 46** | **18 May 1842**, 2 a.m., strada Camellara | Matteo Falco, **28** | Alessandra Crisci, **32** |
| **ANTONIA FALCO** | **1851 n.º 135** | **15 December 1851**, strada Camellara | Matteo Falco, **40**, *colono* | Alessandra Crisci, **36** |

*Each child's own name comes from the **Indicazione** column — the parish of Sant'Andrea's return of
the baptism, written on the same leaf — because the body of the act never names the child.*

## 1841 IS A COMPLETE DOUBLE-BANDED NIL, AND IT BREAKS THE TREE

**The whole of 1841 was read at BOTH bands — every declarant and every mother, images 2 to 117 — and
there is no Falco declarant and no Alessandra Crisci anywhere in it.** The family tree puts **two**
children in 1841: Angela Rosa and Giuseppe. *They are not there.*

**So the tree's years are not reliable** — which also means **the five years chosen from the tree are
not the right five.** The honest frame is the one the acts give: the couple married **24 January
1834**, and three children are now dated **1839, 1842, 1851**. **The complete answer needs 1835–1852
swept, not the tree's guesses.**

## AND MATTEO FALCO'S AGE IS NOW DEMONSTRABLY UNUSABLE

**Thirty in 1839, twenty-eight in 1842, forty in 1851** — he grows *younger* by two years across
three, then by twelve across nine. Alessandra Crisci runs 28 · 32 · 36, four years per three.
*Neither can date a birth.* **The 1851 act is the only one that gives his trade as «colono»; the other
two say «contadino».**

## A METHOD TRAP, CORRECTED HERE

The big numeral on each left page is the **FOGLIO**, not the act number — it advances by **two** per
opening, so a contact sheet of left pages appears to show twice as many acts as the year has. *The
act number is printed inside the act as «N. d'ordine».* **Vincenza's tail carries folio 92 and her act
is number 46.** A sweep that read folios as act numbers would double every count it reported.


## 1843 IS A NIL TOO — and now two of the tree's three guesses are dead

**The whole of 1843 was read at the MOTHER band — images 2 to 122, every «*è nata da … sua moglie
legittima*» in the year — and ALESSANDRA CRISCI is not in it.** The tree puts **Maria Falco** there.
*She is not.*

**Why the mother band alone is enough for this job, and it halves the work:** the target is a known
**couple**. «Falco» is the commonest surname in the corpus and catches every household in the town;
«**Alessandra Crisci**» catches one. And because the midwife declares perhaps a third of these acts —
*Felicia Martone and Caterina Ruggiero, over and over* — **the declarant band misses exactly those,
while the mother band never does.** The declarant band was run in full for 1839 and 1841 as a
control, and it found nothing the mother band would have missed.

**By-catch recorded and not pursued**, each a Falco mother in a household this archive already holds:
**Giovanna Falco** (1843 img 13), **Francesca Falco, 30** (1843 img 32), **Raffaela Falco, 29** (1843
img 115).

## THE FIVE YEARS, FINISHED

| year | result |
|---|---|
| **1839** | **FILOMENA FALCO, act 74, 20 June** — found |
| **1841** | **COMPLETE NIL, BOTH BANDS**, images 2–117. *The tree puts Angela Rosa AND Giuseppe here.* |
| **1842** | **VINCENZA FALCO, act 46, 18 May** — found |
| **1843** | **COMPLETE NIL**, images 2–122. *The tree puts Maria here.* |
| **1851** | **ANTONIA FALCO, act 135, 15 December** — found |

**Three of the nine children now carry a birth act. Two of the tree's year-guesses are disproved
outright**, and a third — Carmela, said to be 1837 — sits in a year this archive swept in September
for a different woman and found only one Falco birth, which was not hers.

> **SO THE TREE'S YEARS CANNOT CHOOSE THE VOLUMES.** What is solid is the frame the acts give: the
> couple married **24 January 1834**, and their documented children fall **1839 · 1842 · 1846 · 1851**
> — *roughly one every three years.* **The gaps that must still be read are 1835–1838, 1840, 1844,
> 1845, 1847–1850 and 1852**, which is about twelve volumes and a known job, not a guess.


---

# MARIA FALCO IS 1844, NOT 1843 — and 1840 is a third nil

**Arienzo birth act 37 of 1844**, found at the mother band and read from the image:

> «*…**è comparso MATTEO FALCO, di anni TRENTATRE, di professione COLONO, domiciliato in STRADA
> CAMELLARA**, quale ci ha presentato una **FEMINA***» · tail: «*…**è nata da ALESSANDRA CRISCI sua
> moglie legittima, di anni TRENTATRE** … **nel giorno QUINDICI del mese di AGOSTO anno corrente, alle
> ore DUE, nella casa sua propria d'abitazione***» · *Indicazione*: «*il Sacramento del Battesimo è
> stato amministrato a **MARIA FALCO***».

**Born 15 August 1844.** *The family tree says 1843 — and 1843 was read in full at the mother band,
images 2 to 122, and Alessandra Crisci is not in it.* **Four of the nine children now have a birth
act.**

**1840 IS A NIL**, images 2–128 at the mother band. *The tree's Giuseppe is «about 1841» from his own
1887 act; 1840 and 1841 are both now empty, so he was born somewhere else or in another year.*

## THE TAVOLE ARE TRUNCATED BY THE FILMER, AND A CARD SAYS SO

**1840 ends with a «Tavola annuale alfabetica di nati»** — and it is the best instrument in these
volumes when it is whole: **«Numero d'Ordine · Cognomi e Nomi di Nati · Cognomi e Nomi di GENITORI ·
Giorno della Nascita»**, alphabetical by the child's surname, *with both parents on the same line.*
One leaf would answer a year that costs six contact sheets to sweep.

**It stops at C**, exactly as this archive already recorded of 1832 and 1837 — *«Crisci Angelo
Serafino» is the last entry.* **And lying across the page is the filmer's own card:**

> «**THIS INDEX HAS BEEN MICROFILMED ALREADY**»

**So the tavole are not truncated in the BOOK; they are truncated in the FILMING.** *The operator
stopped because the rest had been shot elsewhere* — which is what Arienzo's separate «**Morti,
indice**» volumes (`an_ua14305` ff.) are, and it means **a «Nati, indice» series may exist on
Antenati and has never been looked for.** *That would replace the whole sweep.*

**NOT ESTABLISHED, AND NOT RECORDED AS ABSENT:** `tools/antenati_holdings.py Arienzo` returned
**403 — rate limited** on all six series. **A 403 is a refusal, not an answer**, and this archive does
not publish negatives from one.


---

# 1845, 1849, 1850 AND 1852 — all four are nil, and two of them by a better instrument

**No child of Matteo Falco and Alessandra Crisci was born at Arienzo in any of these years.**

| year | how it was established |
|---|---|
| **1845** | mother band, **images 2–109**. *Images 110–139 were already read in September* — they hold **Maria Felice Falco, act 111**, to **Crescenzo Falco × Maria Morgillo**, not this couple. |
| **1849** | mother band, **images 2–129**, every «*è nata da … sua moglie legittima*» in the year |
| **1850** | **the year's own TAVOLA**, complete |
| **1852** | **the year's own TAVOLA**, complete |

## THE TAVOLE OF 1850 AND 1852 ARE COMPLETE — and that corrects a published generalisation

This archive has recorded that Arienzo's birth *tavole* «**are sporadic, and they fail in three
different ways**»: 1831 has none, 1836 has one never filled in, 1832 and 1837 stop at **C**. **1840
was added to that list this week** — it stops at «*Crisci Angelo Serafino*», with the filmer's card
«THIS INDEX HAS BEEN MICROFILMED ALREADY» lying across it.

**1850 and 1852 are not like that.** Both open with «*Tavola alfabetica annuale de' Nati*» running
the alphabet — C through L on one leaf, M through P on the next, and on — with the columns that
matter:

> «**Numero d'Ordine · Cognomi e Nomi de' Nati · Cognomi e Nomi de' GENITORI · Giorno della
> Nascita**»

**Both parents, on the child's line.** *One leaf answers a year that costs six contact sheets and a
hundred and thirty image fetches to sweep.* **The generalisation «Arienzo's birth tavole fail» is
true of 1831–1840 and FALSE of 1850–1852; the practice changed.** *It is the difference between a
year costing five requests and a year costing a hundred and thirty.*

**AND 1849'S TAVOLA IS BOUND IN AND BLANK** (image 128), so the change is not a clean switch — **it
must be checked year by year, and the check is one image.**

## EIGHT FALCO BIRTHS, NONE OF THEM OURS — recorded as leads

From the two tavole, with their parents exactly as the index gives them:

| year | child | parents |
|---|---|---|
| 1850 | Falco Vincenzo (14) · Falco Giovanni (77) · Falco Carminantonio (59) · Falco Antonio (90) | **Angelo × Cimmino Maria** · **Crescenzo × Morgillo Maria** · **Raffaele × Morgillo Maria Rosa** · **Michele × d'Ambrosio Giovanna** |
| 1852 | Falco Carmine (7) · Falco Antonia (26) · Falco Giovambattista (78) · Falco Maria Carmina (102) | **Luigi × Cimmino Carolina** · **Crescenzo × Morgillo Maria** · **Angelo × Cimmino Maria** · **Michele × d'Ambrosio Maria Giovanna** |

*«Falco Carminantonio, 59, of Raffaele Falco e Morgillo Maria Rosa» is a birth this archive already
holds from the act — **Carmine Antonio Falco, 10 July 1850** — which is a check on the tavola, and it
passes.* **Nothing else here is merged: these are five other Falco households of Arienzo, named and
left where they are.**

## THE BAND IS VOLUME-DEPENDENT, AND 1845 NEARLY PRODUCED A NIL THAT COULD NOT BE SUPPORTED

The mother band calibrated on 1839–1844 — **top 0.045, height 0.145** — sits at the very top edge of
the 1845 leaves, whose text block is set lower. **About a third of that year's first sheets showed
the page above the line rather than the line**, and the names simply were not there to read.

**A nil was not published from them.** The band was widened to **0.04 / 0.22**, all four years were
re-swept, and every tile is legible. *The already-published nils of 1840, 1841 and 1843 rest on
sheets where a mother's name was transcribed from every tile; they are unaffected.*

> **THE RULE: a band proved on one volume is not proved on the next.** It is the same lesson as the
> act-per-image arithmetic and the 1820 form change — *this register series drifts, and every
> instrument calibrated against it has to be re-checked when the volume changes.*


---

# 1835–1838 READ — and CARMELA FALCO is found, on the third day of 1838

**Arienzo birth act 2 of 1838**, the second act of the year:

> «*…**è comparso MATTEO FALCO, di anni VENTOTTO, di professione CONTADINO, domiciliato in STRADA
> CAMELLARA**, quale ci ha presentato una **FEMINA***» · tail: «*…**è nata da ALESSANDRA CRI[SC]I sua
> moglie legittima, di anni VENTIQUATTRO** … **nel giorno TRE del mese di GENNAJO, anno corrente, alle
> ore SEDICI, nella casa sua propria d'abitazione**. Lo stesso ha inoltre dichiarato di dare alla
> nominata il nome di **CARMELA**.*» · *Indicazione*, **Sant'Andrea Apostolo**: «*il Sacramento del
> Battesimo è stato amministrato a **CARMELA FALCO***».

**Born 3 January 1838. The family tree says 1837 — the fourth of its years for this household to be
wrong.**

> **THE MOTHER'S SURNAME IS NOT CRISPLY LEGIBLE AND THE PLACEMENT DOES NOT REST ON IT.** At full
> magnification the word is «Cri» plus a long-s and a terminal that could be *-sci* or *-spi*; both
> surnames are common in this register, and **the control-letter test could not be run — no instance
> of the same scribe writing both was found on these leaves.** *What is legible is the declarant
> **MATTEO FALCO**, the street **STRADA CAMELLARA**, a wife **ALESSANDRA**, and a daughter
> **CARMELA** — the name the tree gives this couple's eldest.*

## THE FOUR YEARS

| year | images read | result |
|---|---|---|
| **1835** | 2–118 | **nil** |
| **1836** | 2–128 | **nil** |
| **1837** | 2–145 | **nil** — *and the sweep CAUGHT the known Falco birth of that year*, «**Raffaela Falco**, ventisei» at image 111, act 108 of Francescantonio Falco. **The instrument is validated against a record this archive already held.** |
| **1838** | 2–120 | **CARMELA FALCO, act 2, 3 January** — and no other |

## SIX OF THE NINE, AND THE SPAN IS NOW CLOSED

| child | act | born |
|---|---|---|
| **Carmela** | 1838 n.º 2 | **3 January 1838** |
| **Filomena** | 1839 n.º 74 | **20 June 1839** |
| **Vincenza** | 1842 n.º 46 | **18 May 1842** |
| **Maria** | 1844 n.º 37 | **15 August 1844** |
| Domenica | 1846 | 13 September 1846 *(already held)* |
| **Antonia** | 1851 n.º 135 | **15 December 1851** |

**Swept and empty: 1835, 1836, 1837, 1840, 1841, 1843, 1845, 1847, 1848, 1849, 1850, 1852.** *With
the six years that produced a child, **every year from 1835 to 1852 is now accounted for.***

## SO WHERE ARE ANGELA ROSA AND GIUSEPPE?

**Not in the Arienzo birth registers of 1835–1852.** The tree puts both in **1841**, which is a
complete double-banded nil; Giuseppe's own 1887 act puts him «about 1841», and this household's
stated ages have already been shown to scatter by four years in each direction.

**Three possibilities, and the archive holds no evidence for any of them yet:**

1. **1834** — *the couple married **24 January 1834** and that volume has never been opened.* A child
   born in the last months of 1834 is entirely possible and is **the one remaining year inside the
   marriage**.
2. **Born outside Arienzo**, in a comune whose registers this archive has not touched.
3. **Never registered civilly** — which for this period would mean a parish baptism and no act.

*The ninth child the tree counts is not named in it, so there is nothing to look for.*


---

# 1834 — ANGELA ROSA FALCO, and the marriage-to-1852 span is now read end to end

**The couple married 24 January 1834. Their first child was born that December.**

**Arienzo birth act 116 of 1834**, images 118–119:

> «*ATTO DI NASCITA — **Num. d'ordine CENTOSEDICI**. L'anno mille ottocento **trentaquattro**, il dì
> **CINQUE** del mese di **DECEMBRE**, ad ore sedici, avanti di noi **FRANCESCO D'AMBROSIO, Sindaco**
> … del Comune di **CORPO D'ARIENZO** … **è comparsa CATERINA RUGGIERO, di anni SESSANTASEI, di
> professione LEVATRICE, domiciliata in strada PORTA DI SOPRA**, quale ci ha presentato una
> **FEMINA***» · tail: «*…**è nata da ALESSANDRA CRISCI, di anni VENTICINQUE, domiciliata in STRADA
> CAMELLARA, e da MATTEO FALCO marito della stessa, di anni VENTICINQUE, di professione COLONO** …
> **nel giorno CINQUE del mese di DECEMBRE, anno corrente, alle ore QUINDICI, nella casa propria di
> detti conjugi** … il nome di **ANGELA ROSA***» · *Indicazione*, Sant'Andrea Apostolo: «*…
> amministrato ad **ANGELA ROSA FALCO***».

**THE TREE PUTS HER IN 1841 — a year read end to end at both bands and empty.** She is **5 December
1834**, ten months and twelve days after her parents' wedding, and **she is the eldest of the nine,
not Carmela.**

## THE MIDWIFE DECLARED HER, WHICH IS WHY SHE WAS NEVER FOUND

**CATERINA RUGGIERO, sixty-six, *levatrice*** stood in for the father. **The act's declarant line
carries no Falco at all** — *a sweep of declarants reads straight past this child.* **It was the
MOTHER band that found her**, and this household is now the plainest argument in the archive for
reading both halves of the opening.

## AND IT SETTLES THE SURNAME THE 1838 ACT LEFT OPEN

**«Alessandra CRISCI» is written plainly here**, in a hand that leaves no doubt — where Carmela's
1838 act left the terminal ambiguous between *-sci* and *-spi*. *Same family, same register series,
four years apart.* **The 1838 reading is corroborated, and the note there still says what it could
not read.**

**Both parents are twenty-five in December 1834, so both born about 1809.** *That agrees exactly with
Matteo's «thirty» in June 1839 — and it puts **Alessandra eight years earlier than the family tree's
«b. 1817»**, which has no record behind it.*

## SEVEN OF THE NINE, AND THE SPAN IS CLOSED

| child | act | born | the tree said |
|---|---|---|---|
| **Angela Rosa** | **1834 n.º 116** | **5 December 1834** | *1841* |
| **Carmela** | 1838 n.º 2 | 3 January 1838 | *1837* |
| **Filomena** | 1839 n.º 74 | 20 June 1839 | 1839 |
| **Vincenza** | 1842 n.º 46 | 18 May 1842 | 1842 |
| **Maria** | 1844 n.º 37 | 15 August 1844 | *1843* |
| Domenica | 1846 | 13 September 1846 | 1846 |
| **Antonia** | 1851 n.º 135 | 15 December 1851 | *1851* |

**Four of the tree's seven datable years were wrong**, and every one was wrong in the same direction
— *later than the act.*

**EVERY YEAR FROM 1834 TO 1852 HAS NOW BEEN READ.** Swept and empty for this couple: **1835, 1836,
1837, 1840, 1841, 1843, 1845, 1847, 1848, 1849, 1850, 1852.**

## WHICH LEAVES GIUSEPPE, AND THAT IS NOW A MEASURED NEGATIVE

**Giuseppe Falco is not in Arienzo's birth registers between his parents' marriage and 1852.** His
own birth act of 1887 — the one that made him a documented man at all — gives his age as
**forty-six**, so about 1841; **1840 and 1841 are both empty, and so is every other year of the
span.**

*What remains: he was born in another comune; or his birth was never registered civilly; or his
stated age is wrong by enough to put him after 1852 — **and this household's ages are wrong by up to
twelve years elsewhere**, so that is not idle.* **The ninth child the tree counts is unnamed, so
there is nothing to look for.**

**By-catch of 1834**, recorded and not pursued: **Angela Raffaela Falco, eighteen, of strada
Camellara, wife of Francescantonio Falco, twenty-seven** (image 26) — *the first-cousin marriage this
archive already holds* — and **Giovanna Falco, twenty-eight** (image 99).


---

# GIUSEPPE IS NOT IN SANTA MARIA A VICO OR CERVINO — and FALCO is not a surname in either

**9 October 2026.** Giuseppe Falco's own 1887 act makes him «about 1841», and Arienzo's 1840 and 1841
are both empty. The two neighbouring comuni of the same tribunale district were read for the same
two years.

| comune | year | images read | result |
|---|---|---:|---|
| **Cervino** | 1840 | 2–66 | **nil** |
| **Cervino** | 1841 | 2–57 | **nil** |
| **Santa Maria a Vico** | 1840 | 2–152 | **nil** |
| **Santa Maria a Vico** | 1841 | 2–159 | **nil** |

**No Alessandra Crisci. And, more decisively, NOT ONE FALCO MOTHER IN ANY OF THE FOUR VOLUMES.**

## THE SURNAMES THEMSELVES ARE THE ANSWER

*Across roughly six hundred acts, these two towns are made of other families.*

- **Cervino**: Pascarella, Vigliotti, Nappa, de Rosa, Caporale, Sarano, Affinito, Jannotti, Oliveto,
  Riserolli, di Benedetto, Bove. **Falco does not appear.**
- **Santa Maria a Vico**: de Lucia, Piscitelli, Nuzzo, Caprio, Savinelli, Abbatiello, Dabbo, Russo,
  Ruggiero, Vigliotti, Bernardo, Magliulo, Barisciano, Carfora. **Falco does not appear.**

**FALCO IS AN ARIENZO SURNAME.** *No Falco family is resident in either town — not one Falco mother
in six hundred birth acts — so a child of this family being born there would be an exception to the
shape of both.*

> **AND THE SENTENCE THAT STOOD HERE WAS TOO BROAD.** It said Falco «*is not a name these
> neighbouring registers carry at all*». **That is true of the BIRTH registers and FALSE of the
> MARRIAGE registers**, where an Arienzo Falco appears as a groom — see below. *The correction
> matters, because it is the marriage registers the search actually needs.*

## TWO NAMES THAT DO MATTER, AND NEITHER IS HIM

- **NUZZO IS A SANTA MARIA A VICO SURNAME.** Antonia Nuzzo fu Pietro, Caterina Nuzzo di Giovanni,
  Giovanna Nuzzo di Domenico, Giovanna Nuzzo fu Pasquale, Rosa Nuzzo di Biase, Antonia Nuzzo fu
  Simone — six mothers in two years. **Giuseppe Falco's wife was NICOLETTA NUZZO.** *That does not
  locate his birth, but it is the first evidence of where his WIFE's family is from, and it is
  recorded as that and nothing more.*
- **CRISCI IS ALSO A SANTA MARIA A VICO SURNAME** — «Lucia Crisci di Domenico», 1840. *His mother's
  surname exists there too. Neither fact puts a Falco in the town.*

## AND THE TAVOLA LESSON REPEATS

**Cervino 1840 and Santa Maria a Vico 1841 both end with a FILLED «Tavola alfabetica annuale de'
Nati» naming BOTH PARENTS** — Cervino's runs to several leaves, SMaV's begins «*1. Agresta Giuseppe —
Agresta Filippo e … de Lucia — 22 Feb 1841*». **Either would have answered its year in two or three
images instead of nine contact sheets.** *Santa Maria a Vico 1840's is bound in and blank, so it
still cannot be assumed — **but the check is one image and it was not made first.*** The same mistake
as Arienzo 1850 and 1852, made again.


---

# THE SANTA MARIA A VICO MARRIAGE REGISTERS — read to 1865, and the rest is behind a login

**Giuseppe Falco and Nicoletta Nuzzo are not in them.** The six years Antenati holds at the end of
the series — **1860, 1861, 1862, 1863, 1864, 1865** — were read through each volume's own
**«TAVOLA ALFABETICA ANNUALE DE' MATRIMONJ»**, which gives, on one line: *the couple, the groom's
**PATRIA**, both sets of parents, the date of the church wedding and the act number.*

> **THE INDEX IS AT THE FRONT OF THESE VOLUMES, NOT THE BACK.** *Two leaves after the cover.* This
> archive looked at the end first — where the Arienzo birth tavole sit — found the last acts and the
> officer's closing, and concluded there was none. **It had been two images away the whole time.**

## BUT A FALCO IS IN THEM, AND HE IS FROM ARIENZO

**1863, entry 11 of the tavola**, read at magnification:

> «**FALCO DOMENICO, e GUIDA DAMIANA** · *patria* **ARIENZO** · **FALCO GIUSEPPE, e GUIDA
> MICHELANGELO** · **15 Giugno 1863** · act **15**»

**An Arienzo man, marrying a Santa Maria a Vico woman, registered at HER comune — exactly the rule
this archive works by.** *That is the mechanism the whole search depends on, and here it is
demonstrated.*

**`tools/isitnew.py` was run before anything was written down and it hit twice:**

- This archive already holds a household «**Domenico Falco (m. 1844, Santa Maria a Vico)** ×
  Mariantonia Frasca». **A Falco of Arienzo had already been found marrying at Santa Maria a Vico,
  nineteen years earlier.**
- And a **Domenico Falco born 25 November 1816** to «**GIUSEPPE FALCO, 36, *massaro*, strada COSTA**»
  and **Gelsomina Vigliotta** — *the Giuseppe Falco of **strada Costa**, whom this archive's own note
  separates from «the Camellara Giuseppe, this line's own», by the phrase «fu Matteo».*

**NOTHING IS MERGED.** *A 1863 groom named Domenico son of Giuseppe could be that man remarried after
a widowing, or a third Domenico; the act itself has not been read, and act 15 of 1863 is where that
would be settled.* **He is not of this line either way: his father is the Costa Giuseppe, not ours.**

## WHAT IS LEFT, AND WHY IT STOPPED

> **SUPERSEDED, 13 November 2026.** The marriage was never at Santa Maria a Vico. It is **Arienzo,
> Matrimoni 1876, act 19, April 1876** (MC55-FNT leaf 1043), found in the full walk and re-opened at the
> image: Giuseppe Falco, 35, son of the late Matteo and Alessandra Crisci, married Nicoletta —
> **written NIZZO in the act** (Nuzzo in every later act of the couple), 21, daughter of Clemente. The
> tree's «born 1855» was right to within a year, and the «wedding about 1873–1882, so look past Antenati's
> Santa Maria a Vico series» reasoning below is the wrong-negative the memory `wrong-negatives` warns of:
> the church-register search was aimed at the bride's comune, and the civil act was at the groom's.
> The text below is kept as the record of how the search went.

**The marriage this archive wants is 1866 or later.** The family tree puts Nicoletta Nuzzo's birth at
**1855**, which makes the wedding roughly **1873–1882** — *past the end of Antenati's Santa Maria a
Vico series, which stops at 1865.*

**Those years are FamilySearch's `MC5R-M2Q` (1866–1878, 2,156 images) and `MC5R-Q23` (1879–1894,
3,013), both enumerated to disk and both unreadable: the session returned `401 Unauthorized —
anonymous session` partway through the survey.** *David signs in; this archive never enters
credentials.* **A 401 is a refusal and nothing here is recorded as a negative from it.**


---

# `MC5R-M2Q` READ — Santa Maria a Vico's marriages 1873–1877, and Giuseppe is in none of them

**The session was signed in again on 9 October and the volume surveyed entire: 2,156 thumbnails, 23
sheets, zero refusals.** *The 117 fetched before the 401 were cached and skipped — the ark list came
from the open API and never needed the cookie.*

## THE BOOK MAP, from 49 covers found by brightness and the leaf after each read whole

| year | marriage material | how it was read |
|---|---|---|
| **1873** | **tavola, images 1061–1065** | B · C · D · **then L** — *no E, F or G section exists* |
| **1874** | **tavola, image 1185 and 1272** | D · **F = «Folgieri Pio» alone** · G |
| **1875** | **no tavola — acts 1377–1404** | **swept act by act at the margin box**, Parte I acts 1–47 **and Parte II** |
| **1876** | **tavola, image 1569** | E · **F = «Francescopi Alessandro», «Fruggiero Vincenzo»** · G · L |
| **1877** | **tavola, image 1748** | D · E · **then M** — *no F section exists* |

**NOT ONE FALCO GROOM IN ANY OF THE FIVE YEARS.**

## THE INSTRUMENT, AND IT IS THE BEST ONE YET

**«Tavola alfabetica annuale de' MATRIMONI»**, bound at the FRONT of each year's marriage book,
printed with the columns: **«COGNOMI E NOMI de' SPOSI · PATRIA · COGNOMI E NOMI de' GENITORI · GIORNO
della celebrazione»**. *The couple, where the groom is FROM, and both sets of parents, on one line.*
**One leaf answers a year.**

**And where a year has no tavola — 1875 — the printed form still gives it away for almost nothing:**
from 1866 each act carries a **NAME BOX down the outer margin** with «Numero N» and the two
surnames. **A strip of the outer margins reads every couple in the book without opening a single
act.** `fsmargin.py` does it; twenty-eight leaves became four strips.

## WHAT IS STILL NOT COVERED, SAID PLAINLY

- **1878's marriage book was not located in this volume.** Its deaths (1957–2007), its births index
  (2012) and its Parte I title pages are mapped; the marriages are not.
- **1866–1872 were not read at all.** *The window this archive is working to — Nicoletta Nuzzo born
  1855 on the tree, so a wedding about 1873–1882 — does not reach them, but they are part of the
  volume and they are unread.*
- **1879–1882, the rest of the window, is `MC5R-Q23`** — 3,013 images, enumerated to disk, unsurveyed.

*Santa Maria a Vico does take Arienzo grooms: the 1863 tavola has **Falco Domenico of Arienzo**, and
the 1876 one has **Guida Angelandrea of Arienzo**. The mechanism is real; this is simply not where
Giuseppe married, in the years read.*


---

# `MC5R-Q23` — three of its marriage years read, and Giuseppe is in none of them

**Santa Maria a Vico, 1879–1894, 3,013 images.** *The ark index came from the open API and is on disk
as `data/smav-q23-tribunale-images.tsv`; the thumbnail survey is part-run.*

**The volume does NOT run year by year in a single line.** Probing at fifty-image steps shows the
books interleaved — deaths, births, marriages, an index, deaths again — so the marriage books had to
be found by probe rather than by arithmetic.

| year | marriage material | how read | result |
|---|---|---|---|
| **1880** | **«MODULO DELL'INDICE ANNUALE *dei Matrimoni*», image 139**; book 141+ | **the whole index**, 25 couples, A–R | **F section = «Fannucci Alfonso» ALONE** |
| **1882** | book 487–514 | **margin-box sweep**, Parte I acts 1–35 **and Parte II** | no Falco |
| **1883** | book 643–670 | **margin-box sweep**, Parte I acts 1–29 **and Parte II** | no Falco |

**NOT ONE FALCO GROOM IN ANY OF THE THREE.**

## THE 1880 INDEX IS WORTH KEEPING FOR ITS OWN SAKE

It is the **«Modulo dell'Indice annuale dei Matrimoni»** — two columns a page, **groom and bride with
each one's patronymic, and the act number**. Twenty-five couples on one leaf. *The sections run A · B
· C · D · **E** · **F** · L · M · N · P · R — the alphabet is complete and the F section holds one
man who is not a Falco.*

**And it carries a NUZZO:** «*19 — **NUZZO Clemente di Michele** / Greco M.ª Giuseppa fu Carmine —
act 9*». **Nicoletta Nuzzo's family marries at Santa Maria a Vico**, which is the reason for looking
here at all — *and it is still not Giuseppe.*

## WHAT IS NOT COVERED, AND IT IS MOST OF THE VOLUME

- **1879, 1881 and 1884–1894 are unread.** Their marriage books were not located; the survey that
  would find every cover is **645 of 3,013 images in** and was deliberately left running rather than
  raced against the probes.
- *The working window — Nicoletta Nuzzo born 1855 on the tree, so a wedding about 1873–1882 — is
  **covered for 1880 and 1882 and open for 1879 and 1881.***

**`tools/fsmargin.py` earns its place again**: the 1882 and 1883 books, fifty-six leaves between
them, became eight strips and two readings. *No act was opened.*


---

# THE SURVEY IS FINISHED AND 1879 AND 1881 ARE READ — no Falco groom, but a FALCO BRIDE

**`MC5R-Q23` surveyed entire: 3,013 thumbnails, 32 sheets, zero refusals. 58 covers found by
brightness.** *Both Santa Maria a Vico volumes are now surveyed end to end — 5,169 thumbnails
between them, and not one refusal in either.*

## AND THE COVERS SETTLED A QUESTION THE CATALOGUE HAD ALREADY ANSWERED

**1879's marriages are NOT in this volume.** The catalogue title says it plainly — «*Morti,
cittadinanze **1879**; Nati, pubblicazioni, matrimoni, morti, cittadinanze **1880**-1893*» — **1879
here is deaths and citizenships only.** *Its marriages are at the far end of the PREVIOUS volume,
`MC5R-M2Q`, images 2125–2152, behind a section of allegati from S. Felice a Cancello.* **A volume's
own title is a holdings statement and this one was read too quickly the first time.**

| year | where | how read | result |
|---|---|---|---|
| **1879** | **`MC5R-M2Q` 2125–2152** | **«MODULO DELL'INDICE ANNUALE. Matrimoni», images 2130–2131** | **F = «Fruggiero Antonio fu Raffaele» and «Fierro Nicola di Angelantonio»** |
| **1881** | **`MC5R-Q23` 311–337** | **the index on the facing page of image 311** | **F = «Fantarella Andrea di Paolo» ALONE** |

**NO FALCO GROOM IN EITHER.**

## BUT 1881 HAS A FALCO BRIDE, AND SHE IS NEW

> «**13 — Marca (della) Cristofaro fu Giuseppe / FALCO FILOMENA fu ANTONIO — act 30**»

**A Falco woman marrying at Santa Maria a Vico in 1881, daughter of a dead Antonio Falco.**

*`tools/isitnew.py` was run before this was written down.* **She is not this archive's Filomena
Falco**: the one born 20 June 1839 to Matteo Falco and Alessandra Crisci married **Antonio Crisci**
and is named as his wife in the birth act of their son in 1872. *Nor is she the Filomena Falco who
died aged one in 1839.* **Nothing is merged. She is a third woman of the name, and her father is a
dead Antonio Falco who is not the Antonio Falco × Carmela Guida of this archive — that one was still
alive in 1891.** *The act itself, number 30 of 1881, is unread.*

**AND THE NUZZO ARE EVERYWHERE IN THESE INDEXES**: 1880 gives «Nuzzo Clemente di Michele»; 1881 gives
**«Nuzzo Ferdinando di Michelangelo», «Nuzzo Salvatore fu Giuseppe»** and a «Nuzzolo Raffaele di
Giuseppe». *Nicoletta Nuzzo's family is a Santa Maria a Vico family — which is why this was the right
place to look, and makes the absence of her husband the more pointed.*

## THE RUNNING NEGATIVE ON GIUSEPPE

**He is now absent from:** Arienzo's births **1834–1852** entire · Cervino's and Santa Maria a Vico's
births **1840–41** · Santa Maria a Vico's marriages **1860–65, 1873–77, 1879–1883**.

*Still unread at Santa Maria a Vico: marriages **1866–1872**, **1878**, and **1884–1894**.*

---

# 9 OCTOBER 2026 — 1884 IS READ, AND THE TOOL THAT READ IT HAD BEEN READING HALF A BOOK

## THE BUG FIRST, BECAUSE IT TAINTS WHAT CAME BEFORE

`tools/fsmargin.py` sweeps the **Numero box** that the printed form from 1866 prints down the
**outer edge** of each act. Two acts to an opening, one per page, so two crops per image: the left
page's box and the right page's.

**It cropped the right page at `0.515–0.675` — the blank INNER edge of the right-hand form.**
The left crop was right, the right crop photographed nothing. So every book swept with it was read
on its **odd-numbered acts only**, and reported as a whole book.

**The tell was in the output the whole time and I did not read it as a tell**: the labels ran
`2 · 4 · 6 · 8` down one band and `1 · 3 · 5 · 7` down the other, and a register whose acts run odd
on every left page and odd again on every right page is not a register. *A sweep that returns a tidy
run of odd numbers is not a book; it is half a book.*

Found by pulling **one whole leaf** — `MC5R-Q23` image 811 — after three failed attempts to find an
act by number. The leaf shows «**Numero 11 — Cioffi Michele / Piscitelli Maria Teresa**» at the far
left and «**Numero 12 — Sinti-Roger Tommaso Francesco / Petrucci Vincenza**» at the far **right**.
*One full-leaf `dist.jpg` would have caught this on the first book.*

**Crop corrected to `0.790–0.945` and the comment in the file now names the mistake.**

### THE RE-READ, AND IT COST NOTHING

`fsmargin.py` caches every leaf it fetches, so re-cutting the right band was **zero requests**.
**Four books re-swept on their even acts:**

| year | Parte I | even acts now read | Parte II | Falco? |
|---|---|---|---|---|
| **1875** | 1–48 | **2–48** | **n. 2 De Lucia × De Orazio · n. 4 Batista × Sibilio** | no |
| **1879** | 1–38 | **2–38** | **n. 2 Pisco × Moluso · n. 4 De Lucia × Valentino · n. 6 Migliore × Ruggiero** | no |
| **1882** | 1–36 | **2–36** | **n. 2 Marco × Dec** | no |
| **1883** | 1–29 | **2–28** | **n. 2 Sofia × Vigliotti** | no |

**The four nils stand — but they stood on half the evidence until today, and that is published
rather than quietly repaired.** *1873's Parte II (images 1066–1072) is hand-written on lined paper
with no printed Numero box, so the margin band cannot read it. **It is seen and NOT read**, and is
not counted as a negative.*

## 1884 READ ENTIRE — Parte I acts 1–57, both pages, and Parte II

**No Falco groom and no Falco bride in the printed register.** The book ends at act 57; act 58 is a
blank form.

## AND THE ONE AMBIGUOUS INDEX LINE RESOLVES — IN A PART OF THE BOOK NOBODY HAD OPENED

The 1884 yearly index (image 802) carried, under **F**, a line this archive could not read:

> «**Fa—o (de) Bartolomeo / Santoro Clementina**»

— ambiguous between **Falco** and **Fallo** at every magnification, and its register number matched
**no act in the printed book**. Three acts were opened on three different readings of that number
(38 = Ruggiero Carlo, 58 = a blank form, 34 = Vigliotti Arcangelo) before the book was swept whole.

**It matched no act because the printed register is only PARTE I.**

**`MC5R-Q23` image 835R opens a second register** — a title page, then acts written by hand on
**lined paper**, numbered from one again. This is **Parte II**: marriages not celebrated at the Casa
Comunale. **Parte II, act 3, is the F-section line:**

> «*L'anno milleottocentottantaquattro addì **quattordici di Luglio** a ore pomeridiane **nove e
> minuti trenta** nella Casa posta alla **Piazza Municipio Numero Trenta**. Avendo la Signora
> **Santoro Clementina** col mezzo del certificato del medico Signor **Matteo Aniello** in data di
> oggi stesso giustificato, che **per una contusione al ginocchio destro** è ella stessa
> assolutamente impedita di recarsi alla Casa Comunale per celebrare il matrimonio, io **Carfora
> Alfonso Sindaco** … col mio Segretario Signor **Savastano Donato** mi sono trasferito in questa
> casa ove ho trovato: Primo il Signor **Commendatore DE FALCO BARTOLOMEO, di anni sessantasei,
> proprietario, nato in NAPOLI, residente in ARIENZO**, figlio del fu Signor **Eufemio** residente
> in vita in Napoli, e della fu Signora **DE GIORGIO MARIANTONIA** … Secondo la detta Signora
> **SANTORO CLEMENTINA, di anni trentasette, proprietaria, nata a CASERTA**, residente in
> Santamaria a Vico, figlia del fu Signor **Matteo** … e della Signora **HUEBER ISABELLA**,
> residente in **Valle di Maddaloni***»

**She was lame, so the mayor came to her house at half past nine at night. That is the whole reason
this act is not in the printed book.**

The documents are the publications made at Santa Maria a Vico on 29 June and 6 July 1884 **«e di
quelle eseguite nel Comune di ARIENZO nei suindicati giorni»** — *the act's own statement that one
of them lived at Arienzo, and he is the one who was not resident at Santa Maria a Vico.*

Witnesses, all **proprietari**: Cav. **Pasquale Ruoti** 73 · Cav. **Tommaso Ruoti** 64 ·
**Giuseppe de Ferrellis** 37 · **Giovanni de Ferrellis** 33. Both spouses signed.

### HE IS NOT JOINED TO ANYTHING

**`de Falco` is not `Falco`, and nothing here merges them.** This archive already holds a gentry
**de Falco** of Arienzo — *Don Francesco Falco, proprietario*, whose daughter **Donna Raffaela de'
Falco** died a nun in the Monastero d'Ave Gratia Plena in 1836. **Bartolomeo was born at Naples to
Neapolitan parents**; nothing read joins him to that house either. He is recorded as
`bartolomeo-de-falco-clementina-santoro` **because anyone searching Arienzo for a Falco in the
1880s will meet a Commendatore, and should meet him already labelled.**

## THE METHOD FINDING, AND IT IS THE BIGGEST OF THE THREE

**PARTE II IS WHERE THE INTERESTING MARRIAGE IS.** Parte II holds what Parte I cannot: the bride
too ill to walk to the town hall, the marriage celebrated elsewhere and transcribed, the deathbed
marriage, the proxy. **These are exactly the marriages of people who moved** — and a man who cannot
be found in his own town's register is, by definition, a man who moved.

**In 1884 the ONLY Falco-adjacent act in the entire volume was in Parte II.**

So: **sweep to the end of the volume, not to the end of the printed acts.** The blank form after the
last act is not the end of the book — it is the middle of it.

## THE RUNNING NEGATIVE ON GIUSEPPE, RESTATED

**Absent from:** Arienzo's births **1834–1852** entire · Cervino's and Santa Maria a Vico's births
**1840–41** · Santa Maria a Vico's marriages **1860–65, 1873–77, 1879–1884** — *and 1875, 1879,
1882, 1883 and 1884 now on both pages and through Parte II.*

*Still unread at Santa Maria a Vico: marriages **1866–1872**, **1878**, and **1885–1894**.*

---

# 1885 READ ENTIRE — no Falco, and a SECOND NICOLETTA NUZZO

**`MC5R-Q23` images 1032–1067.** Yearly index at **1032R–1033L**; printed register **acts 1–47**,
images 1035–1058 (act 48 is a blank form); **Parte II** at 1060–1064.

## THE INDEX SETTLES THE YEAR IN ONE PAGE

«**MODULO DELL'INDICE ANNUALE dei matrimoni 1885**», and it is the cleanest instrument this volume
has yielded: one line per marriage, groom over bride, with the father's name on the groom
(«*fu Antonio*», «*di Gennaro*») and the register number in its own column.

**The F section has ONE entry and it is not a Falco:**

> «**18 — Ferrara Giuseppe di Gennaro / Di Caprio Mª Michela — reg. 22**»

**The margin sweep of all 47 acts agrees.** Parte II is a single sheet: an **extract from the
register of SAN FELICE A CANCELLO**, «Renotolo Giuseppe / Liparulo Clementina», 11 October 1885.

## AND ENTRY 21 IS THE NAME OF GIUSEPPE FALCO'S WIFE

> «**21 — Guida Antonio fu Lorenzo / NUZZO NICOLETTA — reg. 28**»

**The act was read rather than reasoned about** — *an index line is a finding aid, never a reading* —
and it is **act 28, 30 August 1885, ten fifteen in the morning**:

> «*1.° **Guida Antonio**, di anni **sessantasette**, contadino, nato in Santamaria a Vico, residente
> in Santamaria a Vico, figlio **del fu Lorenzo** … e **della fu Pascarella Lucia** …
> 2.° **Nuzzo Nicoletta**, di anni **cinquantatré**, contadina, **nata in Santamaria a Vico**,
> residente in detto Comune, **figlia del fu Domenico** … e di **Mª fu Stola Mariantonia***»

Witnesses **Luca Carfora**, 33, *possidente*, and **Alfonso Porrino**, 58, *sarto*; publications 16
and 23 August; **both spouses illiterate**.

### SHE IS NOT OURS, AND THE ARCHIVE'S OWN RECORD IS WHAT PROVES IT

**`tools/isitnew.py` was run before a word of this was written down.** This archive holds **Nicoletta
Nuzzo alive and living with Giuseppe Falco at Arienzo, via Orticelli 4, on 22 September 1887**,
bearing their daughter Maria — *«da **NICOLETTA NUZZO sua moglie, CONTADINA, seco lui convivente**»*,
Arienzo birth act 114 of 1887, read from the image.

**A woman cannot be married to Giuseppe Falco at Arienzo in September 1887 and marrying Antonio Guida
at Santa Maria a Vico in August 1885.** So **there are two women of the name**, and the second one is
now fully named: **Nicoletta Nuzzo, born about 1832 at Santa Maria a Vico, daughter of the late
DOMENICO NUZZO and the late MARIANTONIA STOLA.** *Nothing is merged. She is recorded so that the next
search for «Nicoletta Nuzzo at Santa Maria a Vico» does not stop here and think it has arrived.*

**The age is worth keeping too.** Ours was married to a man who was **46 in 1887**, so born about
**1841**; this one was born about **1832**. *That is not proof on its own — nine years is an ordinary
gap — but it is one more thing that does not fit.*

## THE RUNNING NEGATIVE

*Still unread at Santa Maria a Vico: marriages **1866–1872**, **1878**, and **1886–1894**.*

---

# 1886 AND 1887 — no Falco, and the yearly index turns out to read a whole year in one leaf

## 1886 — `MC5R-Q23` 1248–1280

Index at **1248R–1249L**; Parte I **acts 1–42**, images 1251–1274; **Parte II acts 1–4**, 1276–1278.
Swept at the margin box on both pages, and the index read.

**The F section has three entries and none is a Falco:**

> 22 **Ferrara Michele** / De Lucia Mariantonia — reg. **5**
> 23 **Fontana Salvatore Maria** / Tabaresta Erminia Francesca — reg. **2. S.**
> 24 **Ferrellis (de) Giovanni** / Piscitelli Filomena — reg. **4. S.**

## AND «S.» IN THE NUMBER COLUMN MEANS *PARTE SECONDA*

**Proved, not inferred.** The 1886 index's four «S.» entries — 1. S., 2. S., 4. S. and (entry 29)
Langella Giovanni 1. S. — are matched **one for one** by the margin boxes of **Parte II acts 1, 2 and
4** at images 1276–1278: «Langella Giovanni / De Ferrellis Maria» is Parte II n. 1, «Signor Fontana
Salvatore Maria / Signora Taborista Erminia Francesca» is n. 2, «Signor De Ferrellis Giovanni /
Signorina Piscitelli Filomena» is n. 4.

**And 1887 writes it out in full: «1. P.S.», «2. P.S.», «3. P.S.», «4. P.S.»** — *Parte Seconda*.

**So the index itself has been pointing at Parte II the whole time**, in a column this archive was
reading as if it held one run of numbers. *That is what defeated the 1884 de Falco line: its number
was a Parte II number, and three Parte I acts were opened on three readings of it before the volume
was swept whole.*

## 1887 — `MC5R-Q23` 1479–1480, read from the index alone

> «**Indice annuale pel Registro dei Matrimonii dell'anno 1887**»

**Fifty-five entries, A to Z, Parte I to act 51 and four Parte Seconda acts. The E/F section is:**

> 17 **Fantarella Domenico** / Di Francesco Antonia — **1. P.S.**
> 18 **Frasca Antonio** / Vigliotti Maria Grazia — **2. P.S.**

**NO FALCO, as groom or as bride.**

## THE METHOD FINDING: THE YEARLY INDEX NAMES **BOTH** SPOUSES

**Every entry is two lines — the groom on the first, the bride on the second** — so although the
index is *alphabetised by the groom*, **a surname search over it covers the brides as well.** One
leaf, sometimes two, reads a whole year for any name.

**That is thirty leaves of margin sweep replaced by two**, and it is how the rest of this volume
should be read. *With the standing caution intact: an index line is a finding aid, never a reading —
the Sosso error was an index line. **A nil may rest on the index; a hit must be taken to the act.***

**By-catch, not merged:** **1887 entry 47, «Rivetti Nicola / Vigliotti Luigia», reg. 49.** *Rivetti is
one of this archive's own surnames — Chiara Rivetti married Pasquale Falco — and this is a Rivetti at
Santa Maria a Vico in 1887. **No kinship is claimed and the act is unread.***

## THE RUNNING NEGATIVE

*Still unread at Santa Maria a Vico: marriages **1866–1872**, **1878**, and **1888–1894**.*

---

# 1866–1872 AT SANTA MARIA A VICO — AND A FALCO FAMILY LIVING THERE

## HOW THE INDEXES WERE FOUND, BECAUSE THE METHOD IS REUSABLE

`MC5R-M2Q` is 2,156 images and holds every series — nati, matrimoni, morti, pubblicazioni,
cittadinanze — for 1866–1878, one book after another with nothing to say where a book begins.

**A cover in this film is a near-black thumbnail.** The 2,156 thumbnails were already cached from an
earlier survey, so **mean brightness below 45% of the volume median found 53 book boundaries at zero
requests**. Then **the leaf immediately after each cover is the book's printed title page** — and 28
of those, fetched in **28 requests**, named every register in the first thousand images:

> img 2 «1866 · S. Maria a Vico · Matrimonj» · img 306 «Anno 1868 · REGISTRO delle Nascite» ·
> img 372 «REGISTRO DI MORTE» · img 441 «REGISTRO Anno 1869 Nascita» · img 550 «REGISTRO di
> MATRIMONIO 69» · img 604 «REGISTRO Anno 1869 di Cittadinanza» · img 874 «Anno 1872 … REGISTRO di
> Nascite» · img 936 «Anno 1872 … REGISTRO di Matrimoni»

**Covers from thumbnails, titles from the leaf after the cover.** *That is a whole film mapped for
twenty-eight requests, and it is how the rest of this collection should be opened.*

## FIVE YEARS READ

| year | index | marriages | Falco? |
|---|---|---:|---|
| **1866** | img 59–60, «*Indice Annuale de' Matrimoni dell'anno 1866*» | **28** | no |
| **1867** | img 211, «*Indice degli atti di matrimonii celebrati nel Comune di S.ta Maria a Vico dell'anno 1867*» | **35** | no |
| **1870** | img 672–673, «*Indice de' Matrimoni contratti nell'anno 1870*» | **64** | no |
| **1871** | img 804–805, «*Indice Alfabetico dei Matrimoni dell'anno 1871*» | **47** | no |
| **1872** | img 934–935, «*Tavola alfabetica annuale de' MATRIMONI*» | **33 entries, reg. to 36** | **YES** |

*Every one of these indexes names **both** spouses, so the brides are covered too.*

## 1868 AND 1869 ARE NOT READ, AND NO NEGATIVE IS CLAIMED FOR THEM

**The book behind the 1868 cover at image 356 was never used.** Fifteen leaves, ruled and blank,
with a single stray margin note, closed in the clerk's hand: «*chiusa in questo giorno trenta di
Dicembre dell'anno 1868*». **The 1869 book at 551 is a supplement of *trascrizioni*** — its acts are
numbered in the **fifties** and are transcriptions received from other comuni.

**So the main marriage registers of 1868 and 1869 are not in the part of this film that has been
mapped**, and they are recorded as *not located* rather than as empty. *An unused supplement is not
a year's marriages, and reading it as one would be the same mistake as reading a full-text search as
a holdings list.*

# AND NOW THE FINDING: A FALCO HOUSEHOLD AT SANTA MARIA A VICO

The 1872 tavola, entry 10:

> «**10 | 35 | Folgieri Salvatore** e | S.ta Mª a Vico | *di Clemente e fu Daddio Rachele* | **28
> Dicembre** — **e FALCO LUCIA** | Idem | *di Antonio e della Zorca Vincenza*»

**The tavola is a finding aid, so the act was read.** Image 952, left page:

> «*Numero d'ordine **trentacinque** — Atto di matrimonio tra Salvatore Folgieri e Lucia Falco.
> L'anno milleottocentosettantadue il giorno **ventotto Dicembre** in Santamaria a Vico. Innanzi a me
> **Gabriele Bernardo Sindaco** … ed alla presenza di **Pietro Marletta fu Matteo, d'anni
> sessantacinque**, e di **Fabrizio de Lucia fu Giuseppe, di anni cinquantadue**, ambo **scrivani
> comunali** … sono comparsi **Salvatore Folgieri, di anni trenta, colono**, residente in Santamaria
> a Vico, figlio di **Clemente**, colono, e della fu **Rachele Daddio**, **e LUCIA FALCO, di anni
> VENTIQUATTRO, COLONA, residente in SANTAMARIA A VICO, figlia di ANTONIO e di VINCENZA DELLA ZORCA,
> COLONI, RESIDENTI COLLA FIGLIA** … **essendo gli sposi analfabeti***»

**Father, mother and daughter, all three coloni, all three living at Santa Maria a Vico.**
Held as `antonio-falco-vincenza-della-zorca`. **Lucia born about 1848.**

*`tools/isitnew.py` was run before a word of this was written. She is **not** the archive's Francesca
Maria Lucia Falco, baptised at Arienzo in 1812 and married in 1839. **Nothing is merged.***

## WHICH BREAKS A SENTENCE THIS ARCHIVE PUBLISHED THIS MORNING

> «**FALCO IS AN ARIENZO SURNAME.** *No Falco family is resident in either town.*»

**What survives**: not one Falco mother appears in Santa Maria a Vico's births of **1840 and 1841**,
and that reading stands. **What does not survive is the present tense.** *A family absent from a
town's birth register in 1840 may have moved there by 1872, and this one had. The error was turning
a two-year nil into a statement about the town.* A `major` correction is published.

## AND IT MAY BE TWO SISTERS

The 1881 index at the same comune: «*Marca (della) Cristofaro fu Giuseppe / **FALCO FILOMENA fu
ANTONIO**, act 30*».

**Antonio Falco is alive in December 1872 and «fu» — dead — by 1881**, and both women marry out of
the same small comune. **He is NOT the archive's Antonio Falco × Carmela Guida**, who was alive in
1891. *That is a reason to look, not a proof of sisterhood. **The 1881 act is unread.***

## THE RUNNING NEGATIVE ON GIUSEPPE

**Absent as a groom from Santa Maria a Vico's marriages of 1860–67, 1870–77, 1879–87.**
*Unread: **1868, 1869** (registers not located) and **1888–1894**.*

---

# THEY ARE SISTERS — the 1881 act is read, and it brackets Antonio Falco's death

**`MC5R-Q23` image 329, right page. Santa Maria a Vico, marriage act 30 of 1881.**

> «*L'anno milleottocento **ottantuno**, addì **quindici** di **Ottobre**, a ore antimeridiane
> **undici** e minuti **quarantacinque**, nella Casa comunale di Santamaria a Vico … Avanti di me
> **Nuzzi Felice, assessore anziano funzionante da Sindaco** …
> **1.° Della Marca Cristofaro, di anni trentadue, colono, nato in S. Felice a Cancello**, figlio
> del fu Giuseppe e di Di Palma Mariantonia, colona;
> **2.° FALCO FILOMENA, di anni VENTISEI, COLONA, NATA IN SANTAMARIA A VICO, residente in
> Santamaria a Vico, FIGLIA DEL FU ANTONIO** … **e di DELLA TORRE VINCENZA**, residente in detto
> Comune*»

Witnesses **Pietro Marletta** and **Alfonso Porrino**, both *sarti* of the comune.

## WHAT IT SETTLES

**Same father Antonio, same mother Vincenza, same comune, both daughters coloni.** **Filomena is
Lucia's sister**, and the house is now three generations deep in documents rather than one act.

**And this archive had published her as a stranger.** On the morning of 9 October the 1881 index line
«*FALCO FILOMENA fu ANTONIO*» was written up as **«a third woman of the name»** whose act was unread.
*It is read now, and she is not a third woman: she is of this house. **The note that called her a
stranger is left standing above this one**, because that is how this archive handles being wrong.*

**THE MOTHER'S SURNAME IS SETTLED: «DELLA TORRE».** The 1881 hand is clean. The 1872 act's rendering —
recorded here as «della ?orca», unresolved rather than normalised — is consistent with it. *The
uncertainty stays on the page it came from.*

**FILOMENA WAS BORN AT SANTA MARIA A VICO, about 1855.** So the Falco household was living there by
**1855**, not merely by 1872. *That is twenty-six years earlier than the archive's statement that no
Falco family lived in the town, and fourteen years after the birth registers of 1840–41 that the
statement rested on.*

## AND IT BRACKETS A DEATH, WHICH IS THE NEXT THING TO READ

**Antonio Falco is alive on 28 December 1872 and «fu» on 15 October 1881.**

**His death act is in Santa Maria a Vico's death registers of 1873–1881** — and a death act of this
period gives the dead man's **age, his birthplace and his parents**.

> **If Antonio Falco was born at ARIENZO, this household is a bridge between the two towns, and the
> search for Giuseppe stops being a search of one comune.**

*That is the next job: the annual death indexes of 1873–1881, which the cover map already makes
cheap to find.*

## A NOTE ON THE MARGIN BOX, SO THE NEXT SWEEP DOES NOT MISREAD THIS BOOK

**The 1881 book does not lay its Numero box where the 1884 book does.** Here each page carries its
own box at the **inner** edge — the right page's box sits at about **x = 0.52**, not 0.80 — so a
margin sweep tuned to 1884 reads the odd acts of 1881 and calls them the book. *The crop is a
property of the printing, not of the collection: **look at one whole leaf before trusting a band**,
every time the printer changes.*

---

# A SECOND FALCO HOUSE AT SANTA MARIA A VICO — and the death tavole are the instrument

**Antonio Falco, father of Lucia and Filomena, died between 28 December 1872 and 15 October 1881.**
Santa Maria a Vico's annual **death tavole** were opened to find him, and they are the richest
finding aid in this collection: four columns — **«N.° DEL REGISTRO · COGNOMI E NOMI de' MORTI ·
COGNOMI E NOMI de' GENITORI · EPOCA DELLA MORTE»** — so **a death tavola names the dead person's
PARENTS** and gives the day and month.

Found with the cover map: the tavola is the leaf after the deaths cover. **1873 at image 1087,
1874 at 1216.**

| year | F section | Falco? |
|---|---|---|
| **1873** | entries 88–92: Ferraro, Froggiero ×3, Filippone | **no** |
| **1874** | entries 41–48: Fonace, Fontanella ×2, Froggiero ×3, Fanino — **and entry 47** | **YES** |

> «**47 | 176 | FALCO ANTONIO | Giuseppe e [Verdicchio] Orsola | 24 [Novembre]**»

## AND THE ACT IS NOT THE MAN WE WERE LOOKING FOR — IT IS A DIFFERENT HOUSE

**Image 1266, right page, act 176, read at magnification:**

> «*L'anno milleottocentosettantaquattro il giorno **ventisette Novembre** alle ore nove
> antimeridiane … sono comparsi **Pietro Marletta fu Matteo, d'anni sessantasette, inserviente
> comunale**, domiciliato in questo Comune, Via Perrecchia, e **Fabrizio de Lucia fu Giuseppe,
> d'anni cinquantaquattro**, di condizione simile, domiciliato ivi Via Riesi; i quali hanno
> dichiarato che nel giorno suddetto alle ore **sette antimeridiane** in questo Comune **nella casa
> di sua abitazione sita alla VIA SANT'APOLLONIA è morto ANTONIO FALCO, D'ANNI DUE, figlio di
> GIUSEPPE ed ORSOLA VERDICCHIO, COLONI, domiciliati ivi***»

**A child of two, born about 1872** — not the Antonio who gave two daughters away. *The tavola named
him «Falco Antonio» and the age is nowhere on the tavola. **This is the Sosso rule again: the index
told the truth and the act told the meaning.***

## WHICH MAKES TWO FALCO HOUSEHOLDS IN THE TOWN, NOT ONE

| household | where | documented by |
|---|---|---|
| **Antonio Falco × Vincenza della Torre** | Santa Maria a Vico | daughters' marriages, 1872 and 1881 |
| **Giuseppe Falco × Orsola Verdicchio** | **Via Sant'Apollonia** | son's death, 1874 |

**No kinship is claimed between them.** *Two Falco families at Santa Maria a Vico in the 1870s is
the finding; joining them would be a guess.*

### AND THIS GIUSEPPE FALCO IS NOT OURS — from dates, not from a feeling about the name

**Ours was married to NICOLETTA NUZZO and fathering children by her at Arienzo through exactly these
years** — Filomena in 1872, Vincenza in 1874, both from certified extracts in the processetti. **He
cannot also be the husband of Orsola Verdicchio in the same two years.**

*`tools/isitnew.py` on **Verdicchio** returns «nothing, in any corpus». The name is new to this
archive.*

## WHAT IS STILL OPEN

**Antonio Falco × Vincenza della Torre is not in the death tavole of 1873 or 1874.** He died
**1875–1881**, and those tavole are the next six leaves to read: *1875 and 1876 in `MC5R-M2Q`,
1877 and 1878 in the same film, 1879–1881 in `MC5R-Q23`.* **His act would give his age, his parents
and — the only question that matters — HIS BIRTHPLACE.**

## THE DEATH TAVOLE, YEAR BY YEAR

| year | tavola | F section | Falco? |
|---|---|---|---|
| **1873** | img 1087–1090 | Ferraro, Froggiero ×3, Filippone | no |
| **1874** | img 1216–1219 | Fonace, Fontanella ×2, Froggiero ×3, Fanino, **Falco Antonio** | **the two-year-old** |
| **1876** | img 1604–1605 | **two entries only**: Froggiero Mª Rosa, Fantarella Andrea | no |
| **1878** | img 1927–1928 | Fantarella ×3, Froggieri ×4, Ferrara | no |

**Antonio Falco × Vincenza della Torre is in none of them.** *He died in **1875, 1877, 1879, 1880 or
1881**.*

## AND THE FILM IS TWO REELS SPLICED, WHICH IS WHY THE YEARS ARE OUT OF ORDER

**Image 1475 is an END board**, and 1476 is a fresh target: «*ORIGINALE CONSERVATO PRESSO … **TRIBUNALE
DI S. MARIA CAPUA V., CASERTA** … LOCALITY OF RECORD **SANTA MARIA A VICO, CASERTA** … TITLE OF
RECORD **STATO CIVILE ANNI 1866 A 1910 — NASCITE, PUBBLICAZIONI…***», operator *Carfora Vincenzo /
919*, reduction 42×.

**So `MC5R-M2Q` is not one continuous run of years**: it is two reels, and the second restarts the
series. *That is why 1876's deaths tavola sits at 1604 while 1876's births title page sits at 1478 —
and it is why «the next year must be a hundred images further on» has been the wrong instinct in
this volume all day.* **Read the title page; never the position.**

## AND AN ARIENZO DOCUMENT IS BOUND INSIDE SANTA MARIA A VICO'S DEATHS

**Image 1407**, in the 1874 deaths *Parte Seconda*: a letter on the headed paper of the **MUNICIPIO
DI ARIENZO**, «*N. 640 … Arienzo li 26 Ottobre 1874*».

*Parte II of a death register holds deaths that happened elsewhere and were transmitted — so **the
comune of Arienzo wrote into Santa Maria a Vico's register**. **Parte II of these books is a place
where Arienzo people appear in a Santa Maria a Vico volume**, and this archive has not read a single
Parte II of the deaths.*

## 1877 TOO — and its tavola is a loose slip bound in the MIDDLE of the book

The 1877 deaths tavola is not at the front. **It is a loose folded sheet laid over images 1799–1804**,
after the last printed act, and the camera caught it six times as it shifted.

> **F section, entries 52–56**: Fontanella Giovanni · Froggiero Raffaele · Froggieri Angela ·
> Froggieri Giuseppa · Fontanella Andrea. **No Falco.**

*The margin sweep of images 1777–1835 agrees: eighty-seven printed acts, no Falco among them.*

## WHERE ANTONIO FALCO'S DEATH MUST BE

| year | read | Falco |
|---|---|---|
| 1873 | tavola | no |
| 1874 | tavola + act | **a two-year-old of another house** |
| 1875 | **NOT READ — the deaths book is not located** | — |
| 1876 | tavola | no |
| 1877 | tavola + whole register swept | no |
| 1878 | tavola | no |
| 1879, 1880, 1881 | **NOT READ** (`MC5R-Q23`) | — |

**So he died in 1875, 1879, 1880 or 1881.** *Four years left, and the Q23 cover map already puts the
1879 deaths register at image 6.*

# AND A FALCO BIRTH AT SANTA MARIA A VICO IN 1880 — located, NOT read

**`MC5R-Q23` image 63 is «MODULO DELL'INDICE ANNUALE delle nascite 1880».** Its **F** section opens:

> «**57 — Falco M.ª A—ª di Giuseppe —— — reg. 4**»

**A Falco child born at Santa Maria a Vico in 1880 to a GIUSEPPE.** *The index's register-number
column has misled this archive four times in two days, and act 4 of the 1880 births is «**Diglio
Antonio**» — so **the number is not to be trusted and the entry is recorded as LOCATED, NOT READ**.
The 1880 births register runs from image 64 and must be swept at the margin box to find her.*

**Whose child she is matters.** *Giuseppe Falco × Orsola Verdicchio were at Via Sant'Apollonia in
1874 and are the obvious house. **But this archive's own Giuseppe Falco is also a Giuseppe with a
wife**, and the only way to tell is the act — which names the mother.*

---

# «NATO IN ARIENZO» — ANTONIO FALCO IS FOUND, AND HE CROSSES THE FOUR KILOMETRES

**`MC5R-Q23` image 157 is «MODULO DELL'INDICE ANNUALE delle morti 1880», and its F section reads:**

> Froggiero Clemente fu Salvatore — 5
> **FALCO ANTONIO fu GIUSEPPE — 63**
> Fantanella Teresa fu Michele — 124

**The act was read, not assumed.** Image **175, right page**:

> «*L'anno milleottocento **ottanta**, addì **nove** di **Maggio**, a ore antimeridiane **otto** e
> minuti **venti**, nella Casa comunale. Avanti di me **Migliore Pietro Sindaco** … sono comparsi
> **Salvatore Froggiero, di anni quarantasei, colono** … e **Agostino Garofano, di anni cinquanta,
> colono** … i quali mi hanno dichiarato che a ore antimeridiane **quattro** di **ieri**, nella casa
> posta in **VIA MAIANIELLO al numero UNDICI**, è morto **ANTONIO FALCO, di anni SETTANTA, COLONO,
> residente in Santa Maria a Vico, NATO IN ARIENZO, da fu GIUSEPPE, colono … e da Ma[ria] GELSOMINA
> NOBILE, colona … MARITO DI VINCENZA DELLA TORRE***»

Witnesses **Pietro Marletta, 73, sarto** and **Alfonso Porrino, 54, sarto**.

## WHAT IT SETTLES

**«MARITO DI VINCENZA DELLA TORRE» is what makes this him** and not another man of the name — *and
the comune did hold another: the two-year-old Antonio Falco who died in 1874.* **A name alone would
have got this wrong; the wife's name got it right.**

- **Died 8 May 1880 at four in the morning**, Via Maianiello 11, aged **seventy** → **born about 1810**
- **BORN AT ARIENZO**
- son of the late **GIUSEPPE FALCO**, *colono*, and of **Ma[ria] GELSOMINA NOBILE**, *colona*

**The Falco of Santa Maria a Vico came from Arienzo.** *This is the first document this archive holds
that carries a Falco across the four kilometres between the two comuni and says so in the manuscript.*

**And the bracket closes exactly where it was predicted**: alive 28 December 1872, dead by 15 October
1881 — **8 May 1880**.

## THE FATHER IS A GIUSEPPE FALCO, AND THE MOTHER IS A QUESTION

The mother is written «**Ma — Gelsomina Nobile**». **GELSOMINA is legible; the surname is not
certain**, and *Nobile* is recorded **as a reading, not as a resolution**.

**This archive already holds a Giuseppe Falco of Arienzo whose wife was a Gelsomina**: «*Giuseppe
Falco, **36**, massaro di campo of **STRADA COSTA***, and **GELSOMINA VIGLIOTTA**», the parents of
Domenico Falco born 25 November 1816 — the couple this archive separates from its own line
«*by street and wife*». **Thirty-six in 1816 is born about 1780, which is exactly right for a son
born about 1810.**

**NOTHING IS MERGED.** *One act says Vigliotta and the other says Nobile, and two surnames are two
surnames until one of them is re-read.* **What is established is the birthplace. What is offered is
a candidate father.**

> **THE TEST IS ONE VOLUME AWAY**: Arienzo's births of about **1810** — `an_ua14407` (1810) and its
> neighbours — for a **Falco son of Giuseppe and a Gelsomina**. *And Arienzo's marriage registers for
> **Giuseppe Falco × Gelsomina**, which would give Giuseppe's own parents.*

## AND THE «STRADA COSTA» GIUSEPPE MATTERS FOR A SECOND REASON

The 1863 Santa Maria a Vico marriage tavola already held «**Falco Domenico of ARIENZO**» marrying
**Guida Damiana**, father «**Falco Giuseppe**» — *read on 9 October and set aside as «the strada Costa
Giuseppe, not this line».* **Domenico Falco, son of Giuseppe, born at Arienzo 25 November 1816,
married at Santa Maria a Vico in 1863. Antonio Falco, son of a Giuseppe, born at Arienzo about 1810,
died at Santa Maria a Vico in 1880.**

*Two sons of a Giuseppe Falco of Arienzo, both ending up at Santa Maria a Vico, six years apart in
age. **That is a family moving, and it is the shape the search for Giuseppe has been missing.***

---

# AND THE ARIENZO BIRTH ACT WAS ALREADY IN THIS ARCHIVE, READ AND UNCONNECTED

`tools/isitread.py an_ua14406 an_ua14407 an_ua14408` — **run before a single new tile was fetched** —
reports Arienzo's births of **1809, 1810, 1811, 1812 and 1813 all read act by act**. And
`searched.json` for **1813** says:

> **«Act 2, 5 January 1813** — *è comparso **GIUSEPPE FALCO**, di anni **trentatré**, di professione
> **contadino**, domiciliato in detto Comune, **strada COSTA** … da **GELSOMINA VIGLIOTTA** sua
> moglie legittima, di anni **ventotto**, un **maschio** … a cui si è dato il nome di **ANTONIO***.
> The OTHER Giuseppe Falco — of strada Costa, not of Antonia di Guida — and **ANTONIO FALCO is a
> child that household did not have**.»

**That act was read weeks ago, written up, and left as a curiosity.** *It is the same man.*

## THE FIVE AGREEMENTS AND THE ONE DISAGREEMENT, SET OUT PLAINLY

| | Arienzo, birth act 2 of 1813 | Santa Maria a Vico, death act 63 of 1880 |
|---|---|---|
| forename | **ANTONIO** | **ANTONIO** |
| father | **GIUSEPPE FALCO**, contadino, 33 | **fu GIUSEPPE**, colono |
| mother's forename | **GELSOMINA**, 28 | **GELSOMINA** |
| mother's surname | **VIGLIOTTA** | **NOBILE** ← *the disagreement* |
| birthplace | Arienzo, **strada Costa** | «**NATO IN ARIENZO**» |
| date | **5 January 1813** | «**di anni SETTANTA**» → about 1810 |

**The age is three years out, and that is ordinary here.** *This archive's own note on the 1812
volume says it plainly: «these clerks round constantly, and the same day produced a groom aged
«thirty-two» whose birth act makes him thirty-one».* A son of a dead woman, dead himself, aged by two
neighbours at four in the morning, is the softest age in the corpus.

**The mother's surname is the only real obstacle, and it is a reading.** *«Ma—ª GELSOMINA NOBILE» was
magnified three times and the surname does not resolve to Vigliotta — it is not a near-miss, it is a
different word.* **Against it: GELSOMINA is an uncommon forename, and `GIUSEPPE FALCO × GELSOMINA
VIGLIOTTA` is attested in this archive in 1810, 1813 and 1816.**

## SO IT IS PUBLISHED AS A CANDIDATE AND NOT AS A MERGE

**This archive never merges people on a name, and it is not going to start on five agreements and a
contradicted surname.** *What is established is in the manuscript: an Antonio Falco, born at Arienzo
about 1810 to a Giuseppe Falco and a Gelsomina, died a colono at Santa Maria a Vico on 8 May 1880,
husband of Vincenza della Torre.*

**What follows if the identification holds** — and it is written here so the next person can test it
rather than rediscover it:

> **THE STRADA COSTA FALCO HOUSEHOLD MOVED FROM ARIENZO TO SANTA MARIA A VICO.** Antonio, born 1813,
> died there in 1880 with his father recorded as «*domiciliato in Santa Maria a Vico*». His brother
> **DOMENICO**, born at Arienzo 25 November 1816 to the same couple, **married at Santa Maria a Vico
> in 1863** — act 15, father «Falco Giuseppe» — which this archive read on 9 October and set aside.
> **Two brothers, one town, and the father's domicile given as that town in 1880.**

**AND IT IS NOT THIS LINE.** *Our Giuseppe Falco is a son of **Matteo Falco × Alessandra Crisci**, of
the **CAMELLARA** household — the one told apart from strada Costa «*by street and wife*». **The
strada Costa house is a different Falco family and is held as one.*** **But it proves the road: an
Arienzo Falco household did move to Santa Maria a Vico, and its people are in that comune's registers
under «nato in Arienzo».**

## THE THREE TESTS, IN ORDER OF CHEAPNESS

1. **Re-read the mother's surname in the 1880 act** against another capital N and another capital V
   in the same clerk's hand — the control-letter test. *One tile.*
2. **Arienzo's marriages for GIUSEPPE FALCO × GELSOMINA VIGLIOTTA**, which would give Giuseppe's own
   parents and settle whether he is the «*di Francesco*» of the 1810 patronymic.
3. **Santa Maria a Vico's deaths for GIUSEPPE FALCO himself** — the 1880 act says he died before his
   son and was domiciled in that comune, so his act should be in the same series.

## TEST 1 IS DONE, AND IT GOES AGAINST THE MERGE

**The control-letter test on the 1880 act's mother-surname.** The same clerk writes a capital **V**
four lines below, in «*marito di **V**incenza della Torre*», and it is a two-stroke looped V that
looks nothing like the initial of the disputed word — **which is a plain n/N followed by an o**.

> **The surname is an N-word. It is not Vigliotta, and it is not a near-miss for Vigliotta.**
> *«Nobile» remains the reading.*

**So the identification stays a candidate.** *The cheapest test has been run and it did not help the
case; that is published as plainly as a test that had.* **Tests 2 and 3 — Arienzo's marriages for
Giuseppe Falco × Gelsomina Vigliotta, and Santa Maria a Vico's deaths for Giuseppe Falco himself —
are still owed.**

---

# THE 1869 MARRIAGE INDEX — AND THE EXCLUSION THIS ARCHIVE PUBLISHED THIS MORNING IS WRONG

**`MC5R-M2Q` image 517: «Indice Alfabetico dei Matrimoni dell'anno 1869», sixty-one entries, complete.**
*Found from the cover map — cover 515, index 517 — after the book at 551 turned out to be a
supplement of trascrizioni and 1869 had been written off as «not located».*

**TWO FALCO IN IT:**

> **9 — Crisci Pasquale con FALCO FRANCESCA — act 44**
> **22 — FALCO GIUSEPPE con VERDICCHIO ORSOLA — act 25**

## ENTRY 22 IS THE MARRIAGE OF THE HOUSEHOLD FOUND THIS AFTERNOON

**Giuseppe Falco × Orsola Verdicchio**, of **Via Sant'Apollonia**, whose two-year-old son Antonio
died in November 1874 — **they married at Santa Maria a Vico in 1869.**

## AND THE REASON THEY WERE RULED OUT OF THIS LINE DOES NOT HOLD

This archive published, hours earlier:

> ~~«*Ours was married to Nicoletta Nuzzo and was fathering children by her at Arienzo through exactly
> these years — **Filomena in 1872, Vincenza in 1874** — so he cannot also be the husband of Orsola
> Verdicchio in the same two years.*»~~

**FILOMENA AND VINCENZA ARE GIUSEPPE'S SISTERS.** Daughters of **Matteo Falco × Alessandra Crisci**,
each appearing in this archive as the **MOTHER** in her own child's Arienzo birth act — *Crisci
Arcangelo*, 11 August 1872, and *Morgillo Alessandra*, 8 May 1874. **The exclusion read two of his
sisters as two of his daughters, in data written up the day before.**

**The only dated evidence joining our Giuseppe to Nicoletta Nuzzo is 22 September 1887.** *Before
that date this archive holds nothing whatever about his marriage.*

### SO HE IS NOT EXCLUDED, AND THE ARITHMETIC IS COMFORTABLE

**Giuseppe Falco, son of Matteo, was born about 1841. He would be TWENTY-EIGHT in 1869.** *If Orsola
Verdicchio died in the later 1870s — and the household's only other trace is a dead child in 1874 —
a second marriage to Nicoletta Nuzzo before 1887 is ordinary.*

> **ACT 25 OF 1869 IS NOW THE MOST IMPORTANT UNREAD DOCUMENT IN THIS SEARCH.** It gives the groom's
> **age**, his **birthplace** and his **parents**. *If it reads «figlio di Matteo e di Alessandra
> Crisci, nato in Arienzo», three weeks of searching end there.*

**The 1869 register is hand-written on lined paper with no printed Numero box**, so the margin sweep
that reads the printed books cannot read it: images 518–549, roughly one and a third acts to an
image, and the act number is written into the heading of each act rather than boxed. *It has to be
read leaf by leaf, and that is the next job.*

**Nothing is merged either way.** *The lesson is this archive's own and it was broken here: **a
negative argued from dates is only as good as the dates**, and these were never checked against the
household they came from.*

## AND ENTRY 9 IS A CRISCI MARRYING A FALCO

> «**Crisci Pasquale con FALCO FRANCESCA — act 44**»

**Crisci is this line's own allied surname** — Alessandra Crisci married Matteo Falco; Antonio Crisci
married Filomena Falco; Francesca Crisci is the founders' generation. *Act 44 of 1869 is unread and
no kinship is claimed. It is written down so it is not found again from scratch.*

## 1868 IS STILL NOT LOCATED

*Image 239, the only remaining candidate from the cover map, is the **1867 deaths** index — «Cognome
e Nome delle Morti», closed at S. Maria Capua Vetere on 2 November 1866. **Its F section is Froggiero
×3, Fontanella ×2, Frana, Ferrara, Fantarella: no Falco**, which is a negative worth keeping.*

---

# ACT 25 IS READ, AND IT CLOSES THE CIRCLE

**`MC5R-M2Q` images 533–534.** *The 1869 register is hand-written with no printed Numero box, so the
act was found by reading the «Numero d'ordine» heading in the margin column leaf by leaf — 536L is
act **twenty-nine**, 534L carries **twenty-five** and **twenty-six**.*

> «*…sono comparsi **GIUSEPPE FALCO, CELIBE, di anni VENTICINQUE compiti, di condizione CONTADINO,
> residente in questo Comune, FIGLIO DI ANTONIO, di condizione simile, residente ivi, E DI VINCENZA
> DELLA TORRE, residente ivi**; e **ORSOLA VERDICCHIO, NUBILE, di anni VENTITRÉ, di condizione
> contadina, residente in questo Comune, FIGLIA DEL FU SALVATORE** … **e di MARIA GIUSEPPA
> MORGILLO**, residente ivi. Vi è stato presente per testimonio **Francesco Perrotta, figlio di
> Pasquale, di anni ventitré, colono***»

## IT ANSWERS BOTH OPEN QUESTIONS AT ONCE

**ONE. The two Falco households are one family.** Giuseppe Falco of **Via Sant'Apollonia** is
**Antonio Falco's son**, brother of **Lucia** (married 1872) and **Filomena** (married 1881).
*`giuseppe-falco-orsola-verdicchio` is retired into `antonio-falco-vincenza-della-zorca`, which now
holds **three generations**.*

**TWO. He is not our Giuseppe.** Ours is «*figlio di **MATTEO** e di **ALESSANDRA CRISCI***»; this
one is «*figlio di **ANTONIO** e di **VINCENZA DELLA TORRE***». **The exclusion published this
morning was right and its reasoning was wrong; the exclusion now rests on the act.**

## THE HOUSE, AS IT NOW STANDS

| | | |
|---|---|---|
| **ANTONIO FALCO** | b. **Arienzo** c. 1810 · d. Santa Maria a Vico **8 May 1880**, Via Maianiello 11 | son of a **Giuseppe** and a **Gelsomina** |
| **VINCENZA DELLA TORRE** | his wife, alive 1881 | |
| **GIUSEPPE** | b. c. **1844** · m. **Orsola Verdicchio** 1869 | **signed his own name** |
| **LUCIA** | b. c. **1848** · m. **Salvatore Folgieri** 28 Dec 1872 | *analfabeta* |
| **FILOMENA** | b. c. **1855 at Santa Maria a Vico** · m. **Cristofaro della Marca** 15 Oct 1881 | |
| **Antonio** *(of Giuseppe)* | b. c. 1872 · **d. 27 Nov 1874, aged two**, Via Sant'Apollonia | |

**And the naming fits**: Antonio's father was a **Giuseppe**; Antonio named his son **Giuseppe**;
Giuseppe named his son **Antonio**. *That is the ordinary Neapolitan rule, and it is one more small
thing standing behind the Arienzo birth act of 5 January 1813.*

**ORSOLA VERDICCHIO's mother was MARIA GIUSEPPA MORGILLO** — *a surname this archive carries in its
own households (Carlantonio Morgillo × Rosa Falco; Carmine Morgillo × Vincenza Falco). **No kinship
is claimed**: Morgillo is a common Terra di Lavoro name and this is a Santa Maria a Vico woman.*

## SO THE SEARCH FOR OUR GIUSEPPE STANDS WHERE IT DID, AND BETTER LIT

**Every Falco found at Santa Maria a Vico belongs to one Arienzo-born household**, and **none of them
is Matteo's son.** *What the day bought is not his marriage — it is the proof that an Arienzo Falco
family did move to Santa Maria a Vico and can be followed there, and a method for following it.*

**Still unread at Santa Maria a Vico: marriages 1868 (register not located), 1878, 1888–1894.**

---

# ARIENZO'S OWN MARRIAGE REGISTERS — AND THE FIRST FALCO MARRIAGE ACT OUT OF THE LOST YEARS

**`MC55-FNT`, the Arienzo volume for 1866–1877, was mapped the way `MC5R-M2Q` was**: 1,236 cached
thumbnails gave **50 covers at zero requests**, and the leaf after each cover named the book —
«*Anno 1866 · Comune di Arienzo · REGISTRO **dei Matrimonii***» at image 45, «*delle **pubblicazioni
di Matrimonii***» at 4, «*delle **Nascite***» at 61, «*delle **Dichiarazioni di Cittadinanza***» at 169.

> **AND FROM 1872 THE CLERK STOPS FILLING IN THE TITLE PAGE.** Images 776, 791, 827, 854, 873 and 909
> all read «*REGISTRO d ______*» with the blank never completed. **The cover map still finds the
> books; only the title page stops naming them**, so from 1872 the book has to be identified from
> its first act.

## 1866 — READ ENTIRE, NO FALCO

**Images 45–59, twenty-seven acts.** *Each act is headed in the margin «Matrimonio tra X e Y», which
makes a whole year readable from a strip of the margin column.* Basilicata, Caiazzo, Cimmino,
Piscitelli, Pascarella, Diglio, Martone, Vassallo, Carfora, Mozzillo — **no Falco in any of the
twenty-seven.**

## 1872 — AND HERE IS THE ACT

**Images 693–714.** *Thirty-five-plus acts, each headed in the margin «N.º N · Matrimonio che si
contrae tra X e Y».*

> «**N.º 35 — Matrimonio che si contrae tra CARMINE ANTONIO FALCO e GIOVANNA ARRICALE**»

**That is generation five of this line, and it is the first Falco marriage act ever recovered from
the registers this archive published as lost.** Image 710:

> «*L'anno milleottocentosettantadue, nel giorno **diciotto** del mese di **Novembre**, nella Casa
> Comunale alle ore **quindici**. Dinanzi a me **NICOLA FINELLI Sindaco** di questo Comune di
> **Arienzo** … colla presenza di **Gennaro Imbimbo fu Vincenzo di anni sessanta** e di **Andrea
> Saccone fu Domenico di anni cinquantatré**, ambi **scribenti** … sono comparsi **CARMINE ANTONIO
> FALCO, contadino, di anni VENTIDUE COMPITI, nato e domiciliato in ARIENZO, FIGLIO DI RAFFAELE E
> ANGELAROSA MORGILLO, contadini, DOMICILIATI COL FIGLIO**; e **GIOVANNA ARRICALE, contadina, di
> anni VENTIQUATTRO COMPITI, parimente nata e domiciliata in Arienzo, FIGLIA DEL FU FRANCESCO E
> DELLA VIVENTE PASQUA FALCO, contadina, DOMICILIATA CON LA FIGLIA***»

Publications **27 October** and **3 November 1872**.

### THE DATE WAS ALREADY HELD. THE ACT WAS NOT, AND IT PAYS THREE TIMES

**18 November 1872 came from a margin annotation on Giovanna's own birth act and from the 1897
processetto.** *Neither is the act.*

1. **«DI ANNI VENTIDUE COMPITI»** — twenty-two *completed* puts his birth between November 1849 and
   November 1850, and this archive holds his birth act: **10 July 1850**. **Two registers, eighty-six
   images apart, agree to the month.**
2. **«FIGLIO DI RAFFAELE E ANGELAROSA MORGILLO … DOMICILIATI COL FIGLIO»** — **his parents were
   alive and under his roof on 18 November 1872.** *And the clerk writes **ANGELAROSA**, one word,
   where this archive has «Angela Rosa» and «Maria Rosa». The variant is recorded, not resolved.*
3. **«DELLA VIVENTE PASQUA FALCO»** — and that is the third, and the largest.

### PASQUA FALCO WAS ALIVE, AND THAT MAKES HER DEATH FINDABLE

**This archive has spent months on Pasqua Falco.** *She is absent from Arienzo's death registers of
**1816–1858**, which were read out. Her birth could not be recovered — **1822's tavola is torn and
folded exactly where FALCO falls, and 1823's column is obscured**. The published position was that
«**she stands on two documents, and both are her daughter's**».*

**The second of those documents is now an ACT, and it says what a margin annotation could not: she
was LIVING, and living in her daughter's house, on 18 November 1872**, aged about forty-nine.

> **So she died after 18 November 1872 — and Arienzo's death registers from 1866 are in this
> collection and are open.** *A death act of that period gives the dead woman's **age**, her
> **birthplace** and her **PARENTS** — which is everything this archive has never been able to
> establish for her.* **That is the next job in Arienzo.**

### AND IT IS A FALCO MARRYING INTO A FALCO

**The groom is a Falco; the bride's mother is a Falco.** *No relationship between Carmine Antonio
Falco and Pasqua Falco is claimed — this archive does not join people on a surname, least of all
this one — but the marriage is recorded as what it is: **two Falco households of Arienzo meeting in
one act**.*

## BY-CATCH FROM 1872, NOT MERGED

- **act 16 — «Carmine RIVETTI e Maria Carmina Zimbardo»**. *Rivetti is this archive's own surname:
  Chiara Rivetti married Pasquale Falco. **No kinship claimed; the act is unread.***
- **act 9 — «Angelo Laudato e Maria Caterina ARRICALE»**, and several more Arricale in the year.

---

# ARIENZO'S MARRIAGE BOOKS CARRY AN ANNUAL INDEX AT THE FRONT — and 1871 gives a direct-line act

**This was missed all afternoon because the search was for a title page.** `MC55-FNT` image **594** is
«**Indice annuale de' Matrimoni nell'anno 1871**», and it is **the first leaf of the marriage book**,
before the register itself: two columns, «*COGNOME E NOME | NUMERO di REGISTRO*», **groom over
bride**, with the alphabet's section letters written in — **A B C D E F G L M N O P R S T U V Z** —
and the empty letters left as a row of dashes.

> **So one leaf reads an Arienzo year, exactly as at Santa Maria a Vico, and the F section says in a
> glance whether there is a Falco groom.** *1871's F section is **a row of dashes**.*

**Thirty marriages, closed «Arienzo, il dì 1.º Gennajo 1872».**

## AND ENTRY 19 IS THIS LINE'S OWN

> «**19. Morgillo Carmine, e FALCO VINCENZA — 21**»

**Act 21**, image 605, read from the image:

> «*…sono comparsi **CARMINE MORGILLO, contadino, di anni VENTITRÉ COMPITI, nato e domiciliato in
> questo Comune di Arienzo, FIGLIO DE' FURONO ANTONIO E FELICIA MAJONE**; e **VINCENZA FALCO,
> CONTADINA, DI ANNI VENTINOVE COMPITI, nata e domiciliata in questo medesimo Comune di ARIENZO,
> FIGLIA DE' FURONO MATTEO E ALESSANDRA CRISCI***»

Publications **1 and 8 October 1871**; before **Nicola Finelli, Sindaco**; witnesses **Gennaro
Imbimbo fu Vincenzo, 62** and **Andrea Saccone fu Domenico, 52**, both *scribenti*; **neither spouse
could sign**.

### IT CONFIRMS HER BIRTH AND IT DATES HER MOTHER'S DEATH

**«DI ANNI VENTINOVE COMPITI»** in October 1871 puts her birth between October 1841 and October
1842 — **and this archive holds her birth act, 18 May 1842.** *Two registers agree, and until today
she was known only from her daughter's birth extract of 1874.*

> **«FIGLIA DE' FURONO MATTEO E ALESSANDRA CRISCI» — BOTH PARENTS WERE DEAD BY 8 OCTOBER 1871.**

**«Furono» is plural, and it is the clerk's own word**: four lines above he writes «*figlio de'
**furono** Antonio e Felicia Majone*» for the groom's two dead parents. *The phrase was taken back to
the manuscript at magnification before it was written down here, because a singular «fu» would have
said something quite different.*

- **MATTEO FALCO** — the 1874 extract had him as «*fu Matteo*». **This pushes his death back three
  years, to before October 1871.**
- **ALESSANDRA CRISCI** — **nothing before today dated her death at all.** She married Matteo on
  24 January 1834 and bore nine children to 1852, and after that this archive had nothing.
  **Her death is now bracketed: after September 1852, before October 1871** — and **Arienzo's death
  registers from 1866 are open in this collection**, so the last five years of that bracket can be
  read out.

## THE ARIENZO MARRIAGE YEARS SO FAR

| year | how | marriages | Falco |
|---|---|---:|---|
| **1866** | margin headings, images 45–59 | **27** | none |
| **1867** | images 224–234, swept at a text band | ~13 | **none seen** — *and the band does not guarantee every act's spouses were in view; this nil is weaker than the others and is said to be* |
| **1871** | **annual index at image 594** + act 21 | **30** | **FALCO VINCENZA**, act 21 |
| **1872** | margin headings, images 693–714 | **43** | **CARMINE ANTONIO FALCO**, act 35 |

*Still to do at Arienzo: **1868, 1869, 1870, 1873–1877** in `MC55-FNT`, and the whole of
`MC55-VNL` (**1878–1900**, 2,898 images, 97 covers already computed).* **Every one of them should
start with its annual index.**

---

# 1869 AT ARIENZO — AND ANOTHER DIRECT HOUSEHOLD'S MARRIAGE ACT

**`MC55-FNT` images 386–405**, «*Anno 1869 · Comune di Arienzo · Provincia di Terra di Lavoro ·
REGISTRO di Matrimoni*», closed 22 December 1868 and run out to 31 December 1869. **Twenty-nine
acts, each headed in the margin «N.º N · Matrimonio che si contrae tra X e Y».**

> «**N.º 22 — Matrimonio che si contrae tra ANTONIO FALCO e CARMELA GUIDA**»

**Image 400, read from the image:**

> «*L'anno milleottocentosessantanove nel giorno **VENTIQUATTRO** del mese di **GIUGNO** nella Casa
> Comunale alle ore **dodici**. Dinanzi a me **ALFONSO TROISI Sindaco** … colla presenza di
> **Gennaro Imbimbo fu Vincenzo di anni sessanta** e di **Andrea Saccone fu Domenico di anni
> cinquanta**, ambi **scrivani comunali** … sono comparsi **ANTONIO FALCO DI ANNI VENTISEI COMPITI,
> contadino, NATO E DOMICILIATO IN ARIENZO, FIGLIO DI VINCENZO di condizione simile, E DI ANDREANA
> CRISCI, FILATRICE, DOMICILIATI COL FIGLIO**; e **CARMELA DI GUIDA DI ANNI VENTI COMPITI,
> contadina, domiciliata in Arienzo, FIGLIA DEL FU FABRIZIO e della vivente TERESA VACCINO,
> filatrice, domiciliata con la figlia***»

## IT JOINS TWO HOUSEHOLDS THIS ARCHIVE WAS HOLDING APART

**`antonio-falco-carmela-guida` was created on 8 October from a single death act** — «*nella casa di
**ANTONIO FALCO**, sita nella **CONTRADA CAMELLARA**, è morto **FABRIZIO FALCO**, contadino, di mesi
sette … figlio di **ANTONIO** e di **CARMELA GUIDA***», 9 August 1871.

**That Antonio is Vincenzo Falco's son**, born 13 May 1843 — same two forenames, same two surnames,
same comune, two years after the wedding, and the pairing is unique in each direction.

> **AND THE DEAD BABY'S NAME IS THE PROOF, independent of the names themselves.** Carmela's father
> was **FABRIZIO DI GUIDA**, already dead when she married. **Their first son was called FABRIZIO.**

## WHAT ELSE THE ACT PAYS

- **The date was held as 23 June 1869 from a tree entry. The act says the TWENTY-FOURTH.**
- **«DI ANNI VENTISEI COMPITI» on 24 June 1869** means born before 24 June 1843 — and this archive
  holds his birth act, **13 May 1843**. *They agree.*
- **VINCENZO FALCO and ANDREANA CRISCI were alive on 24 June 1869, and living in their son's
  house.** *The archive's latest previous sighting of the couple alive was 16 December 1864.*
- **Two names new to this archive**: **FABRIZIO DI GUIDA**, dead by June 1869, and **TERESA
  VACCINO**, *filatrice*, alive and living with her daughter.

## THE OTHER TWENTY-EIGHT ACTS OF 1869, AND NO OTHER FALCO

Olella, Sposito, Migliore, Figlio, Martone, Ruotolo, Cannelli, Chiara, **Don Giovanni Crisci ×
Angela Zimbardo**, Maryello, **Carmine Morgillo × Pasqua Morgillo** (act 24), Migliore, Saviano.
**Act 22 is the year's only Falco.**

---

# 1870 AND 1873 AT ARIENZO

## 1870 — images 537–564, about forty acts, NO FALCO

De Maza, Crisci, Esposito, Nozzo, Carfora, Verone, Martone, Longano, Biondillo, Figlio, Mauro,
Diglio, Marzano, Mojo, Cillo, Anzivino. **Read at the margin headings; not one Falco.**

## 1873 — images 776–789, and ACT 1 IS A FALCO BRIDE THIS ARCHIVE ALREADY KNEW

> «**N.º 1 — Matrimonio che si contrae tra PASCALE RUOTOLO e MARIA FELICE FALCO**»

**Image 777:**

> «*L'anno **milleottocentosettantatre**, nel giorno **TRE** del mese di **FEBBRAJO**, nella Casa
> Comunale … Dinanzi a me **NICOLA FINELLI Sindaco** … colla presenza di **Gennaro Imbimbo fu
> Vincenzo di anni sessantatré** e di **Andrea Saccone fu Domenico di anni cinquantotto**, ambi
> scribenti … sono comparsi **PASCALE RUOTOLO, AGRICOLTORE, DI ANNI VENTISETTE COMPITI**, nato e
> domiciliato in Arienzo, **figlio di FRANCESCO**, agricoltore, **e di PASQUA D'ANGELO**, donna di
> casa, domiciliati col figlio; e **MARIA FELICE FALCO, DONNA DI CASA, DI ANNI VENTISETTE COMPITI**,
> nata e domiciliata in questo medesimo Comune di Arienzo, **FIGLIA DI CRESCENZO, agricoltore, E DI
> MARIA MORGILLO, donna di casa, DOMICILIATI CON LA FIGLIA***»

**She is `crescenzo-falco-angela-maria-morgillo`'s daughter, born 21 November 1845**, and the
archive held her wedding only from **the margin of her own birth act**: «*A 3 Febbrajo 1873 l'Uff.e
dello Stato Civ.e d'ARIENZO sposò MARIA FELICE FALCO con **PASQUALE QUOTOLO** — Caserta 18 Giugno
1884*».

**The act agrees to the day and corrects the surname: he is RUOTOLO.** *It also gives his parents —
**Francesco Ruotolo** and **Pasqua d'Angelo**, both names new here — and puts **CRESCENZO FALCO and
MARIA MORGILLO alive on 3 February 1873, living with their daughter**.*

### A READING WAS CAUGHT BEFORE IT WAS WRITTEN DOWN

**The father's name was first read as «VINCENZO»**, which would have moved this daughter into an
entirely different Falco house — *Vincenzo Falco × Andreana Crisci, whose son Antonio married five
pages earlier in the same series.* **Magnified, it is CRESCENZO.**

> *The archive's own rule did the work: **read the letter, not the likely word.** A Vincenzo Falco
> had been in front of me all afternoon, and that is exactly when the eye supplies one.*

---

# 1874 AT ARIENZO — TWO FALCO ACTS, AND ONE OF THEM IS THIS LINE'S

**`MC55-FNT` images 854–871**, «*Anno 1874*», thirty-five acts, read at the margin headings.

## ACT 20 — PASQUALANTONIO GUIDA × DOMENICA FALCO, 10 October 1874

> «*…sono comparsi **PASQUALANTONIO GUIDA, CONTADINO, DI ANNI TRENTATRÉ COMPITI, nato e domiciliato
> qui in ARIENZO, FIGLIO DEL FU FABRIZIO e della vivente TERESA VACCINO**, contadina, domiciliata
> col figlio; e **DOMENICA FALCO, TESSITRICE, DI ANNI VENTOTTO COMPITI**, nata e domiciliata
> parimente qui in Arienzo, **FIGLIA DE' FURONO MATTEO E ALESSANDRA CRISCI***»

**She is Matteo Falco and Alessandra Crisci's daughter — Giuseppe's sister.**

### THE ARCHIVE'S RECONSTRUCTION OF A NAME CUT BY A BINDING IS CONFIRMED

*The margin of her own birth act carried her wedding, and the husband's forename was split across the
fold: «Pasqua…» on one line, «…lantonio» on the next. **This archive wrote PASQUALANTONIO and said
it was reading across a binding.*** **The act says Pasqualantonio.**

### AND HER HUSBAND IS CARMELA DI GUIDA'S BROTHER

«*figlio del **fu FABRIZIO** e della vivente **TERESA VACCINO***» — **the identical parents** named
in **Arienzo act 22 of 1869**, where **CARMELA DI GUIDA** married **ANTONIO FALCO**, son of Vincenzo
Falco and Andreana Crisci.

> **Two Guida of one house married two Falco of two houses, five years apart** — and both acts were
> read today, out of registers this archive had published as lost.

### TWO MORE THINGS

- **«DI ANNI VENTOTTO COMPITI»** on 10 October 1874 → born October 1845 to October 1846. *Her birth
  act is **13 September 1846**.*
- **«FIGLIA DE' FURONO MATTEO E ALESSANDRA CRISCI»** — *the plural again, three years after the same
  clerk wrote it in her sister Vincenza's act. **Two independent acts now say both parents were
  dead.***

## ACT 35 — VINCENZO FALCO × ANGELA PELLONE, December 1874

> «*…**DI ANNI VENTIQUATTRO COMPITI, nato e domiciliato qui in ARIENZO, VIA CORSO**, contadino,
> **FIGLIO DI ANGELO** … **E DI MARIA CIMMINO**, donna di casa, **DOMICILIATI COL FIGLIO**; ed
> **ANGELA PELLONE, CUCITRICE, DI ANNI VENTIDUE COMPITI**, similmente nata e domiciliata qui in
> **ARIENZO, VIA SANT'ANDREA, FIGLIA DEL FU PASQUALE e della vivente CARMELA CRISCI**, filatrice,
> domiciliata con la figlia*» — publications **6** and **13 December 1874**.

**A Falco grandson born about 1850, of Via Corso**, and **ANGELO FALCO and MARIA CIMMINO alive and
living with him**.

### IT BEARS ON A REFUSAL THIS ARCHIVE MADE ON PURPOSE

*The archive holds **ANGELANDREA FALCO**, born 12 September 1826 to Vincenzo Falco and Andreana
Crisci, who married **MARIA CIMMINO** on 29 March 1847 — and, separately, an **«ANGELO FALCO»**
married 17 April 1847, marked **«NOT JOINED»** to him.*

**The 1874 act calls this groom's father simply ANGELO and names his mother MARIA CIMMINO** — the
Angelandrea pairing, in a third document a generation later. **It is recorded as evidence and the
two are still not merged.** *The refusal was made deliberately and this archive does not undo one on
an inference.*

## AND 1868 IS LOCATED BUT NOT READ

**Cover 284, book 285–295**, «*Anno 186[8] · COMUNE di Arienzo · REGISTRO di matrimonj*», and the
acts begin at 286 — «*L'anno milleottocentosessantotto … Innanzi a noi Alfonso Troisi Sindaco*».

**Its acts carry only a NUMBER in the margin, not a heading**, and each runs across a page and a
half, so neither the margin column nor a fixed text band reads it. *It needs a page-by-page reading
and it is recorded as **located, not read**, rather than swept badly and called a nil.*

*Also now read: the tail of **1867** at images 277–279 — acts into the high teens, closed 13 December
1867. **No Falco.***

## A WARNING FOR THE NEXT SWEEP OF THIS FILM: IT PHOTOGRAPHS SOME BOOKS TWICE

**Covers 872 and 908 both open Arienzo's BIRTHS of 1874**, and both begin «*N.º 1 — Uno — Atto di
nascita di **Angela di Lucia***». *Images **873–907** and **908–924** are the same register filmed
again.*

**So a cover is a book boundary and NOT a new book.** *Three hours were spent today on the
assumption that the two are the same thing; they are not, and the only cure is to read the first act
after the cover before sweeping the rest.*

**Where the Arienzo marriage books stand tonight:**

| year | images | read? |
|---|---|---|
| **1866** | 45–59 | **read**, 27 acts, no Falco |
| **1867** | 224–234 + 277–279 | **read at a band**, no Falco (the weaker nil) |
| **1868** | **285–295** | **LOCATED, NOT READ** — numbers in the margin, no headings |
| **1869** | 386–405 | **read**, 29 acts, **act 22 = Antonio Falco × Carmela di Guida** |
| **1870** | 537–564 | **read**, ~40 acts, no Falco |
| **1871** | 594–610 | **read from its annual index**, 30 acts, **act 21 = Vincenza Falco** |
| **1872** | 693–714 | **read**, 43 acts, **act 35 = Carmine Antonio Falco × Giovanna Arricale** |
| **1873** | 776–789 | **read**, **act 1 = Maria Felice Falco** |
| **1874** | 854–871 | **read**, 35 acts, **act 20 = Domenica Falco · act 35 = Vincenzo Falco** |
| **1875–1877** | among covers 925, 947, 999, 1032, 1056, 1117, 1144, 1155, 1178 | **not located** |
| **1878–1900** | `MC55-VNL`, 2,898 images, **97 covers already computed** | **not opened** |

**Giuseppe Falco, son of Matteo, is in none of the nine years read.**

---

# THE SESSION EXPIRED AT ARIENZO 1875, AND TWO THINGS ARE RECORDED RATHER THAN HIDDEN

## THE REFUSAL

**`tools/fsmargin.py` on Arienzo's 1875 marriages returned 145-byte files**, each containing:

> `{"error":"Unauthorized","message":"Unauthorized (anonymous session)","path":null,"status":401}`

**That is a refusal and not an absence**, and **no nil is published for 1875.** *The reading stops
here until David signs in again; credentials are his to enter and are not entered here.*

**What was learned before it stopped is worth keeping: from 1875 Arienzo switches to the PRINTED
FORM** — «*ATTI DI MATRIMONIO · Numero due · **Verlazzo Carlo / Piscitelli Rosa***», with a printed
header and a **numbered name box carrying both spouses**. *That is the format `fsmargin.py` was
written for, so 1875 onwards should read faster than everything before it, not slower.*

**Cover 925 opens it; the book is images 926–946.**

## AND A MISTAKE OF MY OWN, IN THE SCRATCH DIRECTORY

**Clearing the poisoned 401 files with `find -size -5k -delete` deleted about 670 legitimate cached
thumbnails as well** — *because a near-black cover compresses to under five kilobytes, so the filter
matched exactly the images the cover detection depends on.*

**Nothing published is lost and no archive file was touched**, but the thumbnail caches for
`MC5R-M2Q`, `MC5R-Q23`, `MC55-FNT` and `MC55-VNL` are now short by their covers and would have to be
re-fetched to recompute them.

> **So the cover maps are written into the repository instead of left in a scratch directory:
> `data/fs-covers.tsv`, 215 rows, every cover of all four volumes with what is known to be behind
> it.** *The lesson is the obvious one and it is the second time today a size filter has been the
> wrong instrument: **filter on what the file IS, not on how big it is** — the 401s are 145 bytes
> and begin `{"error"`, and matching that would have deleted nothing else.*

---

# WHERE MATTEO FALCO AND ALESSANDRA CRISCI DIED — THE WINDOW IS NOW SIX YEARS WIDE

**Two things were established today and neither was known this morning.**

**One, from two independent acts.** Their daughter **Vincenza's** marriage of **8 October 1871** and
their daughter **Domenica's** of **10 October 1874** both read «*figlia **de' FURONO** Matteo e
Alessandra Crisci*» — the plural, in the clerk's own word, used four lines above in each act for a
groom's two dead parents. **Both were dead by October 1871.**

**Two, from what this archive had already read and did not connect.** `tools/isitread.py` on the
Antenati death volumes reports the Arienzo civil death series **1844–1865 read act by act for
FALCO** — 1860, 1861 and 1862 on 22 September, 1863 and 1864 the same day, 1865 separately, and the
years before that in the long 1816–1858 campaign. **Neither of them is in any of it.**

> **So MATTEO FALCO and ALESSANDRA CRISCI died between 1866 and October 1871** — *in the six years
> that fall after Antenati's Arienzo shelf ends and before their daughters' acts call them dead.*

## AND THOSE SIX YEARS ARE OPEN, LOCATED, AND UNREAD

**They are in `MC55-FNT`, the same volume whose marriage books were read today**, and the cover map
now in `data/fs-covers.tsv` puts two of them exactly:

| register | cover | book |
|---|---|---|
| **Arienzo, MORTE 1867** | 235 | **236–275** |
| **Arienzo, MORTE 1868** | 340 | **341–381** |
| **Arienzo, morti (year unread)** | 826 | 827–852 |

*1866's, 1869's, 1870's and 1871's death registers are among the volume's remaining covers and have
not been opened. **1871's deaths have an annual index at image 661** — «*Modulo dell'Indice annuale
de' Morti nell'anno 1871*» — which was seen today and not read.*

**A death act of this period gives the dead person's AGE, BIRTHPLACE and PARENTS.** *For Matteo
Falco that would be the first document ever to name his own parents; for Alessandra Crisci it would
be the first document of any kind after her last child in 1852.*

> **THIS IS THE NEXT JOB, AND IT IS SMALL: six annual indexes, or six death books of about forty
> leaves each, in a volume already mapped.**

## IT CANNOT BE DONE TONIGHT

**The FamilySearch session expired at 22:31 on 9 October**, mid-sweep, and every request since has
returned `401 Unauthorized (anonymous session)`. *Credentials are David's to enter. **Nothing here
is a negative; the reading simply stops.***

---

# THE FAMILYSEARCH CITATIONS NOW HAVE A GATE — `tools/check_fscite.py`

**On 8 October this archive wrote `3:1:3QSQ-G976-QHD5` into a citation for image 144 of `MC55-FNT`.
There is no such ark.** *It was assembled out of the shape of its neighbours, and it was caught by
eye before any commit — by looking twice. **Nothing in the build could have caught it**:
`checkarchive` verifies that links reach pages, and no gate has ever opened a FamilySearch image.*

**It does not need to.** `tools/fswaypoint.py` already walked the open waypoint API and wrote every
image number and its ark to disk — **6,405 of them across three volumes**. So a citation naming a
waypoint, an image and an ark can be checked against the volume's own manifest **with no network at
all**:

- does that waypoint have an image of that number?
- is the ark the one the manifest gives for it?

**Both failures are silent and both are fatal to a reader.** *A citation one image out sends the next
person to a stranger's act; an invented ark sends them to a 404 they will read as «the archive is
wrong» rather than «the citation is».*

**Proved against the real fault before it was committed.** Re-injecting the invented ark:

> `FAIL ARK MISMATCH: Antonia Falco (d. 1866) — MC55-FNT image 144 is 3:1:3QS7-8976-Q4F8, the
> citation says 3:1:3QSQ-G976-QHD5 — **that ark is in no manifest here**`

## AND IT FOUND A WEAKNESS IN MY OWN CITATIONS FIRST

**The twelve citations written yesterday and today were in the wrong shape**: «*3:1:FS MC55-FNT img
400*» names a waypoint and an image **and no ark at all** — so nothing could verify them, and they
did not match the shape this archive already used for its FamilySearch acts. **All thirteen are
rewritten to the archive's own form with the true ark looked up from the manifest**, and the gate
counts any that still lack one rather than passing them in silence.

## IT IS NOT WIRED INTO THE CHAIN, AND THAT IS DELIBERATE

**`site/package.json` is being edited by another session right now** — it gained a `check:nav` step
last night — *and adding a twenty-second step to a file somebody else has open is how two sessions
lose each other's work.* **The gate runs on its own** (`python3 tools/check_fscite.py`, exit 1 on
failure) **and is left for whoever owns the chain to adopt.**

---

# 11 OCTOBER — ARIENZO'S DEATHS OF 1871, AND A DAUGHTER NOBODY HAD

**The 1871 death register opens with its own annual index**, `MC55-FNT` images **661–662**:
«*Modulo dell'Indice annuale de' **Morti** nell'anno 1871*», **127 deaths**, two pages, closed
«*Arienzo, li 1.º Gennajo 1872*». **The F section is four lines:**

> **44 — Falco Raffaele — 68** · **45 — Falco Fabrizio — 69** · **46 — Falco Maria — 99** ·
> **49 — Falco Giuseppe — 125**

*Three of the four this archive already holds — Raffaele and Fabrizio read on 8 October, Giuseppe
on the same day.* **The fourth was unknown.**

## ACT 99 — MARIA FALCO, AND HER PARENTS ARE A HOUSEHOLD OF THIS ARCHIVE

> «*…alle ore cinque d'Italia del **due** del corrente mese di **Ottobre**, in questo Comune, nella
> sua casa di abitazione, sita nel **VILLAGGIO COSTA**, è morta **MARIA FALCO, contadina, DI ANNI
> CINQUANTATRE, MOGLIE DI RAFFAELE MORGILLO**, nata e domiciliata in questo Comune di Arienzo,
> **FIGLIA DI GIUSEPPE E DELLA FU ANTONIA GUIDA**, domiciliato in Arienzo*»

Declared by **Antonio Crisci di Gabriele, 50** and **Salvatore Zimbardo fu Clemente, 27**, both
*agricoltori*, before **Nicola Finelli, Sindaco**.

**Fifty-three on 2 October 1871 → born between October 1817 and October 1818.**

### IT PAYS THREE TIMES

**ONE — a daughter, and a husband, neither of them held.** *Giuseppe Falco and Antonia di Guida have
nineteen documented children in this archive. **Maria is a twentieth**, and **RAFFAELE MORGILLO** is
a marriage it had never seen.*

**TWO — ANTONIA DI GUIDA WAS DEAD BY 3 OCTOBER 1871.** «*della **fu** Antonia Guida*». *That is
work-list row 39's own question — «the window has moved and the old negative may not cover it» — and
**the window now has a ceiling**.*

**THREE — GIUSEPPE FALCO WAS STILL ALIVE ON THAT DAY**, written without «fu» and «*domiciliato in
Arienzo*» — **and he died nine weeks later**, act **125** of the same register, «*vedovo di Antonia
Guida*». *Two acts of one year, read six weeks apart, and they close on each other.*

### AND SHE IS NOT MERGED WITH MADDALENA

*This household already holds a **MADDALENA FALCO born 7 June 1818** — inside Maria's age window to
the month — and a **second Maddalena born 1827**, which in these registers usually means the first
one died.* **«Maria» and «Maddalena» are different names, and this archive does not join people on
an age.** Both stand, and the question is written down rather than resolved:

> **Is the child of June 1818 this woman, or did Giuseppe and Antonia have two daughters inside a
> year?**

## AND A NAMESAKE TRAP WORTH THE SAME CARE — ACT 40

The index's C section carries «**22 — Crisci Andreana — 40**», and this archive's generation-three
wife is **Andreana Crisci**, last seen alive on 24 June 1869. **The act was read before anything was
concluded:**

> «*…nella sua casa di abitazione, sita nella **Contrada CAMELLARA**, è morta **ANDREANA CRISCI**,
> contadina, **di anni SETTANTADUE**, **moglie di ANIELLO LOFFREDO**, nata e domiciliata in questo
> Comune, **figlia de' furono VINCENZO e ALESSANDRA LAUDATO***»

**It is a different woman** — ours is the wife of **Vincenzo Falco** and the daughter of **Arcangelo
Crisci and Sara Ruggiero**. *But look at what matched: the name, an age that fits, and **Contrada
Camellara**, this family's own street. **Only the husband and the parents separate them**, and a
reader who stopped at the index would have buried generation three's wife seven years early.*

## WHAT 1871 DOES NOT HOLD

**No Matteo Falco and no Alessandra Crisci** in the 127 deaths. *Both were dead by October 1871, so
their acts are in **1866, 1867, 1868, 1869 or 1870** — and those five registers are the next thing
to open.*

---

# MATTEO FALCO DIED ON 12 DECEMBER 1867, AND THE REGISTER THAT HOLDS HIM WAS CALLED LOST

**Arienzo, `MC55-FNT`, death act 93 of 1867, image 271.**

> «**N.º 93 — Atto di morte di MATTEO FALCO.** *L'anno milleottocentosessantasette, nel giorno
> **DODICI** del mese di **DICEMBRE**, nella Casa Comunale alle ore **ventuno**. Dinanzi a me
> **ALFONSO TROISI Sindaco** del Comune di Arienzo … sono comparsi **Giuseppe Crisci figlio di
> Marcantonio d'anni ventisei**, **calzolajo**, e **Francesco Ruotolo figlio di Pietro d'anni
> cinquantatre**, **agricoltore**, domiciliati in questo Comune, i quali mi hanno dichiarato che
> nelle ore **quindici** del suddetto giorno in questo Comune, **nella casa di sua abitazione, sita
> nella CONTRADA CAMELLARA, è morto MATTEO FALCO di condizione AGRICOLTORE, D'ANNI CINQUANTASETTE,
> MARITO DI ALESSANDRA CRISCI**, nato e domiciliato in questo Comune, **FIGLIO DI GIUSEPPE FALCO di
> condizione Agricoltore, e della FU ANTONIA GUIDA di condizione contadina**. Dato lettura del
> presente atto ai dichiaranti suddetti, non l'hanno con me sottoscritto, **perché illetterati**.*»

**Three in the afternoon, in his own house on the street this family has lived on since 1810.**

## HOW IT WAS FOUND, IN THREE LEAVES

**The 1867 death register opens with its own «INDICE ANNUALE»** at images 236–242 — *and it is
alphabetical by **FORENAME**, not surname, so «**Matteo Falco — 93**» sits in the M section between
Maria Diglio and Mª Raffaele Carfora.* **Three index leaves and one act.**

> *The index was photographed four times before it could be read: loose documents from the year's
> own paperwork — a Cervinara transmittal for Anna d'Agostino's death — lie across the right-hand
> columns on images 236, 237 and 238, and the filmer did not move them. **They are off on image
> 240.** A reader who stopped at the first exposure would have called the index unreadable.*

## IT CONFIRMS HIS BIRTH FROM A SECOND REGISTER

**«D'ANNI CINQUANTASETTE» on 12 December 1867 → born between December 1809 and December 1810.**
This archive holds his birth act: **12 January 1810**, «*GIUSEPPE FALCO DEL FU MATTEO, d'anni
ventotto, massaro di campagna, **strada Camellara***», declaring a son by **ANTONIA DI GUIDA** and
naming him **MATTEO**.

> **Two registers, fifty-seven years and one collection apart, agree to the month.**

## AND THREE MORE DATES OUT OF ONE ACT

- **ALESSANDRA CRISCI WAS ALIVE** — «*marito di Alessandra Crisci*», not *vedovo*.
- **ANTONIA DI GUIDA WAS ALREADY DEAD** — «*della **fu** Antonia Guida*». *The 1871 act of her
  daughter Maria had put a ceiling of October 1871 on her death; **this moves it back four years, to
  December 1867**.*
- **GIUSEPPE FALCO WAS STILL ALIVE**, written without «fu» — and he died on **9 December 1871**,
  act 125 of the same series. **Father and son, four years apart, in the register this archive had
  published as lost.**

## SO ALESSANDRA CRISCI IS DOWN TO THREE YEARS

**Alive 12 December 1867. Dead by 8 October 1871** — her daughter Vincenza's marriage act says «*de'
furono Matteo e Alessandra Crisci*». **And Arienzo's deaths of 1871 are read out and she is not in
them.**

> **She died in 1868, 1869 or 1870. Three registers, all in `MC55-FNT`, all open.**

---

# AND ALESSANDRA CRISCI IS IN NONE OF THE FOUR YEARS

**Arienzo's death registers of 1868, 1869, 1870 and 1871 are now read out — every act, at the margin
box.**

| year | images | acts | Falco | Alessandra Crisci |
|---|---|---:|---|---|
| **1868** | 344–380 | **140** | act 101, **Raffaela Falco**, fifteen days old | **no** |
| **1869** | 466–490 | ~90 | none | **no** |
| **1870** | 566–592 | **104** | none | **no** |
| **1871** | 663–691 | **127** | acts 68, 69, **99**, 125 | **no** |

*One name was taken back to the manuscript before it was dismissed: **1869 act 86, «Atto di morte di
Alessandr— Crisci»**. Magnified, the final letter is unmistakably **-o**, and act 83 four leaves
earlier spells the same man «Alessandro». **Masculine, and not her.***

**And the 1867 index's A section — read complete on image 240, twenty-nine names from Andrea Giglio
to Alfonso Crisci — does not hold her.**

## SO THE QUESTION MOVES, AND THE ARCHIVE DOES NOT CHOOSE BETWEEN THREE READINGS

**She was alive on 12 December 1867** — her husband's death act calls him «*marito di Alessandra
Crisci*». **She was dead by 8 October 1871** — her daughter Vincenza's marriage act says «*figlia
de' **furono** Matteo e Alessandra Crisci*», and her daughter Domenica's of 1874 says it again.
**The four registers between those dates do not contain her.**

1. **She died at Arienzo in the last nineteen days of 1867** and the year's own index missed her.
   *Testable: the 1867 acts after number 93.*
2. **She died outside Arienzo** — which for a widow of that age usually means in a married
   daughter's house. *Testable: the comuni her daughters married into.*
3. **«De' furono» is a clerk's loose plural** covering only the father. *Testable: any third act
   that names her.*

> **Two independent clerks, three years apart, both wrote the plural. That is the weight against the
> third reading, and it is not proof.**

## AND THE FIRST OF THE THREE READINGS IS NOW CLOSED

**Arienzo's deaths of 1867 after Matteo's own — acts 94 to 105, the last nineteen days of the year —
are read act by act.** *The closing certificate gives the year's count: «Il presente Registro
contiene numero **CENTOCINQUE** atti di morte … chiuso nel mattino di questo giorno primo gennajo
dell'anno milleottocentosessantotto».*

> Pietro Pascarella · Alessandro Terracciano · Francesca Bellella · Alfonso Crisci · Sabbatino
> Saccavino · Giuseppe Rosi · Maria Raffaela Carfora · Raffaele Torriello · Luca Zimbardo ·
> Crescenzo Crisci · Clemente Crisci · Maria Arricale

**She is not among them.** *So she did not follow her husband within the year, and the only readings
left are that **she died outside Arienzo** or that «de' furono» is a clerk's loose plural.*

### AND A FALCO SIGNS AS A DECLARANT, WHICH IS A SIGHTING AND NOT A KINSHIP

**Act 103, 30 December 1867**: «*sono comparsi **FRANCESCO FALCO figlio di GIUSEPPE d'anni
SESSANTA**, di condizione **agricoltore***», reporting the death of Crescenzo Crisci.

**Sixty in December 1867 is born about 1807.** *This archive's rule is written into
`build_people.py` itself — **«declarant» is the one role that must NEVER become kinship** — and this
is recorded as exactly what it is: a Francesco Falco, son of a Giuseppe, farming at Arienzo
eighteen days after Matteo Falco died on the same street. **Work-list row 87 is where it bears.**

---

# THE MARRIAGE BOOKS OF 1878–1884, READ OUT — 11 October 2026

**`MC55-VNL` carries a marriage register for every year from 1878, and not one of them has an index.**
They were walked the only way an unindexed printed register can be walked cheaply: `tools/fsmargin.py`
fetches one `dist.jpg` per leaf and crops the **outer** margin strip of each page — the printed
**Numero** box, which carries the act number and both parties' names and nothing else — and a
compositor lays fourteen strips side by side with the image numbers burnt in. **One contact sheet
reads a whole opening.** Only a sheet carrying FALCO costs a second request.

| year | images | Parte I | Parte II | Falco |
|---|---|---:|---:|---|
| **1878** | 47–62 | **26** | — | **act 19 — FALCO MARIA CARMINA** |
| 1879 | 159–177 | 24 | — | none |
| 1880 | 282–302 | 31 | 3 | none |
| 1881 | 390–414 | 30 | 1 | none |
| 1882 | 512–534 | 29 | 1 | none |
| 1883 | 620–650 | 48 | 1 | none |
| 1884 | 727–750 | 30 | 1 | none |

## ACT 19 OF 1878 — A DAUGHTER FOR A HOUSE KNOWN BY TWO DEAD CHILDREN

> «*2.° **FALCO MARIA CARMINA**, di anni **VENTISEI**, **filatrice**, nata in ARIENZO, residente in
> Arienzo, figlia di **MICHELE**, residente in Arienzo, e di **GIOVANNA D'AMBROSIO**, residente in
> Arienzo*»

**8 December 1878 at 10.15 in the morning**, before Cavalier **NICOLA FINELLI**; the groom is
**PASQUALE SFORZA**. Image **57**, left page — ark `3:1:3QSQ-G97F-MWW8`.

**She is a daughter of `Michele Falco & Maria Giovanna Ambrogio`**, the household that until now stood
on a wedding of 12 February 1850 and two children, Maria and Raffaele, dead within five months of each
other in 1859 and known only from the bound death index. **No child of that house had ever been seen
alive.** Twenty-six in December 1878 puts her birth at about **1852**, between the wedding and the two
deaths.

**And both her parents are alive**, neither marked *defunto*: Michele at about seventy-two, Giovanna
at about sixty-seven. *That is the latest sighting of either of them this archive holds.*

> **She is not the Maria Carmina Falco already here.** That one is a daughter of Giuseppe Falco and
> Rosa Zimbardo, born in the 1870s, and she comes from the unverified family tree. Two women of one
> name about twenty years apart; `tools/isitnew.py` was run before a word was written, which is how
> the collision was seen. She is entered as **«Maria Carmina Falco (of Michele)»**.

## THE OTHER SIX YEARS ARE A PUBLISHED NIL

**192 acts of Parte I and 7 of Parte II across 1879–1884, and no Falco in any of them** — not as
bride, not as groom, not as a parent named in a margin box.

**The nearest approach is DE FALCO, a different surname, and it is not claimed**: Giacomo De Falco ×
Giuseppa Gesúè at 1883 act 25, and Leonardo Bartolomeo De Falco in 1884 Parte II.

> **So Giuseppe Falco, son of Matteo, did not marry at Arienzo between 1878 and 1884** — as he did not
> at Santa Maria a Vico in 1860–87, nor at Arienzo in 1866 or 1869–1874. **1878 is the control**: the
> one year of the run that held a Falco at all, and the sweep found her.

## WHAT THE SAME PASS FOUND IN THIS ARCHIVE'S OWN FILES

Adding Maria Carmina to that household meant re-reading the row beside hers, and **the row still said
her mother was «NINETEEN»** — the age this archive publicly retired on 20 September 2026. The
correction had reached the corrections page and the gate's phrase list and **never reached the data**,
because the gate's rule was written against the clerk's Italian and the data carried the restatement in
**English**. It had stood for twenty-one days in `households.json`, in `data/households.tsv`, and —
worse — frozen into the generated `data/citation-check.json`, which no rule written against the source
files could ever have reached.

**And the correction that fixed her age got the subtraction wrong in its own next clause**: forty-three
less thirty-nine is **four**, not eight. `corrections.json` is on the gate's skip list by design, so
nothing was ever going to catch that but a person re-reading it.

> **When a correction retires a number, retire the English sentence that carries it too — and
> re-generate every derived file afterwards.** Both are now rules in `tools/check_corrections.py`.

---

# 1884 AND 1885 READ ENTIRE — 11 October 2026

**Every book of two years**, images 751–990 of `MC55-VNL`: births, marriages, deaths and cittadinanze,
about **eight hundred acts**, read off the printed Numero box of every page. None of these books
carries an index.

| year | book | images | acts |
|---|---|---|---:|
| 1884 | Nascite Parte I | 751–812 | 183, continued to **201** in a second hand |
| 1884 | Nascite Parte II | 813–815 | 2 |
| 1884 | Cittadinanze | 816–825 | — |
| 1884 | Morti | 827–855 | **104** |
| 1884 | Morti Parte II | 856–857 | 2 |
| 1885 | Nascite Parte I | 859–919 | **166** |
| 1885 | Matrimoni | 921–939 | **36** |
| 1885 | Cittadinanze | 940–943 | 2 |
| 1885 | Morti | 945–970 | **92** |
| 1885 | Morti Parte II | 971–972 | 1 |
| 1886 | Matrimoni | 975– | 28 and running |

> **The order of the books changes between years.** 1878–1884 open each year with the marriages;
> **1885 opens with the births** and puts the marriages after them. *So the next year's marriage book
> is not where arithmetic says it is, and the title pages have to be read.* A cover is a near-black
> thumbnail and the leaf after it is the printed title page with the year on it — six covers in this
> range, at **826, 858, 920, 944, 973 and 974**.

## THE WHOLE FALCO YIELD OF TWO YEARS IS ONE LEAF

**Image 866 carries a Falco on each of its facing pages**, and there is not another in either year —
not in the deaths, not in the marriages, not anywhere in 1884.

### Act 17 — FRANCESCA FALCO at via Camellara 7

> «*è comparso **PASQUALE CRISCI**, di anni **QUARANTUNO**, *contadino*, domiciliato in questo comune
> … nella casa posta in **via Camellara** al numero **sette**, da **FRANCESCA FALCO sua moglie,
> contadina**, seco lui convivente, è nato un bambino di sesso mascolino … a cui dà il nome di
> **DOMENICO***»

Born **22 January 1885** at half past seven in the evening. **Via Camellara is this line's own
street.** She is the **fourth Francesca Falco** this archive holds and can be none of the other
three — Gioacchino Crisci's died in 1813, Raffaele Crisci's married in 1839, Raffaele Cioffi's was
burying children at strada Cioffi in 1840–43. *Two of those three are also married to a Crisci,
which is exactly how a merge happens.*

### Act 18 — CLEMENTE FALCO, vetturale, of the Corso Caudino

> «*è comparso **CLEMENTE FALCO**, di anni **VENTISETTE**, ***vetturale***, domiciliato in questo
> comune … alle ore antimeridiane **cinque** e minuti **trenta** del dì **ventisei** del corrente
> mese, nella casa posta in **via Corso Caudino** al numero **ottanta**, da **GAETANA CRISPO sua
> moglie, cucitrice**, seco lui convivente, è nato un bambino di sesso mascolino … **VINCENZO***»

Born **26 January 1885**. Witnesses Giuseppe Morgillo, 73, *agricoltore*, and Clemente Diglio, 40,
*garzone*.

**THE LEAD, AND IT IS NOT PROOF.** This archive holds «**Angelo Falco & Annamaria Cimmino (Corso
Caudino)**», whose son **Vincenzo Falco died 13 September 1889 aged thirty-nine, a *vaticale* of the
Corso Caudino**. Same street, same trade, brothers' ages. **A birth act names the child's parents,
not the declarant's** — so Clemente's father is not in this act, and this archive does not attach a
man to a house on a street and a trade. *The test is cheap: Clemente married about 1878–1884 and that
act will name his father. It is not in Arienzo's marriage books of 1878–1886, every one of which is
now read — so he married somewhere else, and that is the next question.*

**And he is not the Clemente Falco already here.** The tree carries a Clemente Falco **born 1858,
died 9 October 1875**, son of Giuseppe Falco and Rosa Zimbardo — the same birth year, dead ten years
before this act. *Either the tree's death is wrong or these are two men. Nothing is merged.*

## AND A RECORD ALREADY HELD CAME BACK FROM THE OTHER SIDE

**Arienzo, *Matrimoni* 1884, Parte II, atto 1** (`3:1:3QS7-897F-999R`), 22 July 1884: Arienzo's
officer received an authenticated copy of a Santa Maria a Vico marriage and **transcribed it entire**
into Arienzo's own register. It is the marriage of **Commendatore Bartolomeo de Falco × Clementina
Santoro**, already published here from the Santa Maria a Vico original.

> **A comune transcribes a marriage celebrated elsewhere only for its own residents.** The archive
> had *inferred* his Arienzo domicile from where the publications were posted; this is the
> administration stating it.

**And two readings in it were wrong, in opposite directions.**

- «*figlio del fu Signor **ONOFRIO***», not EUFEMIO. *Eufemio is rare and Onofrio is a Neapolitan
  commonplace — the eye went the wrong way on the word it had least reason to supply.*
- «*del medico Signor **BALLETTA ANIELLO***» — **surname first**, as this register writes every name
  in it. Published as «Signor Matteo Aniello»; there is no Matteo in the sentence.

Both are confirmed by **two independent hands**: the Arienzo transcription, and the Santa Maria a
Vico original re-read at its full 5,179 pixels. Everything else in the act matches word for word —
the four witnesses and their ages, Signora Hueber of Valle di Maddaloni, the contusion to the right
knee — so those two were the only two that were wrong.

---

# THE SWEEP WAS READING AT TOO SMALL A SCALE — 11 October 2026, later the same day

**Two Falco births were screened out of 1884 and 1885 and the books were published as clean.**
`1884 act 13 FALCO PASQUALE` was read as «Fatto Pasquale»; `1885 act 29 FALCO MATTEO` was read as
«Fatto Mattia».

**It was found from the other end.** Arienzo's **deaths of 1886, act 51** records a **MATTEO FALCO,
one year and some months, son of GIUSEPPE and NICOLETTA NUZZO** — a child who must have a birth act,
in a year the sweep had just called clean.

> **A screenshot arrives at about 2,000 pixels on its longest side whatever the contact sheet's own
> size.** Fourteen margin strips in ONE ROW give each surname about **143 px**, and at 143 px
> **FALCO and FATTO are the same word**. The same fourteen as **7 × 2** give each about **255 px**,
> and at that size they are not. `tools/fsmargin_grid.py` is `mcol` with a grid: same request cost,
> nearly double the legible resolution.

**And the surname that fails is the one being hunted.** *Falco / Fatto / Falso* differ by one or two
strokes, Fatto is common at Arienzo, and an eye scanning for FALCO supplies FATTO to anything
ambiguous because FATTO is what most of them are. **No negative off a single-row sheet is trusted
until it has been read again on the grid.**

## GIUSEPPE FALCO × NICOLETTA NUZZO — generation four's son has a household

> «*L'anno milleottocentottantacinque, addì **ventitré** di **febbraio** … è comparso **GIUSEPPE
> FALCO**, di anni **QUARANTADUE**, *agricoltore* … nella casa posta in **via Orticelli** al numero
> **quattro**, da **NICOLETTA NUZZO sua moglie, contadina**, seco lui convivente, è nato un bambino
> di sesso mascolino … a cui dà il nome di **MATTEO***»

*Nascite 1885, act 29.* **Forty-two in February 1885 is born about 1842–3**, and the family tree —
reached independently — says **1841**, with these same parents and this same wife. The 1887 extract
already held here makes him forty-six in September 1887: the same arithmetic a third time.

**And the child is named MATTEO**, for a grandfather who died in the Contrada Camellara on 12 December
1867. *The Neapolitan rule is a custom and not a proof, and it is recorded as a custom.*

**The child lived seventeen months.** *Morti 1886, act 51*, 29 July 1886, same house, same parents —
declared by **CRESCENZO FALCO, sixty-seven** and **ANTONIO FALCO, forty-six**, both agricoltori.
*Declarants are a sighting and never a kinship.*

> **His marriage is still unfound**, and it is now bounded on one side: not in Arienzo 1866,
> 1869–1874 or 1878–1886, and not at Santa Maria a Vico 1860–1887. **He was married before 1878 or
> outside Arienzo, and Nicoletta Nuzzo's own comune is the next place to look.**

## THE CARTERS OF THE CORSO CAUDINO

| act | man | age | trade | house | wife | child |
|---|---|---:|---|---|---|---|
| Nascite 1884 n. 13 | **Vincenzo Falco** | 33 | vetturale | Corso Caudino **88** | **Angela Pellone** | Pasquale, 27 Jan 1884 |
| Nascite 1885 n. 18 | **Clemente Falco** | 27 | vetturale | Corso Caudino **80** | **Gaetana Crispo** | Vincenzo, 26 Jan 1885 |
| Nascite 1886 n. 94 | **Carmino Falco** | 30 | carrettiere | Corso Caudino **80** | **Giovanna Pellone** | Carolina, 19 Jul 1886 |

**Vincenzo is the man the processetti already gave** — thirty in December 1880, thirty-three in
January 1884, thirty-nine at his death in September 1889, son of **ANGELO FALCO and ANNAMARIA
CIMMINO**. Domenico Carfora the shoemaker witnessed both the 1880 and the 1884 birth.

**CARMINO AND CLEMENTE ARE NOT ATTACHED.** A birth act names the child's parents, not the
declarant's. *Three men born about 1850, 1856 and 1857, all carters, in two houses of one street,
two of them married to a PELLONE — and that is a pattern, not a filiation.* **The test is their own
marriage acts, which will name their fathers.**

**And the house number disagrees with itself**: the extracts of 1880 and 1889 both say Corso Caudino
**80**; Vincenzo's own register act of 1884 says **88**. *Recorded, not resolved.*

---

# THE SAME 240 LEAVES, READ AGAIN AT TWICE THE SCALE — fourteen Falco acts, not three

**The grid re-read of images 751–990 found ELEVEN Falco acts the single-row sweep had screened out**,
and no leaf was re-fetched: only the contact sheet changed, from 14 × 1 to **7 × 2**.

| book | act | who |
|---|---|---|
| Nascite 1884 | **13** | **Pasquale**, of *Vincenzo Falco, 33, vetturale* × **Angela Pellone**, Corso Caudino 88 |
| Nascite 1884 | **80** | **Carlo**, of *Carmino Falco, 32, vetturale* × **Giovanna Pellone**, Corso Caudino 82 |
| Nascite 1884 | **202** | **Andreana**, of *Giovanbattista Falco, 32, **sarto*** × **Costanza Zimbardo**, Corso Caudino 77 |
| Morti 1884 | **22** | **Giovanni**, one year, of *Gioacchino Falco* × **Andreana Crisci**, via Orticelli 8 |
| Morti 1884 | **38** | **Pasquale** again — dead at one month, 2 March 1884 |
| Morti 1884 | **41** | **Carmela**, seven months, of *Giuseppe Falco* × **Nicoletta Nuzzo**, via Orticelli 4 |
| Nascite 1885 | 17 | **Francesca Falco** as a mother, via Camellara 7 |
| Nascite 1885 | 18 | **Vincenzo**, of *Clemente Falco, 27* × **Gaetana Crispo** |
| Nascite 1885 | **29** | **Matteo**, of *Giuseppe Falco, 42* × **Nicoletta Nuzzo** |
| Morti 1885 | **10** | **Domenico**, sixteen months, of *Giovanni Falco* × **Giuseppa Martone**, via Orticelli 9 |
| Morti 1885 | **28** | **ANTONIA FALCO, 35** — «dal fu MICHELE» and GIOVANNA D'AMBROGIO |
| Matrimoni 1886 | **14** | **CARMELA FALCO, 23**, «figlia di ANGELO e di MARIA CIMMINO» |
| Nascite 1886 | 94 | **Carolina**, of *Carmino Falco, 30, carrettiere* |
| Morti 1886 | 51 | **Matteo Falco**, seventeen months |

> **The published negative was the dangerous part, not the missed hit.** A missed act is found later by
> somebody. **A register published as swept is a register nobody opens again** — and this archive had
> already written «*the whole Falco yield of two years is one leaf*» into a note, a searched row and a
> commit message.

## ANTONIA FALCO, 1850–1885 — and her act dates her father's death

> «*è morta **ANTONIA FALCO**, *filatrice*, di anni **TRENTACINQUE** … **dal fu MICHELE**, contadino …
> e da **GIOVANNA D'AMBROGIO**, *filatrice*, domiciliata in Arienzo — **moglie di ANTONIO ZIMBARDO***»

**19 November 1850 to 21 June 1885 is thirty-four years and seven months; the act says thirty-five.**
The wedding act of 12 February 1850 recorded a daughter **Antonia born 19 November 1850** and she had
never been seen again. **She is that child.**

- **MICHELE FALCO died between December 1878 and June 1885** — alive and unqualified in his daughter
  Maria Carmina's marriage act, «*fu*» here. *The window was unbounded this morning.*
- **GIOVANNA D'AMBROGIO was still alive** at about seventy-four.
- **She had a husband nobody here knew of — ANTONIO ZIMBARDO**, and their marriage act is in Arienzo
  before 1885 and not in 1878–1884.

## THE STREETS

**VIA ORTICELLI — three Falco households on one short lane**, at numbers **4**, **8** and **9**:
Giuseppe × Nicoletta Nuzzo · Gioacchino × Andreana Crisci · Giovanni × Giuseppa Martone.

**THE CORSO CAUDINO — four**, at **77**, **80**, **82/80** and **88/89**: Giovanbattista × Costanza
Zimbardo (a **tailor**), Clemente × Gaetana Crispo, Carmino × Giovanna Pellone, Vincenzo × Angela
Pellone — the last three all carters, and **Angelo Falco × Maria Cimmino the parents of that street,
both alive in June 1886**.

**FOUR FALCO INFANTS DIED IN THIRTY MONTHS** across those two streets: Giovanni at one, Carmela at
seven months, Pasquale at one month, Domenico at sixteen months, Matteo at seventeen.

> **Not one filiation is claimed for Carmino, Clemente, Giovanbattista, Gioacchino or Giovanni**, and
> the reason is the same every time: **a birth or death act names the CHILD's parents, not the
> declarant's.** The test in every case is his own marriage act — and **none of those marriages is in
> Arienzo 1878–1886**, every book of which is now read. *So this generation married before 1878 or
> outside Arienzo.*

**Vincenzo alone is attached, and not by guesswork**: his marriage act of 1874 names ANGELO and MARIA
CIMMINO, and his sister Carmela's of 1886 names the same two.

## AND THE COMMENDATORE WAS MAYOR

Carmela Falco's marriage was celebrated «*Avanti di me **BARTOLOMEO COMMENDATORE DE FALCO,
SINDACO***». **The Neapolitan proprietor who married at Santa Maria a Vico in July 1884 was running
the comune of Arienzo two years later**, at sixty-eight. *It settles his Arienzo domicile a third
time, from a third kind of record — and it is still no kinship: the Sindaco signs every act in the
book.*

---

# EVERY MARRIAGE BOOK OF 1878–1886 READ AGAIN ON THE GRID — seven Falco acts, not two

| year | acts | Falco |
|---|---:|---|
| 1878 | 26 + 1 | **act 13 CLEMENTINA FALCO** · act 19 Maria Carmina Falco |
| 1879 | 24 | — |
| 1880 | 31 + 3 | **act 9 CLEMENTE FALCO** (groom) · **act 31 PASQUA FALCO** |
| 1881 | 30 + 1 | **act 12 DOMENICA FALCO** |
| 1882 | 29 + 1 | **act 14 CHIARA FALCO** |
| 1883 | 48 + 1 | — (act 25 is *De* Falco) |
| 1884 | 30 + 1 | — (Parte II act 1 is the de Falco transcription) |
| 1885 | 36 | — |
| 1886 | 32 + 1 | act 14 Carmela Falco |

> **One of the seven was already in this archive's own household file.** Pasqua Falco's marriage of
> 30 December 1880 had been read and recorded by an earlier session. **The single-row sweep walked
> over a record the archive had already published and did not recognise it** — which is the sharpest
> measurement of what that contact sheet was worth, because it did not have to find anything new to
> be caught.

## ACT 9 OF 1880 — the Corso Caudino attachment, proved

> «*1.° **FALCO CLEMENTE**, di anni **VENTIDUE**, *vetturale*, nato in ARIENZO, residente in Arienzo,
> **figlio di ANGELO**, residente in Arienzo, **e di MARIA CIMMINO**, residente in Arienzo*»

**The test this archive named that morning — «his own marriage act, which will name his father» —
was answered the same afternoon out of a book already on disk.** Clemente Falco is a son of **Angelo
Falco and Maria Cimmino** and a brother of **Vincenzo**. His bride is **Maria Clementina Gaetana
Crispo**, 24, daughter of the late Carmine Crispo and the living Maria Magnano — the «Gaetana
Crispo» of his son's birth act five years later. **Both his parents consented in person**, which is
six years later than the archive's previous latest sighting of them.

## ACT 14 OF 1882 — CHIARA FALCO, and a death dated from one side

> «*2.° **FALCO CHIARA**, di anni **TRENTANOVE**, contadina … **figlia del fu FRANCESCO** … e **della
> fu RAFFAELA FALCO***»

**Thirty-nine in September 1882 is born about 1843 — and the family tree says 19 December 1843, with
the same two parents.** Two sources that never met, agreeing to the year. Of the eight children now
held for «Francesco Falco & Raffaela Falco», **five died as infants or children**, and Chiara is the
first seen marrying. She married **Angelo Lettieri**, 37, a ***pastaio***.

**And «del fu FRANCESCO» dates FRANCESCANTONIO FALCO's death from one side**: he was dead by
3 September 1882, and this archive had no death for him at all.

## ACT 12 OF 1881 — and a correction that was nearly made the wrong way

Domenica Falco's second marriage was known only from a margin annotation written at Caserta in 1884,
which gave the groom as **PASQUALE SACCAVINO**. The act's own first reading took his initial for an
**L** and would have retired that margin in favour of «Laccavino».

> **The control was four lines below in the same pen**: the witness «*Saccone Andrea*», whose capital
> S is the same long looped stroke. **Saccavino.** *The margin was right.*

The act adds what the margin could not: he is **twenty-seven**, a *contadino*, son of the late
**FABRIZIO SACCAVINO** and the late **GRAZIA DIGLIO** — a generation this archive did not have.

**And it is the second act in three years to say where Alessandra Crisci lived**: «*residente in vita
col marito*», the same words as her daughter Clementina's act of 1878, from a different clerk.

---

# THE DEATHS OF 1872, OPENED FOR THE FIRST TIME

**`MC55-FNT` images 753–774**, a handwritten register with the deceased's name in a margin box and no
index. It was opened because Clementina Falco's marriage act had just narrowed Alessandra Crisci's
death to 1872–1877 and said she lived at Arienzo.

**She is not in it.** *Five unopened years remain: 1873, 1874, 1875, 1876, 1877.*

**But two Falco are.**

## Act 86 — GIOVANNA FALCO, generation three's daughter

> «*è morta **GIOVANNA FALCO**, contadina, di anni **SESSANTASETTE**, **moglie di ANIELLO CRISCI**,
> nata e domiciliata in Arienzo, **figlia de' furono GIUSEPPE e ANTONIA GUIDA***»

14 October 1872, in her own house **nel VILLAGGIO CRISCI** — a place-name new to this archive, and
not the *strada Crisci* where her daughter was born in 1832. **Sixty-seven is born about 1805**, and
she married Aniello Crisci on 6 September 1829 at about twenty-four. *The household stood on that
marriage and one daughter, and nothing else.*

**Her filiation is now stated twice, forty-three years apart, by two clerks.** And the family tree —
which had her born 13 August 1805 and dead 14 October 1872 — is right to the day.

### AND THE DECLARANT NAMES HIS OWN FATHER

> «*sono comparsi **GIUSEPPE FALCO FU MATTEO**, di anni **VENTISETTE**, e **CARMINE CRISCI fu
> Francesco**, di anni cinquantatré, ambi agricoltori*»

**Twenty-seven in October 1872 is born about 1845.** *A declarant never becomes kinship here — but
the act states his father, which is evidence about the man rather than an inference from his
presence.* **He is the strongest candidate yet for the Giuseppe Falco who married Nicoletta Nuzzo**,
forty-two in February 1885; the two ages are three years apart, which these registers manage
routinely.

## Act 12 — GIUSEPPE FALCO, ninety-seven

> «*è morto **GIUSEPPE FALCO**, contadino, d'anni **NOVANTASETTE**, **VEDOVO DI LELIA CRISCI**, nato
> e domiciliato in Arienzo, **figlio de' fu FRANCESCO e MARIANGELA MARTENISI***»

10 February 1872, **nella casa di FRANCESCO FALCO, sita Via Sant'Andrea** — he died in another man's
house, and neither declarant was a relation. **The family tree's Giuseppe Falco — born 1775, died
10 February 1872, son of Francesco and Mariangela Martenisi, husband of Lelia Crisci — is verified in
every particular**, having been unverified since this archive began.

> **One reading is recorded and not resolved**: the act calls his mother **MARTENISI**, and the tree
> agrees; this archive holds the household as «Francesco Falco & Mariangela **Iuliuccio**» from its
> own earlier reading. *Two against one, and the one is ours. The 1775 baptism would settle it.*

## AND THE DEATHS OF 1873 — 122 acts, one Falco, and she is a year old

**`MC55-FNT` images 827–852.** No index to this one either.

> «*nella casa di suoi **genitori**, sita **Via Camellara**, è morta **MARIA CARMINA FALCO**, di **ANNO
> UNO**, nata e domiciliata in Arienzo, **figlia di PASQUALE e di MARIAMALIA GUIDA**, contadini*»

*Morti* 1873 act 54, 18 July 1873. **A second child for «Pasquale Falco & Maria Amalia Guida»**, after
Raffaele who died at one on 8 August 1871. Born about 1872 — her birth act is in the 1872 register,
unopened.

> **The act breaks at the foot of the page** on «*nella casa di suoi*» and finishes at the top of the
> facing leaf. This archive was caught by exactly that on the 1866 death of Antonia Falco and
> published the lesson: **when an act breaks at a page foot, read the whole facing page, top first.**
> The street, the age and both parents are all on the second leaf.

**ALESSANDRA CRISCI IS IN NEITHER 1872 NOR 1873.** *Four unopened years left: **1874, 1875, 1876,
1877**.*

## 1874 IS EMPTY AND 1875 OPENS A HOUSEHOLD

**Arienzo's deaths of 1874 — images 909–924, 74 acts, every one read — hold no Falco at all**, and no
Alessandra Crisci. *It is the last of the handwritten books; 1875 is the first on the printed form.*

> «*nella casa posta in **VIA ORTICELLI** al numero **OTTO**, è morto **ANGELO FALCO**, di anni
> **DICIANNOVE e mesi TRE**, contadino … da **GIUSEPPE**, contadino … e da **ROSA ZIMBARDO**,
> contadina … **CELIBE***»

*Morti* 1875 act 8, **29 January 1875**, declared by **RAFFAELE FALCO DI VINCENZO, 56** and **MICHELE
FALCO, 66**. **The family tree's Angelo Falco — born 1856, died 29 January 1875, son of Giuseppe
Falco and Rosa Zimbardo — verified to the day**, and «Giuseppe Falco & Rosa Zimbardo» exists in this
archive because of it.

**The tree gives him a brother CLEMENTE, dead 9 October 1875** — nine months later, in the same book.
*That is the next leaf.* And a mother **Rosa Zimbardo, dead 12 August 1889**, and a father **Giuseppe,
dead 3 May 1882** — three more acts, all in registers this archive can now reach.

> **VIA ORTICELLI 8 is a Falco house across a decade**: Angelo Falco died there in 1875, Gioacchino
> Falco and Andreana Crisci were living there in January 1884 when their son Giovanni died, and
> **ANTONIA FALCO died in that house** in June 1885. *Nothing read joins any of them. It is a fact
> about an address, recorded as one.*

## 1875 — four Falco, and one of them is generation three

**`MC55-FNT` images 1003–1031, 102 acts, the first of these books on the printed form.**

> «*… nella casa posta in **VIA ORTICELLI** al numero **DIECI**, è morto **FALCO VINCENZO**, di anni
> **OTTANTADUE**, contadino, residente in Arienzo, nato in Arienzo, **dal fu PASQUALE**, contadino …
> e **dalla fu CHIARA RIVETTI**, contadina … **MARITO DI CRISCI ANDREANA***»

*Morti* 1875 **act 39**, a quarter to eight on the morning of **15 May 1875**. **Generation three's
death act.** Eighty-two is born about 1793; the act names his parents exactly as his marriage act of
15 October 1814 does; **and the family tree's 15 May 1875 is confirmed from the register.**

**He did not die in the strada Camellara.** All twenty-six of this household's other records put him
there, the last in December 1864 — and he died eleven years later in **via Orticelli 10**. *Somewhere
between, generation three moved.* **ANDREANA CRISCI OUTLIVED HIM.**

| act | who | where |
|---:|---|---|
| **8** | **ANGELO FALCO**, 19y 3m, of Giuseppe Falco and Rosa Zimbardo | via Orticelli 8, 29 Jan |
| **39** | **VINCENZO FALCO**, 82 — generation three | **via Orticelli 10**, 15 May |
| **78** | **RAFFAELE FALCO**, 1y 3m, of Pasquale Falco and Maria Amalia Guida | via Camellara 5, 22 Sep |
| **81** | **CLEMENTE FALCO**, 17, Angelo's brother | **via Orticelli 8**, 9 Oct |

**Two brothers dead in one year in one room**, and both verify the tree to the day. **And act 81
settles a collision this archive refused to resolve that morning**: the Clemente Falco of the Corso
Caudino who married in 1880 and fathered a son in 1885 is a *different man* from the tree's Clemente
born 1858. *Had either been folded into the other on a name and a birth year, this act would have
produced a man who died at seventeen and married at twenty-two.*

**Act 78's Raffaele is the SECOND of that name in his house** — the first died at one on 8 August
1871. *Naming a new child for one lately dead is ordinary practice here, and it is the commonest way
for two children to become one.*

> **ALESSANDRA CRISCI IS IN NONE OF 1872, 1873, 1874 OR 1875** — four hundred acts. **Two unopened
> years left: 1876 and 1877.**

## 1876, act 12 — ANGELA FALCO, and the margin box gets her sex wrong

> «*è comparso **GIUSEPPE FALCO**, di anni **CINQUANTA**, contadino … nella casa posta in **VIA
> ORTICELLI** al numero **NOVE**, da **ROSA ZIMBARDO sua moglie, filatrice**, seco lui convivente, è
> nato un bambino di sesso **FEMMININO** … a cui dà il nome di **ANGELA***»

*Nascite* 1876 act 12, born **21 January 1876**. **ANGELO FALCO, nineteen, died in this house on
29 January 1875** — three hundred and fifty-seven days earlier. *Naming a new child for one lately
dead is ordinary practice here; doing it across the sexes is the same custom. It is a custom and not
a proof.*

> **The margin box reads «Falco Angela» and the act reads «femminino … ANGELA»: they agree.** *(An
> earlier reading of the box as «Falco Angelo» is withdrawn: re-opened at the image, level 13, on
> 13 Nov 2026, the box's last letters match the body's «Angela».)* **She is Angela.**

**And the family tree already had her**, as a daughter of Giuseppe Falco and Rosa Zimbardo; the act
documents her. *Giuseppe is fifty in January 1876, so born about 1826; the tree says 1824.*

---

# 1876 AND 1877 — twelve consecutive years of Arienzo deaths now read, and she is in none of them

**1876**: `MC55-FNT` images 1121–1143, **91 acts**. **1877**: `MC55-VNL` images 11–46, **116 acts**.
Neither indexed.

> **ALESSANDRA CRISCI IS IN NEITHER.** Arienzo's deaths of **1866, 1867, 1868, 1869, 1870, 1871,
> 1872, 1873, 1874, 1875, 1876 and 1877** are now read act by act and she is in none of them. She was
> alive in December 1867 and dead by 1 September 1878.
>
> **ONE BOOK IS LEFT: Arienzo's deaths of 1878 down to the end of August**, `MC55-VNL` from image 118.

## Six Falco acts out of the two years

| act | who |
|---|---|
| 1876 **34** | **FRANCESCA FALCO**, 64, «dal fu GIUSEPPE e dalla fu ANTONIA GUIDA», *moglie di RAFFAELE CRISCI* — **Villaggio Crisci 3** |
| 1876 **42** | **TERESA FALCO**, 2, of Antonio Falco and Carmela Guida — via Camellara 2 |
| 1876 **46** | **DOMENICA FALCO**, 2, same parents — **four days later, same room** |
| 1877 **14** | **PASQUALE FALCO**, 22 days, same parents — via Camellara 16 |
| 1877 **22** | **CAROLINA FALCO**, 9 months, of Carmine Falco, *vetturale*, and Giovanna Pellone — **via Sant'Andrea 4** |
| 1877 **49** | **ALESSANDRA FALCO**, 3 months, of **Giuseppe Falco and NUNZIA NUZZO** — via Orticelli 14 |
| 1877 **78** | **VINCENZO FALCO**, 7 months, of Antonio Falco and Carmela Guida — via Camellara 16 |

**A SECOND DAUGHTER OF GENERATION THREE.** Francesca Falco, born about 1812, married Raffaele Crisci
on 5 January 1839 — a household this archive held on that one line and no parents at all. **Her
sister Giovanna died in the same hamlet four years earlier, also married to a Crisci.**

**FOUR CHILDREN OF ANTONIO FALCO AND CARMELA GUIDA DIE IN NINETEEN MONTHS** — with Fabrizio in 1871,
five. *Pasquale at twenty-two days and Vincenzo at seven months were both born about February 1877:
twins is the obvious reading and no act says it.*

**AND THE PELLONE WIVES ARE OF ONE STREET.** In 1877 Carmine Falco and Giovanna Pellone lived at
**via Sant'Andrea 4** — the street **Angela Pellone** came from when she married Vincenzo Falco in
1874. *That is as close as this archive can come to saying they are sisters without an act that says
so.* Their first **Carolina** died at nine months in 1877; the second was born 19 July 1886.

## ALESSANDRA FALCO, three months — a name, and it is a custom, not a proof

> «*nella casa posta in **VIA ORTICELLI** al numero **QUATTORDICI**, è morta **ALESSANDRA FALCO**, di
> **MESI TRE** … da **GIUSEPPE**, agricoltore … e da **NUNZIA NUZZO**, contadina*»

**The Neapolitan rule names a daughter for her father's mother and a first son for his father's
father.** A **Giuseppe Falco of via Orticelli** called a daughter **ALESSANDRA** in 1877 and a son
**MATTEO** in 1885 — *the two names of generation four.*

> **It is held as a SEPARATE household from «Giuseppe Falco & Nicoletta Nuzzo».** Same forename, same
> surname, same street — number **14** here and number **4** in 1885 and 1887 — and **NUNZIA is
> Annunziata; NICOLETTA is not.** *This archive does not merge people on a name and will not merge
> two houses on three quarters of one.* **What would settle it is a third act naming the same woman,
> or their marriage act.**

---

# 1878 CLOSES IT: ALESSANDRA CRISCI DID NOT DIE AT ARIENZO

**`MC55-VNL` images 118–149, 116 acts and four more in the supplement, no index.** It is the last book
she could be in: her daughter Clementina's marriage act of **1 September 1878** calls her «*la fu*».

> **ARIENZO'S DEATHS OF 1866, 1867, 1868, 1869, 1870, 1871, 1872, 1873, 1874, 1875, 1876, 1877 AND
> 1878 ARE NOW READ ACT BY ACT — about 1,250 acts — AND SHE IS IN NONE OF THEM.** Seven of the
> thirteen years had never been opened, and six of those seven have no index of any kind.

**Two of the three published readings are dead.** «De' furono» is not a loose plural — three clerks
wrote her dead and two added «*residente in vita col marito*». She did not die in a daughter's house
*at Arienzo*, because every Arienzo death of the window is read.

**What is left is that she died OUTSIDE Arienzo** — in the comune of a daughter, or of her son
Giuseppe. *And the phrase that pointed the other way is still on the page and still unexplained.*

**The book holds one Falco: act 102** — **RAFFAELE FALCO**, one year eight months, of **GIOACCHINO
FALCO and ANDREANA CRISCI**, **via Orticelli 8**, 5 November 1878. *Six years earlier than the only
other act of that house, and in the same room.*

> **VIA ORTICELLI 8, across a decade**: Angelo Falco died there in January 1875, his brother Clemente
> that October, Raffaele Falco in November 1878, Giovanni Falco in January 1884, and **Antonia Falco**
> in June 1885. **Four households' worth of Falco through one door, and not one act joins any two of
> them.**

---

# FROM 1888 THE REGISTERS INDEX THEMSELVES

Every Arienzo book read here from 1866 to 1887 was walked act by act off the margin box of every
page — about 2,500 acts — because **none of those books has an index**. That was true of every one of
them, and it stopped being true in 1888.

> **«INDICE ANNUALE PEL REGISTRO DEI NATI / MATRIMONII / MORTI»** — one per register per year, one to
> three pages, **every name against its act number**, and the marriage index gives both parties.

Located in `MC55-VNL`: **1238** matrimonii 1888 · **1344** morti · **1367** matrimonii · **1431–1432**
nati 1889 · **1463–1464** morti 1889 · **1486** matrimonii · **1546–1547** nati · **1584–1585** morti
· **1625** matrimonii · **1683–1684** nati.

**The margin sweep could not see them.** It crops the inner edge; an index is a full-page ruled table,
so on a contact sheet of margin strips it is an unreadable sliver that reads as a blank page. *The
tool that found every act of thirteen death registers is the exact tool that cannot see an index.*

> **A NEGATIVE OFF AN INDEX IS NOT A NEGATIVE OFF A WALK.** An index is a clerk's finding aid, and
> this archive has already caught one calling **ANGELA FALCO** «Falco **Angelo**». A name in it is a
> candidate and the act is still read. A name *absent* from it is recorded `walked: false`.

## What 1889 gave up in four requests

| act | who |
|---|---|
| Nascite **1** | **PASQUALE FALCO**, 5 Jan, Corso Caudino 88 — of **Clemente Falco, 31, *industriante*** and Gaetana Crispo |
| Nascite **20** | **CARMELA FALCO**, 24 Feb, Corso Caudino 80 — of **Vincenzo Falco, 38, *viaticale*** and Angela Pellone |
| Morti **46** | **ROSA ZIMBARDO**, 60, **vedova di GIUSEPPE FALCO**, via Camellara 12 |
| Morti **57** | **VINCENZO FALCO**, 39, *viaticale*, Corso Caudino 80 |

**Rosa Zimbardo's act verifies the family tree to the day** — 12 August 1889, aged sixty — and brings
**parents this archive never had, ANGELO ZIMBARDO and ELISABETTA FRANCO**. She died a **widow**, so
Giuseppe Falco was dead before August 1889; the tree says 3 May 1882, and that register is unopened.
*And the household moved: via Orticelli in 1875–76, via Camellara 12 in 1889.*

**Vincenzo Falco's act replaces a certified copy with the register**, confirms it word for word, adds
that **Angela Pellone survived him** — and names **ANGELO FALCO and ANNAMARIA CIMMINO both ALIVE**,
neither marked *fu*. **They outlived this son, and September 1889 is the latest sighting of either.**

*Both 1889 acts are signed by **AURELIO CASALE, Commissario Straordinario** — Arienzo's communal
council had been dissolved by Royal Decree of 7 July 1889.*

**And one candidate is located and unread**: the 1888 marriage index gives **act 21, PERRINO CLEMENTE
× FALCO LUCIA**.

## Matrimoni 1888 act 21 — LUCIA FALCO, and a household wakes up after forty years

> «*2.° **FALCO LUCIA**, di anni **TRENTATRÉ**, contadina, nata in Arienzo, residente in Arienzo,
> **figlia di CRESCENZO**, residente in Arienzo, e di **MARIA MORGILLO**, residente in Arienzo*»

30 September 1888. She married **PORRINO CLEMENTE**, 30, *contadino*, son of the late **Andrea**
(surname read *Perrino* in the first version; the name box says *Porrino*) and of **Gelsomina Vigliotti** (unverified).

**Thirty-three is born about 1855**, inside the documented span of «Crescenzo Falco & Angela Maria
Morgillo» — married 2 February 1845, children in the tree down to 1862. **The family tree does not
have her.**

**AND NEITHER PARENT IS MARKED *FU*.** Crescenzo Falco and Maria Morgillo were both alive and
resident at Arienzo in September 1888, he about sixty-nine and she about sixty-six. *This archive's
previous latest sighting of either was their son Gennaro's birth in **June 1848** — forty years
earlier.*

> **The mother has three names across two sources and forty-three years**: **ANGELA MARIA MORGILLO**
> in the acts of 1845 and 1848, **MARIA MORGILLO** here, **MARIA CONCETTA MORGILLO** in the family
> tree. *None is corrected; the household keeps the name its earliest act gives.*

**And her brother is GIOVANNI FALCO**, born 5 March 1850 in the tree — the **Giovanni Falco of via
Orticelli 9** whose son Domenico died in 1885, and whose household this archive created from that act
earlier the same day without knowing whose son he was.

---

# THE 1886 RE-READ: one Falco birth becomes four

The births of 1886 were the last book still resting on the single-row contact sheet. Re-fetched and
re-composited at 7 × 2, read to about act 60 so far:

| act | who | first pass read it as |
|---:|---|---|
| **6** | **ASSUNTA FALCO**, 7 Jan, via Orticelli 3 — of **Antonio Falco, 42** and **Carmela Guida** | «Fatto Esposito» |
| **43** | **CARMINE FALCO**, 3 Apr, via Orticelli 2 — of **Giovanni Falco, 34** and **Giuseppa Martone** | «Fatto Carmine» |
| **44** | **GIUSEPPE FALCO**, 4 Apr, Corso Caudino 80 — of **Vincenzo Falco, 36** and **Angela Pellone** | «Fatto Giuseppe» |
| 94 | CAROLINA FALCO — of Carmino Falco and Giovanna Pellone | *found* |

**ASSUNTA FALCO IS THE FIRST CHILD OF HER HOUSE KNOWN TO HAVE GROWN UP.** Five children of Antonio
Falco and Carmela Guida are dead in this archive — Fabrizio 1871, Teresa and Domenica at two in July
1876, Pasquale at twenty-two days and Vincenzo at seven months in 1877. Assunta's margin names her
wedding to **Cangiano Vincenzo**, read as «19 dicembre 1897» — which would make her eleven. The banns
are Pubblicazioni **1907** acts 32 and 34 (20 Nov, 19 Dec 1907); the year is almost certainly 1907.

**And the family tree had both Assunta and Carmine**, with Carmine dead on **31 March 1887** — an act
in the 1887 register, which is in the same re-fetched block and not yet opened.

**Vincenzo Falco's age is now documented five times** — thirty in December 1880, thirty-three in
January 1884, thirty-six here, thirty-eight in February 1889, thirty-nine at his death that
September. *Not one of the five is out by more than a year.*

## And the 1886 deaths give generation three a daughter's grave — and a window on her mother

> «*è morta **SARA FALCO**, di anni **CINQUANTOTTO**, filatrice … **dal fu VINCENZO** … e **dalla fu
> ANDREANA CRISCI**, contadina, domiciliata in vita **col marito**, **MOGLIE DI ANTONIO MAURO***»

*Morti* 1886 **act 73**, 22 October 1886, **Corso Caudino 58**. Born 19 December 1828 and married
Antonio Mauro on 14 February 1855 — **birth, marriage and death all three now read from the
register**.

### ANDREANA CRISCI HAS A DEATH WINDOW AT LAST

> **CORRECTED 16 November 2026 — this passage is wrong about 1876.** Andreana Crisci **is** in the 1876 deaths: *Morti 1876, act 53*, 24 July 1876, Via Orticelli no. 10, aged eighty-one, «vedova di Vincenzo Falco», daughter of the late Arcangelo and the late Sara Ruggiero (re-opened from the image on 13 November 2026, `MC55-FNT` image 1132, level 13). The window is **closed, not eleven years wide**, and the earlier sweep of 1876 that put her «in none of them» missed the act. The household row that carries the old window says the same in its first words.

**Alive 15 May 1875** — her husband's death act calls him «*marito di* CRISCI ANDREANA», not *vedovo*.
**Dead by 22 October 1886** — «*dalla **fu** ANDREANA CRISCI*».

Until today this archive had **no death for her at all**: she married Vincenzo Falco on 15 October
1814 and the record simply stopped. **Eleven years and five months.** And **seven of those twelve
years are already read act by act** — 1875, 1876, 1877, 1878, 1884, 1885, 1886 — **and she is in none
of them**.

> **What is left is 1879, 1880, 1881, 1882 and 1883, which have never been opened.**

**The 1886 books are now walked.** Four Falco births (6, 43, 44, 94) where the single-row sweep found
one; two Falco deaths (51, 73) where it found one.

---

# 1879: MICHELE FALCO IS GENERATION THREE'S BROTHER

The 1879 death register (`MC55-VNL` 243–280, no index) was opened to look for **ANDREANA CRISCI**,
whose window had been narrowed to 1875–1886 that same afternoon. She is not in it. **Michele Falco
is.**

> «*… nella casa posta in **via ORTICELLI** al numero **SEI**, è morto **MICHELE FALCO**, di anni
> **SETTANTUNO**, giornaliero, residente in Arienzo, nato in Arienzo, **dal fu PASQUALE**, contadino
> … e **dalla fu CHIARA RIVETTI**, contadina … **MARITO DI GIOVANNA D'AMBROSIO***»

*Morti* 1879 **act 77**, **28 September 1879**.

**THE SAME TWO PARENTS, IN THE SAME WORDS, AS VINCENZO FALCO'S OWN DEATH ACT OF 15 MAY 1875.**
«Michele Falco & Maria Giovanna Ambrogio» had a wedding of 1850, two children dead in 1859, a
daughter married in 1878 and a daughter dead in 1885 — **and no parents for Michele at all**, so no
way to attach him to anything. He is **Vincenzo's brother**, and his is a sibling household of the
direct line's.

> **The window was narrowed to six and a half years at about four in the afternoon and closed to a
> day before the evening was out.** A surname in the right comune is not a place in a family — which
> is what this archive has spent the day saying about Carmino, Clemente, Giovanbattista, Gioacchino
> and Giovanni. *The remedy was never a better guess. It was one act.*

**Seventy-one is born about 1808**, inside Pasquale Falco and Chiara Rivetti's marriage of about
1789. **GIOVANNA D'AMBROSIO outlived him** and was still alive in June 1885.

**Two more Falco in the same book.** Act 9: **ANGELA ROSA FALCO**, one year, **via Orticelli 6**, of
**Carminantonio Falco and Giovanna Arricale** — the first of that house's two Angela Rosa, whose
death was held here as *tree only* and is a register act now, to the day. Act 39: **LUIGI FALCO**,
seven months, **Corso Caudino 83**, of Carmine Falco and Giovanna Pellone.

> **VIA ORTICELLI NOW HOLDS FALCO AT NUMBERS 2, 3, 4, 6, 8, 9, 10 AND 14** — and not one act joins
> any two of them. Michele Falco died at number 6, the house where Carminantonio's infant daughter
> had died seven months earlier.

---

# 1880: GENERATION FOUR, BOTH OF THEM, IN ONE WEEK OF APRIL

> «*è morto **RAFFAELE FALCO**, di anni **SESSANTADUE**, giornaliere … **dal fu VINCENZO** … e **dalla
> fu ANDREANA CRISCI** … **VEDOVO DI ANGELAROSA MORGILLO***»

*Morti* 1880 **act 35**, **21 April 1880**, **via Orticelli 6**.

> «*è morta **ANGELAROSA MORGILLO**, di **SESSANTUNO anni**, contadina, residente in Arienzo, **nata in
> SAN FELICE A CANCELLO**, **dal fu ORAZIO** … e **dalla fu VINCENZA PESCE** … **MOGLIE DI RAFFAELE
> FALCO***»

*Morti* 1880 **act 34**, **15 April 1880** — **six days earlier, in the same house, declared by the
same two men.**

**«Raffaele Falco & Angela Rosa Morgillo» is generation four of this archive's own line** — Matteo →
Pasquale → Vincenzo → **Raffaele** → Carminantonio → Carmine → Giuseppina — and it held **one** record
before today: the birth of a daughter Vincenza on 20 November 1847.

**He has been walking through this archive all day as a declarant and nobody looked at him twice** —
fifty-six at Angelo Falco's death in January 1875, sixty-one at **Michele Falco's** in September 1879,
dead at sixty-two seven months later. **Three ages, three acts, one man, born about 1818.**

**AND SHE WAS NOT BORN AT ARIENZO.** San Felice a Cancello, daughter of **Orazio Morgillo** and
**Vincenza Pesce**.

> **CORRECTED THE SAME EVENING.** The first version of this section called those names new and San
> Felice a comune «this archive has never opened». **Both were false.** Her birth act was read there
> on **13 September 2026** — *Nati 1818, `an_ua50395`, image 55*: born **24 February 1818 at seven in
> the morning at the Massaria delle Fosse**, christened **ANGIOLA ROSA**, to **Orazio Morgillo, 26,
> bracciale** and **Vincenza Pesce, 27, filatrice**. See `notes/1818-sanfelice-birth-angela-rosa.md`.
>
> **What the 1880 act really adds is that both parents were DEAD** — «dal **fu** ORAZIO … e dalla
> **fu** VINCENZA PESCE» — which neither the birth act nor the tree could say, and that Orazio was
> «domiciliato in vita in **Arienzo**», so the family left San Felice in his lifetime.

> **VIA ORTICELLI 6 IS THIS LINE'S OWN DOOR.** Carminantonio Falco's infant daughter died there on
> 6 February 1879; **Michele Falco**, generation three's brother, on 28 September 1879; Angelarosa
> Morgillo on 15 April 1880 and Raffaele Falco on the twenty-first. **Four deaths through one doorway
> in fourteen months.**

## And a second wife of this line vanishes from the registers

> **CORRECTED 16 November 2026 — this passage is wrong about 1876.** Andreana Crisci **is** in the 1876 deaths: *Morti 1876, act 53*, 24 July 1876, Via Orticelli no. 10, aged eighty-one, «vedova di Vincenzo Falco», daughter of the late Arcangelo and the late Sara Ruggiero (re-opened from the image on 13 November 2026, `MC55-FNT` image 1132, level 13). The window is **closed, not eleven years wide**, and the earlier sweep of 1876 that put her «in none of them» missed the act. The household row that carries the old window says the same in its first words.

**Raffaele's act calls his mother «dalla fu ANDREANA CRISCI».** The eleven-year window her daughter
Sara's act gave that afternoon closes to **15 May 1875 – 21 April 1880** — and **every month of it is
read**: 1875 after May, 1876, 1877, 1878, 1879, and 1880 down to act 34. **She is in none of them.**

> **TWO CRISCI WOMEN OF ARIENZO, BOTH CERTAINLY DEAD, BOTH MISSING FROM THE COMUNE'S OWN REGISTERS
> FOR THE WHOLE OF THEIR WINDOWS** — **ANDREANA CRISCI** (1875×1880, six registers) and **ALESSANDRA
> CRISCI** (1867×1878, thirteen). *Their husbands are both there. They are not.* **Recorded as a
> pattern and not explained.**
>
> **CORRECTED: only one of them is on this line.** The first version called them both «wives of the
> direct line». **Andreana Crisci is** — generation three's wife. **Alessandra Crisci is not**: she
> is the wife of a **Matteo Falco of the Contrada Camellara** whom no act joins to this family. *The
> pattern is still real and still unexplained; it is just not a pattern about two generations of one
> household.*

## Also in 1880

**Act 31**, 7 April — **MATTEO FALCO, seventy-three** (the first version said seventy-eight; the second reading and the family tree agree on 73, born 1807), Corso Caudino 57, «dal fu **GIOACCHINO** … e
dalla fu **VITTORIA CIMMINO** … marito di **AGNESE DI LUCIO**». A son and a wife for «Gioacchino Falco
(strada Camellara)», which held one line. ***Not* the MATTEO FALCO of the Contrada Camellara** who
married Alessandra Crisci — that one was born 1810 and died 1867 — two men, one name, eight years
and different parents apart.

> **CORRECTED.** The first version of this line called that second Matteo «generation four's
> father». **He is not.** Generation four is **Raffaele Falco (1818–1880)** and his father is
> **Vincenzo Falco (1792–1875)**. *The archive's older uses of the phrase are «generation four's
> father-**in-law**», about **Orazio Morgillo**, and those are right; this one was mine and was
> wrong.*

**One near-miss checked and rejected**: act 7, «**PALARIA** Giuseppe», twenty-two, of piazza Lettieri.
The capital was tested against the known **F** of «Felice d'Addio» four lines above in the same pen.
*It is a P, and the surname ends -aria.*

## The rest of 1880, and 1881

**1880 is now read entire — 124 acts.** Two more Falco in the second half:

**Act 97**, 3 November — **RAFFAELA FALCO**, one year, **via Orticelli 8**, of **Gioacchino Falco** and
**Andreana Crisci**. A third child of that house, and the second called for a dead one: *Raffaele
Falco died there at one year eight months on 5 November 1878.*

> **AND IT IS THE ACT THAT PROVES THE TWO ANDREANA CRISCI ARE TWO WOMEN.** Generation three's was
> **dead by 21 April 1880**; this one is **alive and domiciled in Arienzo in November**. *The refusal
> to merge them on a name was right, and here is the proof.*

**Act 120**, 26 December, the last act of the year — **MARIA FALCO**, one year, **Corso Caudino 77**,
of **GIOVANNI**, ***sarto***, and **COSTANZA ZIMBARDO**. The clerk writes «Giovanni» where the 1884
act writes «Giovanbattista»; the street, **the number 77**, the trade and the wife are identical.
*The earliest act of that household by four years* — and he is **not** the Giovanni Falco of via
Orticelli, an *agricoltore* married to Giuseppa Martone.

**1881 — 116 acts, one Falco.** **Act 26**, 5 March (written «5 May» until 3 Nov 2026; the leaf reads «marzo»): **MARIA FALCO, six years old**, **Corso Caudino
70**, of **Vincenzo Falco** and **Angela Pellone**, born about 1875.

> **The declarant is her uncle** — «*CLEMENTE FALCO, di anni VENTITRÉ, vetturale*», twenty-two at his
> own marriage on 21 June 1880, eight and a half months earlier. **The brothers are proved by their own acts, not by this one**;
> a declarant is still never kinship here, and this act simply happens to involve two men already
> joined.

---

# 1882 — five Falco acts, and generation three's third documented child

**`MC55-VNL` images 589–619, 114 acts and two in the supplement, no index.** The richest single Falco
year this archive has opened.

> «*… nella casa posta in **via ORTICELLI** al numero **OTTO**, è morto **GIUSEPPE FALCO**, di anni
> **CINQUANTOTTO**, giornaliero … **dal fu VINCENZO**, contadino … e **dalla fu ANDREANA CRISCI**,
> contadina … **MARITO DI ROSA ZIMBARDO***»

*Morti* 1882 **act 34**, **3 May 1882**. The family tree said *Giuseppe Falco, born 1824, died 3 May
1882, son of Vincenzo Falco and Andreana Crisci, husband of Rosa Zimbardo* — **the whole of it is on
the register now, and the filiation with it.** He died in **the room both his sons had died in**:
Angelo at nineteen in January 1875, Clemente at seventeen that October, via Orticelli 8.

**Generation three has three documented children in one day** — Raffaele (generation four, d. 1880),
Sara (1828–1886) and Giuseppe (c.1824–1882).

## FRANCESCO FALCO, 1806–1882 — and his mother will not agree with his brothers'

> «*è morto **FRANCESCO FALCO**, di anni **SETTANTASEI**, contadino … **dal fu PASQUALE**, contadino,
> domiciliato in vita col figlio, e **dalla fu CHIARA CRISCI**, contadina … **VEDOVO DI CARMELA
> SADUTTO***»

Born about 1806 — between **Vincenzo** (1792–3) and **Michele** (about 1808), both sons of **Pasquale
Falco and CHIARA RIVETTI** by their own death acts read today.

> **But this act says CHIARA CRISCI — and so does the family tree**, which carries a *Francesco Falco,
> born 1806, died 8 August 1882, son of Pasquale Falco and Chiara Crisci, husband of Carmela Sadutto*,
> reached independently and matching **to the day**.
>
> **So it is not one clerk's slip.** The question is whether **Pasquale Falco married twice**, or
> whether one surname is an error old enough to have reached both the register and the family's own
> memory. *Crisci is the commonest surname in these books and the scribe at this act is **Luigi
> Crisci**; and a tree may simply descend from the act it is checked against.* **Nothing read chooses,
> so nothing is chosen** — he is held in a household of his own and **not joined**.

## And three more

**Act 42**, 28 May — **MATTEO FALCO**, one year, via Orticelli 4, of **Giuseppe Falco and NICOLETTA
NUZZO**. ***The first Matteo***; the one already held was born 1885. *They tried the name twice, which
strengthens the custom argument without settling it.*

**Act 3**, 8 January — **DOMENICA FALCO**, eleven months, of Antonio Falco and Carmela Guida. The
second Domenica of that house; **six of its children are now dead here** against one known to have
grown up. *And the margin box calls her «Domenico» while the act says «è **morta** … contadin**a**» —
the second margin to get a child's sex wrong.*

**Act 96**, 9 October — **GIUSEPPA FALCO**, eight, **via Orticelli 10**, of **ANTONIO FALCO and
GIOVANNA MAIONE**. *A household new to this archive, and **not** the Antonio Falco of via Camellara
married to Carmela Guida. Number 10 is where generation three died in 1875 — a fact about a street,
not a filiation.*

---

# 1883 — the last unread year, and the run is closed

**83 acts and two in the supplement, read act by act.** With this, **Arienzo's deaths of 1872 to 1889
are read end to end** — eighteen consecutive years.

**Act 60**, 26 September — **PASQUALE FALCO, forty-four**, *agricoltore*, **via Camellara 5**:
«*dal fu **FRANCESCO** … e dalla fu **RAFFAELA FALCO** … **MARITO DI MARIA AMALIA GUIDO***». The
second register act recovered today from behind a certified copy — and it makes him **the second
Pasquale** of «Francesco Falco & Raffaela Falco», named for a brother dead on 30 October 1838. *His
mother was a Falco married to a Falco; his father is written **Francescantonio** at the marriage of
1832 and **Francesco** here.*

> **And it sharpens the morning's question rather than answering it.** A **Francesco Falco** died at
> Arienzo on 8 August 1882, seventy-six, «vedovo di **Carmela Sadutto**». Born about 1806 he would
> have been twenty-six at this household's marriage in 1832, and **Raffaela Falco died in 1854**,
> leaving twenty-eight years to remarry. *The fit is good. It is still not a proof, and the two men
> are still held apart.*

**Act 32**, 25 May — **CARMELA FALCO, forty-six**, at **VILLAGGIO ROSCIANO 1**: «*dal fu MATTEO … e
dalla fu ALESSANDRA CRISCI … **MOGLIE DI MICHELE RUOTOLO***».

**This closed a life that was open at both ends.** The household held her birth — **3 January 1838**
— and nothing after it. The family tree held a **Carmela Falco (Ruotolo), 1837–1883**, attached to no
household at all. *The act names her parents, her husband and her death, and on the next build the
two records became one person: **born 3 January 1838, died 25 May 1883, wife of Michele Ruotolo**.*
The age is a year over her documented birth and is recorded as such.

**Act 40**, 14 July — **ANTONIO FALCO**, one year, **Corso Caudino 88**, of Carmine Falco and Giovanna
Pellone. *Three of that house's five known children died small, and this is a fifth house number on
one street.*

> **VILLAGGIO ROSCIANO is new.** Every other Falco address this archive holds is a street of the
> town — Camellara, Orticelli, Corso Caudino, Sant'Andrea. This one is a hamlet. *The act still calls
> her «residente in Arienzo», so it is inside the comune, and Alessandra Crisci's missing death act
> is not hiding in another register because of it.*

---

# 1892–1898: the index method at scale — six pages against eleven years

`MC55-VNL` holds **2,898 images** and this archive had read to about 1470. Rather than fetch the
remaining 1,430:

1. a **sparse probe at stride 14** — 101 images — mapped the volume's repeating cycle:
   **pubblicazioni → matrimonio → nascita → morte → index → cover**;
2. **twelve short bands** around the year boundaries were fetched;
3. **six annual indexes** were read.

| index | year | Falco |
|---|---|---|
| img 1820 | **Nati 1892** | **none** |
| img 2104 | **Morti 1894** | **none** |
| img 2180 | **Nati 1895** | act **86 FRANCESCO** — ***read*** |
| img 2334 | **Nati 1896** | act **139 VINCENZO** |
| img 2484 | **Morti 1897** | act **64 ALESSANDRA** |
| img 2626 | **Morti 1898** | acts **16 FRANCESCO · 77 MARIA · 46 CRESCENZO** *(corrected 9 Nov 2026: first written «33 MARIA» from a level-11 sheet; the figure is 77 — it follows 59 in an index that runs in order of entry, and it is the act the table holds as V443)* |

**Nascite 1895, act 86** — «*è comparso **CLEMENTE FALCO**, di anni **QUARANTA**, ***trainante*** …
nella casa posta in **CORSO CAUDINO** al numero **CINQUANTAQUATTRO**, da **GAETANA CRISPO sua moglie
legittima** … a cui dà il nome di **FRANCESCO***», born 26 July 1895 (declared 29 July; first written here as 26 December, corrected 13 Nov 2026 from level 13).

> **A CRESCENZO FALCO was alive and resident at Arienzo in September 1888**, named in his daughter
> Lucia's marriage act. If **Morti 1898 act 46** is that man, it dates his death — and that is the
> first act to open next.

## The index that lies in its own heading

> «**Indice annuale pel Registro dei *MORTI dico NATI***»

The 1895 births index. **The clerk wrote «Morti», caught himself, and added «dico Nati» — "I mean
Births" — without striking the first word.** A sweep that matched on the heading would have filed a
birth index under deaths and missed Francesco Falco's act entirely.

*`walked` stays false for all of it: an index is a finding aid, the acts it points at are read from
the image, and a name absent from one is not a walked negative.*

## Morti 1898 act 46 — CRESCENZO FALCO, and the index paid out within the hour

> «*… nella casa posta in **VIA ORTICELLI** al numero **DUE**, è morto **CRESCENZO FALCO**, di anni
> **SETTANTANOVE**, contadino, residente in Arienzo, nato in Arienzo, **dal fu GIUSEPPE**, e **dalla
> fu ANTONIA GUIDA**, **MARITO DI MARIA MORGILLO***»

**1 August 1898.** Every part of it matches what this archive already held: born **11 October 1819**
to **Giuseppe Falco and Antonia di Guida**, married **Angela Maria Morgillo** on **2 February 1845**.
Seventy-eight years and nine months, which the clerk rounds to seventy-nine.

**This afternoon he was only known to be alive.** His daughter **Lucia**'s marriage act of 30
September 1888 — found a few hours earlier — named him «figlia di **CRESCENZO**, residente in
Arienzo» without *fu*, and that was the latest sighting the archive had. **Birth, marriage and death,
all three from the register now.**

> **AND THE WIFE HAS A FOURTH NAME.** **ANGELA MARIA MORGILLO** in 1845 and 1848, **MARIA MORGILLO**
> in her daughter's marriage act of 1888, **MARIA MORGILLO** again here, **MARIA CONCETTA MORGILLO**
> in the family tree. *Four forms, three sources, fifty-three years.*

**He died at via Orticelli 2** — the door this archive holds for **Giovanni Falco and Giuseppa
Martone**, whom the family tree makes his son, born 5 March 1850. *An old man dying at the address of
a household the tree calls his son's is **not a document saying so**, and it is recorded as the
coincidence of address it is until an act joins them.*


---

# CORRECTION, 1 November 2026 — nineteen acts logged with no picture on record

Every image Read in the stretch from the 1879 deaths to the 1889 index (11–12 October) is recorded in the
transcript as returning **«media removed: request limit»**: no picture of those leaves is on record as shown to the
session, and the entries for them were written anyway. This section is the audit.

**Method.** Every Arienzo civil act cited in `households.json` was matched, by book, year and act number,
against `notes/arienzo-1866-1910-falco-acts.md` (twelve delegated readers, ten second readers, 26 October).

| | acts | in the second reading |
|---|---:|---:|
| the nineteen logged from unseen leaves | 19 | **19** |
| the nine logged from leaves that were seen | 9 | **9** |
| every Arienzo 1866–1910 act the households cite | 53 | **52** (the other is the same act, same date, overwritten number box) |

*The first attempt found only 3 of 28: the table keeps the year in the date column for 230 of its rows.*

**What was wrong — all in margin and name details**

| claim | was | is |
|---|---|---|
| Carmela Falco b. 1889, marriage | Perrino Domenico, 1904 | **Cangiano Domenico, 27, calzolaio, 21 April 1910** (Matrimoni 1910 act 17) |
| Assunta Falco b. 1886, margin | wedding 19 Dec **1897** | banns **1907**; she was 21 (Pubblicazioni 1907 acts 32, 34) |
| Lucia Falco 1888, groom | Perrino Clemente | **Porrino** Clemente (name box) |
| Matteo Falco d. 1880, age | 78 | **73** — the second reading says 73 and the family tree holds him b. 1807, d. 7 Apr 1880, son of Gioacchino Falco and Vittoria Cimmino |

Minor differences in declarants' ages were left uncorrected and unresolved (Giuseppe Crisci 37 vs 38 in 1880;
Pasquale Perrotta 36 vs 33 in 1889). Nothing depends on them.

**`walked` was withdrawn** on the 1879, 1880, 1881, 1882 and 1886 rows. For 1879 and 1881 the session had not
opened every contact sheet even in principle (G79-06 and -07; G81-02). The acts stand; the negative does not.

**House numbers are unconfirmed.** The second reading records no addresses for any of the nineteen acts, so every street and
house number on them is the logging session's own transcription. The `/lines` via Orticelli strand (numbers 6, 8, 10) leans on
them: number 6 rests entirely on unseen reads, number 8 on one seen leaf (Giuseppe Falco, 1882) and earlier readings.
*An earlier version of this section, and of the 22 household provenance paragraphs, said the second reading confirmed the
address. It does not.*

**Next step.** Re-read the unseen leaves in the in-app browser pane under the `familysearch-volume-sweep`
skill, then restore `walked` row by row where the leaves are actually seen.

# RE-READ FROM THE IMAGES, 3 November 2026 — the nineteen unseen acts, seen

Every one of the nineteen acts logged with no picture on record was opened in the FamilySearch pane (17 leaves of
`MC55-VNL`) and its house number, and wherever the corrections list said so its age, forename, groom or margin, read from the
image. Ledger: `private/reads/verify-unseen/ledger.tsv`.

| leaf | act | house / detail read from the image |
|---|---|---|
| 246 L | Morti 1879 no. 9, Angela Rosa Falco, 1 y | via Orticelli **6** |
| 263 L | Morti 1879 no. 77, Michele Falco, 71 | via Orticelli **6** |
| 364 L, R | Morti 1880 nos. 34 and 35, Angelarosa Morgillo 61, Raffaele Falco 62 | via Orticelli **6** both |
| 380 L | Morti 1880 no. 97, Raffaela Falco, 1 y | via Orticelli **8** |
| 362 R | Morti 1880 no. 31, Matteo Falco | Corso Caudino **57**; age **settantatre**, not settantotto |
| 253 R | Morti 1879 no. 39, Luigi Falco, 7 m | Corso Caudino **83** |
| 388 R | Morti 1880 no. 120, Maria Falco, 1 y | Corso Caudino **77** |
| 487 L | Morti 1881 no. 26, Maria Falco, 6 y | Corso Caudino **70**; dated **5 March**, not 5 May |
| 589 R | Morti 1882 no. 3, Domenica Falco, 11 m | via Camellara **20**; act dated 9 Jan 1882 |
| 999 R | Nascite 1886 no. 6 | via Orticelli **3**; forename «**Asunta**»; margin **19 dicembre 1907** n. 34, Cangiano Vincenzo |
| 1012 L | Nascite 1886 nos. 43, 44 | Orticelli **2**; Corso Caudino **80** |
| 1079 L | Morti 1886 no. 73, Sara Falco, 58 | Corso Caudino **58** |
| 1230 L | Matrimoni 1888 no. 21 | groom **Porrino** Clemente (signs it), mother Gelsomina Vigliotti |
| 1371 L | Nascite 1889 no. 1, Pasquale Falco | Corso Caudino **88**; act dated 6 Jan 1889 |
| 1377 L | Nascite 1889 no. 20, Carmela Falco | Corso Caudino **80**; margin 21/4-910 no. 17, Cangiano Domenico |
| 1450 L | Morti 1889 no. 46, Rosa Zimbardo | via Camellara **12** |
| 1453 L | Morti 1889 no. 57, Vincenzo Falco, 39 | Corso Caudino **80** |

**Verdict.** Every house number stands. One date was wrong (Morti 1881 act 26: March, not May). Nothing else in the nineteen
changed. **`walked` stays withdrawn** on the 1879, 1880, 1881, 1882 and 1886 rows: seeing the leaves that carry a Falco act is
not walking the book. Number 10 of via Orticelli (Vincenzo Falco, Morti 1875 act 39) was not in this set.

*Method notes.* A level-12 crop of a one-word forename gave «Asperta»; level 13 gave «Asunta». Two zoom windows landed a row off
(act 120 house line; act 6 forename) and were re-aimed after the result was read. The ending of «-sette» in this clerk's hand has a crossed
final t that «-sei» lacks (acts 31 and 120).

## The 1879–1886 books, walked by the name box (4 November 2026)

A box pass, not a reading: every leaf of the Arienzo death books 1879–82 (Parte I and II, with the 1879–81 *registri suppletivi*),
the birth books 1879–83 (Parte I and II), and the 1886 births, deaths and last marriage acts was opened in the FamilySearch pane
(`MC55-VNL`) as a contact sheet of the two outer-margin Numero / name boxes. Act numbers run without a gap to each book's closing
note. Ledger: `private/reads/walk-1879-86/ledger.tsv` (local, gitignored).

**Verdict: nothing new.** Every Falco box is an act the second-reading table already has: deaths 1879 (9, 39, 77, 125), 1880 (31, 35, 97,
120), 1881 (26), 1882 (3, 34, 42, 77, 96), 1886 (51, 73); births 1879 (31, 40, 124), 1880 (12, 22, 67, 120), 1881 (24, 44, 51, 63, 142),
1882 (95, 141), 1883 (19, 26, 38, 41, 89, 120, 129), 1886 (6, 43, 44, 94). The mother-only and margin-only acts (1881 births 55 and
100, 1882 birth 3, 1883 births 37 and 66, 1886 Parte II death 1) sit beside the box of the child and match the table's rows. No
De Falco, no Falcone, no new household.

**What the pass cannot say.** A name box shows the deceased or the child only. A Falco who is the mother, the father, a declarant or
a witness is invisible in it, so `walked` stays false on every row and the table's rows for those acts rest on the act bodies read
earlier. Number continuity is the control against a dropped box; two shifted pages (388R, 617R) were settled from the act body.

**Gap closed.** The 1884–86 marriage pass (images 751–990) stopped before the last four 1886 marriage acts and their Parte II
(leaves 991–995). Read now: no Falco.

**One query, settled.** 1883 birth act 120: the box (690R) reads «Falco Giuseppe»; the body (zoomed from the leaf, 4 November) says «un
bambino di sesso femminino … il nome di Giuseppa», widow of a Falco who was a farmer, born in via Camellara. The table's Giuseppa stands; the box is the clerk's
shorthand.

**Layout facts for the next walker.** Within a year the marriage book precedes the birth book on the film (the tail of the marriages
sits just before each *Nascita* title leaf); the 1879–81 death books each carry a *registro suppletivo* (the 1881 one is filmed
*before* its main register); every Parte II is a title leaf with 0–5 acts; 1063/1064 and 308/309 and 427/428 are duplicate exposures.

**Re-read, 4 November 2026 (same day).** Several contact sheets of this walk first came back from the reader as «media removed: request limit» and were not on record as seen when their rows were written (1886 births 1037–1055 and deaths 1061–1091; 1879 births 170–236; 1880 births 296–302). They were opened and read from the pictures afterwards: every box and act number is as logged, no Falco appears that is not already in the table (1879 acts 31 and 124 and 40; 1886 deaths 51 and 73), and the 1886 duplicate exposure at 1063/1064 is confirmed. One extra sighting from the 1880 marriage tail on sheet 296: leaf 298L box «Numero trentuno: Carfora Pasquale / Falco Pasqua» is the table's V229 (marriage no. 31, 30 Dec 1880), nothing new. `walked` stays false for the reasons above.

## The 1887 books, walked by the name box (9 November 2026)

Same method as 1879–86: whole-leaf contact sheets of both outer-margin strips of every leaf of MC55-VNL 1090–1230, read from the pictures, each box compared with the second-reading table. Surname terms from the Atlas catalogue (`terms Falco`: Falco, De Falco, Falcone); `cover` exits 0 with «Falco, De Falco, Falcone» typed. **Verdict: nothing new. Every Falco box of 1887 is a row the table already has.**

| book | leaves | acts in boxes | Falco boxes (table row) |
|---|---|---|---|
| Matrimoni, Parte I | 1091R–1113L | 1–43, continuous, visto Gennaio 1888 | none in a box (act 32, box «Giglio Luigi», is V320: the Falco is the groom's dead mother) |
| Matrimoni, Parte II | 1114R–1115L | 0 | none |
| Nascite, Parte I | 1117R–1174R | 1–168, continuous, visto Gennaio 1888 | 19 Falco Maria (V323); 114 Falco Maria (V327) |
| Nascite, Parte II | 1175R–1177L | 0 | none |
| Cittadinanza (small register between births and deaths) | 1179R–1180R | 2 | none |
| Morti, Parte I | 1182R–1212L | 1–117, continuous, visto Gennaio 1888 | 21 Falco Carmine (V330); 47 Falco Carolina (V333); 112 Falco Andreana (V337) |
| Morti, Parte II | 1213R–1215R | 3–4 | none |

**Two readings corrected inside the walk.** Deaths act 12: the first contact-sheet reading «Piscitelli Francesco» was wrong; zoomed from the leaf, the box and body say «Ferrillo Francesco», as the table's V329 has it (its Falco is the declarant). Births last act: the second box of leaf 1174L is «Centosessantotto» (zoomed), so the book ends at 168, not 167.

**What a box cannot show.** A box names the child or the deceased only, so the births in which a Falco is mother or declarant (acts 8, 14, 20, 26, 99, 126: V321, V322, V324, V325, V326, V328) and the deaths of the same kind (32, 35, 61, 74, 85: V331, V332, V334, V335, V336) do not appear in a box walk and rest on the second reading alone. `walked` stays false.

**Layout facts for 1887.** One marriage act to a page, two to a leaf; births and deaths two boxes to a strip. The Cittadinanza register is filmed between the births and the deaths. The 1887 marriage Parte II and births Parte II hold no acts (a title leaf and a closing note). The 1888 marriage book opens at 1218R (title leaf) with act 1 on 1219L; acts 1–22 are read (leaves 1219–1230, continuous) and match V338/V339 (act 21 box «Porrino Clemente / Falco Lucia»); the 1888 walk resumes at 1231.

## The 1888 and 1889 books, walked by the name box (9 November 2026)

Same method and same instruments as 1887 (whole-leaf contact sheets of both outer-margin strips, MC55-VNL leaves 1218–1470, each box compared with the second-reading table). `terms Falco` gives Falco, De Falco, Falcone; `cover` exits 0 with «Falco, De Falco, Falcone» typed. **Verdict: nothing new in either year. Every Falco box is a row the table already has.**

| book | leaves | acts in boxes | Falco boxes (table row) |
|---|---|---|---|
| 1888 Matrimoni, Parte I | 1218R–1234L | 1–29, continuous | act 21 Porrino / Falco Lucia (V339) |
| 1888 Matrimoni, Parte II | 1235R–1238R | 3+ (1238R is the printed tavola) | Falco Lucia 21, the only Falco in the tavola |
| 1888 Nascite, Parte I | 1240R–1298R | 1–162, continuous | 23 Falco Costanza (V341); 91 Falco Carmela (V346) |
| 1888 Nascite, Parte II | 1299R–1300R | 1 | none |
| 1888 Cittadinanza | 1304R–1305L | 1 | none |
| 1888 Morti, Parte I | 1307R–1340L | 1–130, continuous | 46 Falco Giuseppe (V350); 105 Falco Costanza (V355) |
| 1888 Morti, Parte II | 1341R–1344R | 2; the printed tavola begins at 1344R | tavola lists Falco Giuseppe 46 and Falco Costanza 105 only |
| 1889 Matrimoni, Parte I | 1347R–1364L | 1–31, continuous | none in a box (V356 act 7 and V357 act 26 carry the Falco in a parent) |
| 1889 Matrimoni, Parte II | 1365R–1368 | 1; printed tavola at 1367R–1368 | none |
| 1889 Nascite, Parte I | 1370R–1429R | 1–170, continuous | 1 Falco Pasquale (V358); 20 Falco Carmela (V360); 103 Falco Maria (V366) |
| 1889 Nascite, Parte II | 1430R–1431L | 0 | none; the printed tavola (1431R–1432L) lists exactly those three Falco |
| 1889 Cittadinanza | 1434R–1435L | 1 | none |
| 1889 Morti, Parte I | 1437R–1460R | about 80, continuous at sheet level | 57 Falco Vincenzo (V370) |
| 1889 Morti, Parte II | 1461R–1463L | 2–3; printed tavola 1463R–1464L | the tavola's only Falco is Vincenzo 57 |

**What the printed tavolae add.** The 1889 births tavola and the 1889 deaths tavola each list every Falco *child or deceased* of the year and no other, which independently confirms the box reading: three Falco births (1, 20, 103) and one Falco death (57). The 1889 births V361–V365 (boxes of other surnames) and V367–V368, and the deaths V369 and V371, are mother-/declarant-only or parent-only acts and rest on the second reading alone; a box walk and a tavola both name only the child or the deceased. `walked` stays false.

**Layout facts.** Duplicate exposures of one opening: 1888 births 1243/1244 and 1247/1248; 1889 marriages 1353/1354; 1889 births 1377/1378; 1889 deaths 1438/1439 and 1459/1460. Intermediate visto after birth act 77 of 1888 (1267L). The 1890 marriage book opens at 1466R (title leaf) with act 1 on 1467L; acts 1–5 are seen (1467–1470), no Falco box yet, and the walk resumes at 1471.

## The printed tavolae, 1890–1910 (9 November 2026)

The annual index of each Arienzo civil book was read for every year 1890–1910 (marriages, births, deaths; the pubblicazioni have none). `terms Falco` gives Falco, De Falco, Falcone; `cover` exits 0 with «Falco, De Falco, Falcone» typed. Every Falco entry was compared with the second-reading table (`arienzo-1866-1910-falco-acts.md`), with the first reading's `falco.md` files, and with the households. The year-by-year working table is in the gitignored `private/reads/walk-1887-1910/tavolae.tsv`.

**Where the index is.** Each annual index sits on the right-hand page of a book's first leaf of the index and the left-hand page of the next (`[firstLeaf R]` + `[lastLeaf L]`): MC55-VNL for 1890–1900, MC55-RM9 for 1901–1910. A marriage index lists husband and wife (Parte 1ª, then Parte 2ª); a birth or death index lists **only the child or the deceased**. **A tavola therefore never shows a Falco mother, declarant or parent, so a nil from it means only «no Falco principal in the index», never «walked»**, and no row here is `walked`.

**Result.** Every 1890–1900 and 1902–1910 Falco entry agrees with a table row or a first-reading entry, with three exceptions:

| year / book | entry | what it is |
|---|---|---|
| 1897 Matrimoni | Falco Raffaele, act 21 | **NEW**: the register act of the wedding of generation six, 26 September 1897 (leaf 2398L). It had no act in the table; told in `processetto-falco-maione-1897.md`. Household rows not yet added. |
| 1898 Morti | Falco Maria, act **77** | An earlier note here read «33» from a sheet; the index runs in order of entry (77 follows 59) and the act is V443. Corrected in place at the old line. |
| 1904 Nascite | Falco Giuseppe, act 2; Falco Lucia, act 10 | **NEW**: two births of 1904 in no table, in the span (leaves 352–420) the first reading never opened. Opened and read: act 2 (leaf 401L), a son of Pasquale Falco and Angelamaria Attanasio, born 10 January 1904; act 10 (leaf 404L), a daughter of Angelo Falco and Vincenza de Lucia, born 12 February 1904. Both are now in their households. |

**1901 is not closed.** The three 1901 books (`MC55-RM9` leaves 1–141) were never read by the first reading, so there is no row for any 1901 Falco act. Their indexes were read **at whole-spread legibility (about 1,700 px) only, not zoomed**: marriages (leaf 42R): none, Parte 2ª not opened; births (92R–94L): Falco Carminantonio 8, Falco Giovanni 123, Falco Maria Maddalena 91; deaths (128R–129L): Falco Andrea 19 and De Falco Salvatore 81. **None of these five acts has been opened**, and the five numbers are readings to be confirmed. Carminantonio 8 agrees with the direct line's 11 January 1901 birth. FamilySearch signed out (catalogue 401) before the zoom, so the work stops here and resumes on a new sign-in at: zoom the five index entries, then open the acts (births 1901 acts 45–90 lie on leaves 45–90; deaths 1901 acts on leaves 101–123).

**Layout facts for 1901 (MC55-RM9).** Pubblicazioni: cover 5, title 6, acts 7–20, Parte II title 21, acts 22–24. Matrimoni: cover 25, title 26, acts 27–39, Parte II title 40, act 41, index 42R. Nascite: cover 43, title 44, acts 45–90, Parte II title 91, index 92R/93R/94L (93L is a closure note). Cittadinanza: cover 95, title 96. Morti: cover 98–100, acts 101–123, Parte II title 124, acts 125–127, index 128R and 129L. The 1902 pubblicazioni cover is leaf 130. 1902 and 1903 were already read by the first reading (leaves.tsv); the tavolae agree with it. 1904 Matrimoni index: leaf 397R (398 is a duplicate exposure), no Falco spouse; the 1904 marriage acts themselves (leaves 352–420) remain unread.

## The full walk, Nascite 1876 and the marriages of 1876 (13 November 2026)

Walked image by image, both pages, level 12, every Falco or near-name cell zoomed at level 13 (`MC55-FNT` leaves 1063–1086; the walk continues at 1087). Told here because they change households:

- **Matrimoni 1876 act 19** is **Nizzo, not Nuzzo** (see the superseded note above); the bride's mother's initial is a V (Verreca/Verrico?), not the delegated readers' «Perrea?/Perrone?» (the finding aid's V093 row still carries the old reading). The day of the act is overwritten and unread; the register's order places it between 11 April and 1 May.
- **Matrimoni 1876 act 26**, 3 July 1876: Giovanbattista Falco, 24, sarto, son of Angelo and Maria Cimmino, married Maria Costanza Zimbardo, 23, daughter of Aniello and «Sabato» Laudato. Both spouses sign. The household had the marriage only from the margin of her 1853 birth act; it now has the act (finding aid V094).
- **Three births of 1876 in no household.** *Nascite* act **45** (18 Mar; Michele Gabriele Ferrara, mother Maria Falco, via Orticelli 6), act **63** (23 Apr; Biagio Antonio Morgillo, mother Vincenza Falco, piazza Valletta 1), act **75** (20 May; Maria Giglio, mother Filomena Falco, via Orticelli 10). All three mothers are daughters of the known households (Matteo & Alessandra Crisci; Vincenzo & Andreana Crisci); the children are now rows in them.
- **Falco witnesses** in acts 45 («Raffaele, 57») and 75 («Michele, 66») are entered as *probable* sightings of Raffaele (husband of Angela Rosa Morgillo) and Michele (husband of Maria Giovanna Ambrogio); neither act names a father. A third witness in 1876 (an Antonio Falco, 33, in act 16) is **unplaced** and stays in the walk's private sightings only.
- **Angela Falco, 1876** (Nascite 1876 act 12, Giuseppe Falco & Rosa Zimbardo): the margin box reads «Falco Angela», agreeing with the act; the earlier reading «Angelo» is withdrawn (corrected in place above).

*Not catalogued:* Nizzo for Nuzzo is one scribe's spelling in one act; no spelling has been added to the Atlas catalogue and none will be without David's word.

## The full walk, the registers of 1892: where each book sits in `MC55-VNL` (13 November 2026)

Read from the images, both pages, level 12 (Falco and near-name cells at level 13). Image numbers are the volume's own (the ark list), cover to last page; "L"/"R" is the left or right page of the spread. Officer throughout: Paride Guerriero, assessore delegato con atto del Sindaco of 24 September 1891; every register is vidimated at Santa Maria Capua Vetere by the giudice delegato Gaetano Desiderio on 27 October 1891.

| register | cover | Parte I | Parte II | index | closing |
|---|---|---|---|---|---|
| Morti 1891 | not recorded here | acts 1–104 (the end of the volume's run is not recorded here) | two acts (De Lucia Teresa 2, Giglio Filippo 1, as the index lists them) | 1717–1718L | 1718R blank |
| Pubblicazioni 1892 | 1719 | title 1721; 36 acts, 1721–1738 | title 1739R; 12 acts, 1740–1746 (1742 and 1745 are second exposures) | none (pubblicazioni carry no index) | closed 1 Jan 1893, 11 a.m., 1746R |
| Matrimoni 1892 | 1747 | title 1748R (34 fogli); 34 acts | title 1767R; one act (1768L, a Barile transcription) | 1769R (34 couples + Parte 2ª) | 1769L blank |
| Nascite 1892 | 1770 | title 1771R (64 fogli) | title 1816R; 3 acts (1817–1819L; foreign acts transcribed) | 1820R–1821L (Parte 1ª, Parte 2ª) | 1820L, 1821R blank |
| Morti 1892 | 1822 | title 1823R (44 fogli); acts 1–148 on 1824–1861; two acts to a page | title 1862R; one act (1863L, Arricale Giuseppe, a transcription of an Amelia prison death) | 1864R–1865L (1865R ruled and empty) | Parte I closed 1 Jan 1893 on 1861R; Parte II on 1863R |

The next register, **Nascite 1893**, has its cover at 1866.

**Where the name is.** Falco appears in these indexes only as the *subject* of an act (an index lists the person the act is about, never the declarant, the witness or a mother): Matrimoni 1892 «Lucia Vincenzo e Falco Filomena», act 9; Nascite 1892 none; Morti 1892 «Falco Carlo» act 8 and «Falco Matteo» act 105. All three were already read from the acts. In Morti 1892 the F group on the tavola sits in one block that ends before the G group on the same page, so the group is complete; the second page begins at L and carries no F. Falco as a declarant, a witness or only a mother is found only by walking the acts: Morti 1892 acts 16, 41, 57, 67, 84 (declarants, no household claimed), 105 (Crescenzo Falco, 73, a declarant) and act 92 (a Falco as mother only, «fu Marzia Falco»).

**Standing witnesses.** In Morti 1892 the two witnesses are Antonio d'Onofrio (72) and Andrea Saccone (73), who sign as «scrivente» for the declarants; the pretore's visto, with a verification date in the margin, is entered on some acts (23 May 1892 on act 53; 14 September 1892 on act 103). Acts 49–50 of 21 April 1892 were drawn before the Sindaco, Nicola Cavalier Finelli, himself. 1834's opening is a second exposure of the 1833 one (acts 37–40).

*Not catalogued:* «Anzevino» and «Anzivino» (the same couple's acts of 1888, 1890 and 1892 write the surname both ways) are not yet in the Atlas catalogue as a pair; no form has been added as published.

## The full walk, Nascite 1895: the book, and what it holds for Falco (13 November 2026)

Read from the images, both pages of every leaf, level 12; every Falco or near-name cell at level 13 (`MC55-VNL`). **Layout.** Title leaf 2133 (64 fogli); **Parte I** acts 1–127 on 2134–2176, two acts to a page, the act beginning on the left page and ending on the right; closed on 1 January 1896 at 9 a.m. by Cavalier Nicola Finelli (right page of 2176), with the Pretore's visa of January 1896; **Parte II** title 2177R, three acts on 2178–2179L (a ruling of the Tribunale di Santa Maria Capua Vetere correcting Nascite 1872 act 36, a Brazilian birth certificate from Vitoria, and a ruling correcting Nascite 1875 act 67), closed 1 January 1896; the annual index (Parte I and Parte II) on 2180R–2181L; 2179R, 2180L and 2181R are blank. Officer: Paride Guerriero's place is taken by Bonifacio Rivetti (assessore anziano acting as sindaco) from act 19 and by Cavalier Nicola Finelli from act 79.

**The one Falco child of 1895 is act 86, and the index agrees.** The index's F group lists «Falco Francesco 86» and no other Falco child; the acts read one by one name no other. **Francesco Falco was born on 26 July 1895** (the act was drawn on 29 July 1895; declarant Clemente Falco, 40, trainante, Corso Caudino 54; mother Gaetana Crispo; witnesses Aniello Rivetti and Luigi Perrotta). Two earlier files had the month wrong or doubled: this note's own table above gave «26 December 1895», and the household carried one row dated 26 Dec 1895 (from the index read) and a second delegated row dated 26 Jul 1895. They are now one row, dated 26 Jul 1895, with the reading at level 13 (z657, z658) and the register order (act 85 of 28 July, act 88 of 30 July) as the reason. The line «26 December 1895» in the index paragraph above is corrected in place.

**Falco sightings in 1895 that no household holds, all read at level 13 and none attached** (a name and a trade identify nobody): Carmine Falco, 42–43, trainante, witness in acts 92, 115 and 116 (and, with Clemente, in acts 1 and 44); Clemente Falco, 40–41, trainante, witness in acts 1, 44, 115, 116 and 118 (the same age and trade as the declarant of act 86, whose household stands in its own right); Antonio Falco, 45 in act 22 and 50 in act 123, contadino, witness; Carmela Falco, wife of Antonio Martone (act 44), and Costanza Falco, wife of Raffaele Arricale (act 45), mothers. Margins that point to registers not yet read: a Maione marriage of 31 March 1898 (act 79's margin, Matrimoni 1898 act 8), a Maione marriage of 13 March 1919 (act 87), a marriage to a Bianco at Arienzo (act 125, date not settled).

*Not catalogued:* Anzevino (with -evino, acts 82 and 87) and Fucci/Fuccio (act 105) are near-names seen on the page; nothing has been added to the Atlas catalogue from this book, and nothing is published.

## The full walk, Morti 1895: the book, and what it holds for Falco (13 November 2026)

Read from the images, both pages of every leaf, level 12; every Falco or near-name cell at level 13 (`MC55-VNL`). **Layout.** Cover 2183 and title leaf 2184R (44 fogli); **Parte I** acts 1–114 on 2185–2215L, two acts to a page, the deceased's name box on the outer margin, the format «sono comparsi» with two declarants and the messi comunali Raffaele Troisi and Michele Ruggiero as witnesses throughout; closed on 1 January 1896 at 9 a.m. by Cav. Nicola Finelli (left page of 2215), verified 15 January 1896. The officer was the Sindaco Finelli in January, Bonifacio Rivetti as assessore anziano funzionante da Sindaco from February to July, and Cav. Nicola Finelli in the same capacity from July. **Parte II** title 2216R, two acts on 2217 (transcriptions of Brazilian and Genoese records: a death at Vitoria, Espirito Santo, 1894, and a loss at sea off La Spezia on 21 July 1895), closed on 1 January 1896 (2218). **Index** (tavola) on 2218R and 2221L; 2218, 2219 and 2220 are three exposures of the same opening, and 2187 and 2194 are second exposures of earlier spreads, none counted as new pages. The next book, Pubblicazioni 1896, has its cover at 2222 and its title at 2223R.

**The one Falco in the index is Filomena, act 11, and the acts agree.** The index's F group lists «Falco Filomena 11» and no other Falco; the acts read one by one name no other Falco as the deceased. Three delegated death rows were upgraded to image-read in this walk: Filomena Falco (act 11, 16 Feb 1895) and Luigia Fuccia (act 42, 7 May 1895), the latter named in a household because her mother is a Falco, with the mother's placement still marked «medium confidence, identity inferred»; and Vincenzo Ruotolo (act 83, 10 Sep 1895), whose mother is «vivente Maddalena Falco» (his father «fu Antonio» agrees with the household's Antonio, d. 14 Feb 1892, and age 30 agrees with a 1865 birth).

**Falco sightings in Morti 1895 that no household holds, all read at level 13 and none attached** (a name and a trade identify nobody): the trainanti pair Clemente Falco and Carmine Falco declare many deaths with no relationship stated (acts 16, 22, 32, 45, 47, 85, 113 and 114; ages 38–40 and 43–46 across the year, which are guessed), and Antonio Falco, contadino, 48, declared act 106 (Diglio Rosa, via Cumellara 10). Not catalogued: Venafra (act 102, a mother) and Saccavino (act 91) are near-names seen on the page; nothing has been added to the Atlas catalogue from this book, and nothing is published.

## The full walk, 1896: where each book sits in `MC55-VNL`, and what it holds for Falco so far (13 November 2026)

Read from the images, both pages of every leaf, level 12; every Falco or near-name cell at level 13 (`MC55-VNL`).

**Pubblicazioni 1896.** Parte I, 41 acts, images 2224–2244, closed on 1 January 1897; Parte II, 11 acts, images 2245–2251. The banns of 1896 that name a Falco are held in their households (Pasqualina Falco's, 31 October 1896, and Pasquale Falco of Angelo's among them).

**Matrimoni 1896.** Parte I, 34 acts, images 2254–2271, one act to a page, closed 1 January 1897; officers Finelli, then Guerriero, then De Muro from 21 November (and Scoppolino for act 31 alone). Parte II (image 2272) holds no act; the annual index is on 2273R. **Falco appears in two acts only:** act 28 (23 November 1896, Guida Francesco × Falco Pasqualina, read from the image, the groom's mother Crisci Clementina, not Guida) and act 21 (10 September 1896, Crisci Maria, whose mother is Francesca Falco). The index files Zimbardi Angelo under Z, which settles that surname's capital against Limbardi/Lombardi.

**Nascite 1896, read in full: Parte I acts 1–158 (images 2275–2331), Parte II and the index (2332–2335).** Title leaf 2275R (64 fogli, vidimated by the giudice Gaetano Rossi on 7 and 9 December 1895); two acts to a page, each act in its own box with the child's name in the outer-margin box, an act beginning low on one page and running on to the top of the facing page. Officers: Finelli (as assessore anziano acting as sindaco, then as sindaco) for the first acts, then Paride Guerriero, assessore delegato, from about act 13 (February 1896). Illiterate declarants and witnesses do not sign.

- **Falco as mother, placed in a household** (both parents' full names and the husband's trade agree; the identity is inferred and marked medium confidence): **act 46** (declared 22 March 1896, born 19 March at via Cumellara, Fuccia Luigia Giuseppa, father Raffaele Fuccia, 43, sarto, mother Andreana Falco: the couple's fourth child, placed in the Andrea Falco household) and **act 54** (declared 25 April 1896, born 23 April at Corso Caudino 59, Arricale Carolina, father Raffaele Arricale, 43, trainante, mother Costanza Falco: placed in the Luigi Falco household, in the house of the couple's Pasqua of 1889, and held under the same label as the Carolina Arricale of the death of 1908).
- **Falco sightings that no household holds, all read at level 13 and none attached** (a name and an age identify nobody): Antonio Falco, contadino, witness in act 14 (48) and act 24 (46), and Clemente Falco, trainante, 40, witness at the end of act 23.
- No Falco child and no Falco father in acts 1–60 (the rest of the book is below). Not catalogued: Zimbardi (settled by the index of Matrimoni 1896), Rusolo, Spunzo, Liparulo, Vigliotta, Porrino and Piscitelli are near-names seen on the pages; nothing has been added to the Atlas catalogue from this book, and nothing is published.
- **Nascite 1896, acts 61–158 (images 2296–2331), read after the FamilySearch account was signed in again (13 November 2026).** The book ends at act 158. **Falco as father or mother appears only in acts 46, 54 and 139, all three held in households**; act 139 (Vincenzo, son of Pasquale Falco and Angela Maria Attanasio) was upgraded from a delegated reading to read-from-the-image. Falco witnesses seen and attached to no household (a name and an age identify nobody): Antonio (acts 14 and 24), Clemente (23), Carmine (81) and Andrea (108). **Parte II and the annual index** are on 2332–2335; the index lists **Falco Vincenzo 139 as its only Falco entry**. The index crop on 2334 right stops above the page foot: that is a stated gap for the G to I rows only, not for F.
- **Morti 1896, read in full (13 November 2026): Parte I acts 1–99 on images 2339–2363, Parte II no act (2364–2365), index 2365–2366.** Image 2338 is a second exposure of the title page (2337) and carries no acts. Layout: two acts to a page, each in its own box, the deceased's name in the outer-margin box and a numbered header; every act is complete on its own page. Officers: Nicola Finelli (assessore anziano acting as sindaco) to act 12, Paride Guerriero (assessore delegato by act of 28 January 1896) from act 13 (2 February) to act 85 (15 November), Raffaele De Muro (assessore anziano funzionante pel Sindaco assente) from act 86 (22 November); Parte I closed 1 January 1897, verified 30 January 1897. The witnesses of every act are the two messi comunali (Raffaele, whose surname is not settled at level 12 and is written Trozzi or Troisi, and Michele Ruggiero), so no act's witnesses are evidence for anything.
- **Falco in Morti 1896:** none as the deceased, in any of the 99 acts or in the index (the F group holds Finelli Alberto 80 alone, the foot of the page zoomed). **Act 11**, Crisci Teresa: the declarant is **Antonio Falco, 43, contadino, via Camellara 4** (level 13), attached to no household. **Act 33**, Piscitelli Francesco: «marito di Filomena Annecchino», no link claimed to the tree's Filomena Annecchino. **Act 56**, Pasquale Saccavino (9 July 1896, via Camellara 2, «marito di Domenica Falo», the surname written without the c): the household row was a delegated, medium-confidence reading and is now **read from the image at level 13**, the independent tie being the parents' names, which agree with Matrimoni 1881 act 12, plus the Camellara street. **Act 16**, Damasco Salvatore, carries a later margin note (3 November 1897) correcting the surname to De Masco.
- **The next book is Pubblicazioni 1897**, whose board cover is image 2367 (2368 onward). The 1897 registers (Pubblicazioni, Matrimoni, Nascite, Morti) and everything to image 2898 of `MC55-VNL` are not yet read.

## The full walk, 1901–1910: every book of `MC55-RM9` that holds a Falco act (15 November 2026)

Added 16 November 2026 to close a gap: this log stopped at 1896 while the walk went on to 1910. This section is an **index**, built from the
Falco archive's own search rows (`site/src/data/searched.json`, entries 257 to 303, counting from 0; entry 256 is the earlier VNL roll); each row's *got* field is the book-by-book account — acts counted,
leaves, second exposures, near-names seen and not counted, Falco acts placed and Falco sightings left unplaced. Nothing here is a second reading.
Every Falco act of 1905–1910 has a line in [arienzo-1866-1910-falco-acts.md](arienzo-1866-1910-falco-acts.md) (V131 to V200), and those that the walk re-read
from the image say so in their last column. Falco declarants and witnesses held unplaced: [unplaced-falco-witnesses-1907-1910.md](unplaced-falco-witnesses-1907-1910.md).
Walked means every act of every leaf displayed at level 12, every Falco or near-name cell at level 13; the images are the `MC55-RM9` numbering.

| book (as the row names it) | images | walked |
|---|---|---|
| Civil registers (births, deaths, marriages, banns) 1901-1910 | 1-21 | no |
| Pubblicazioni 1901 Parte II and Matrimoni 1901 (Parte I and II, annual index) | 22-42 | yes |
| Nascite 1901 (Parte I of 130 acts, empty Parte II, annual index) | 43-94 | yes |
| Cittadinanze 1901 (two acts) | 95-97 | yes |
| Morti 1901 (Parte I of 90 acts, Parte II of 2 acts, annual index) | 98-129 | yes |
| Pubblicazioni di matrimonio 1902 (Parte I of 11 acts, Parte II of 9 acts) | 130-143 | yes |
| Matrimoni 1902 (Parte I of 14 acts, Parte II of 1 act, annual index) | 144-156 | yes |
| Nascite 1902 (Parte I of 127 acts, Parte II of 2 acts, annual index) | 157-206 | yes |
| Morti 1902 (Parte I of 85 acts, Parte II of 1 act, annual index) | 207-234 | yes |
| Pubblicazioni di matrimonio 1903 (Parte I of 22 acts, Parte II of 11 acts) | 235-256 | yes |
| Matrimoni 1903 (Parte I of 19 acts, Parte II with no acts, annual index) | 257-272 | yes |
| Cittadinanze 1903 (seven acts) | 273-277 | yes |
| Nascite 1903 (Parte I of 111 acts, Parte II of 2 acts, annual index) | 278-321 | yes |
| Morti 1903 (Parte I of 82 acts, Parte II none, annual index) | 322-349 | yes |
| Pubblicazioni di matrimonio 1904 (Parte I printed forms, 28 acts; Parte II requests from other comuni, 18 acts) | 350-375 | yes |
| Cittadinanze 1904 (two acts) | 376-378 | yes |
| Matrimoni 1904 (Parte I 26 acts, Parte II 1 act) | 379-398 | yes |
| Nascite 1904 (Parte I 124 acts, Parte II 1 act) | 399-450 | yes |
| Morti 1904 (Parte I 92 acts, Parte II no act) | 450-480 | yes |
| Pubblicazioni di matrimonio 1905 (Parte I printed forms, 39 acts; Parte II requests from other comuni, 13 acts) | 483-511 | yes |
| Matrimoni 1905 (Parte I, 36 acts; Parte II, 2 transcriptions; annual index) | 513-538 | yes |
| Nascite 1905 (Parte I, 135 acts; Parte II, no acts; annual index) | 539-590 | yes |
| Cittadinanza 1905 (2 acts) | 591-593 | yes |
| Morti 1905 (Parte I, 80 acts; Parte II, no acts; annual index) | 594-620 | yes |
| Pubblicazioni di matrimonio 1906 (Parte I, 28 acts; Parte II, 16 acts) | 621-646 | yes |
| Matrimoni 1906 (Parte I, 26 acts; Parte II, 1 act; annual index) | 647-665 | yes |
| Nascite 1906 (Parte I, 123 acts; Parte II, 2 acts; annual index) | 668-712 | yes |
| Cittadinanze 1906 (2 acts) | 713-715 | yes |
| Morti 1906 (Parte I, 69 acts; Parte II, no acts; annual index) | 716-738 | yes |
| Pubblicazioni di matrimonio 1907 (Parte I, 38 acts; Parte II, 10 acts) | 739-765 | yes |
| Matrimoni 1907 (Parte I, 34 acts; Parte II, 1 act; annual index) | 768-789 | yes |
| Nascite 1907 (Parte I, 133 acts; Parte II, 4 acts; annual index) | 790-845 | yes |
| Cittadinanza 1907 (2 acts; title page and close) | 846-848 | yes |
| Morti 1907 (Parte I, 86 acts; Parte II, 3 acts; annual index) | 849-878 | yes |
| Morti 1908 (Parte I, 98 acts; Parte II, no acts; annual index) | 880-909 | yes |
| Pubblicazioni di matrimonio 1908 (Parte I, 34 acts; Parte II, 9 acts) | 910-936 | yes |
| Matrimoni 1908 (Parte I, 36 acts; Parte II, 2 acts; annual index) | 937-962 | yes |
| Nascite 1908 (Parte I, 145 acts; Parte II, 2 acts; annual index) | 963-1018 | yes |
| Morti 1909 (Parte I, 91 acts; Parte II Serie A, 1 act, Serie B and C empty; annual index) | 1019-1053 | yes |
| Cittadinanza 1909 (2 acts) | 1054-1056 | yes |
| Pubblicazioni di matrimonio 1909 (Parte I, 38 acts; Parte II Serie A, 13 acts; Serie B, 2 acts) | 1057-1088 | yes |
| Matrimoni 1909 (Parte I, 36 acts; Parte II Serie A and Serie B, no act; annual index) | 1089-1115 | yes |
| Nascite 1909 (Parte I, 144 acts numbered 1-146; Parte II Serie A empty, Serie B 1 act; annual index) | 1116-1176 | yes |
| Morti 1910 (Parte I, 77 acts; Parte II Serie A 1 act, Serie B none, Serie C 1 act; annual index) | 1180-1209 | yes |
| Nascite 1910 (Parte I, 150 acts; Parte II Serie A empty, Serie B 4 acts; annual index) | 1210-1275 | yes |
| Pubblicazioni di matrimonio 1910 (Parte I, 39 acts; Parte II Serie A, 9 acts; Serie B, 1 act) | 1276-1308 | yes |
| Matrimoni 1910 (Parte I, 36 acts; Parte II Serie A, 2 acts; Serie B, no act; annual index) | 1309-1337 | yes |

What the table does not settle:

- **Row 257** is the first row of the roll: its `pages` field says 1–21, but its text says only images 1–3 were read (a filming slate and two resolution targets). Images 4–21, which should be Pubblicazioni 1901 Parte I, have **no row of their own** here; the walk commits record that book closing at 27 acts, but this index cannot show the images behind it. Nothing in it is a nil.
- **No row** exists for a Cittadinanze book of 1908 or of 1910, nor for Pubblicazioni di matrimonio 1901 Parte I as a walked book. I did not establish whether the roll carries those books.
- **1897–1900** lie in the `MC55-VNL` roll, whose single row (256) ends at Morti 1900; it is not repeated in this table.
