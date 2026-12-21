# Language inventory reconciliation — 2026-08-31

> **Status: historical record.** The durable rules established here — inventory
> scope, documented divergences from Glottolog, and the resync procedure — now
> live in `SCHEMA.md` under "Languages", which is the authoritative reference.
> This file records what changed on this date and why, and is kept for audit.

Reconciles `EALex_Master.xlsx` (LanguageTable) and `African_Language_Catalog.xlsx`
(Eastern Africa sheet) against a single regenerated inventory.

**Result: 446 languoids, identical in both files.** (Originally reconciled at 460; sign languages and pidgins/creoles were subsequently excluded by project decision.) Verified by set comparison on
Glottocode: symmetric difference is empty, and no Glottocode now appears in more
than one region sheet of the catalog.

## Why the two files disagreed

The 422 vs 400 gap was not one error. It decomposed as:

- The catalog partitions Africa into five **mutually exclusive** regions, so
  cross-border languages sit in one sheet only (Zande and the Banda cluster in
  Central Africa, Kanuri in West Africa). The two files were never built to the
  same scope rule, and neither rule was written down.
- 29 languages were in EALex and absent from the catalog entirely.
- 12 were in the catalog's East sheet and absent from EALex, including Swahili,
  Alur, Kakwa and Nubi.
- 48 further Glottolog languages met a plain "spoken in the ten countries" test
  but were in neither file.

## Source

`glottolog-cldf` **v5.3** (pinned tag, not `master`), retrieved 2026-08-31.
Names, ISO codes, coordinates, family, and AES endangerment are taken from it.

## Scope rules applied

| Rule | Decision |
|---|---|
| Geographic | A languoid is in scope if it is **primarily** spoken in the ten East African nations, not merely present there. |
| Operationalisation | Glottolog's centre-point coordinate must fall inside one of the ten countries. Single-country languoids are in scope automatically. Where coordinates are absent, a majority-of-listed-countries test is used. |
| Level | Glottolog `level = language` only, plus the two documented promotions below. |
| Categories included | ordinary, extinct, unclassifiable, pidgin/creole, sign language. |
| Categories excluded | bookkeeping nodes (Glottolog placeholders), unattested (no linguistic data exists). |

Under this rule Zande, Central Kanuri, Adamawa Fulfulde, Ta'izzi-Adeni Arabic and
American Sign Language fall out; Swahili, Alur, Kakwa and Nubi come in.

## Documented divergences from Glottolog

| Languoid | Divergence | Rationale |
|---|---|---|
| Sengwer (`seng1286`) | Glottolog codes it a **dialect** of Markweeta (`mark1255`); EALex treats it as a language. | Project decision. Sengwer/Cherang'any is treated as distinct in the documentation literature. |
| Labwor (`labw1238`) | Glottolog codes it a **dialect** of Acholi (`acol1236`); EALex treats it as a language. | Project decision. |
| Ketebo | No Glottocode or ISO 639-3 assigned. | Included on ethnolinguistic grounds; identifier absence documented in the row. |
| Lango-Logire-Logir | EALex `lang1322` retained; the catalog previously carried `imot1234`. | `imot1234` is Imotong, a *dialect* node. EALex was correct. |

## Endangerment

Regenerated wholesale from AES v5.3. The previous column matched no Glottolog
release (204–211 of 422 across v5.0–v5.3) and was not a Glottolog join; its
provenance could not be recovered. No local overrides are currently in force.

Distribution: not endangered 236 · threatened 83 · shifting 89 · moribund 13 ·
nearly extinct 4 · extinct 29 · unrated 6.

## Resync to v5.4 (December 2026)

Resynced to `glottolog-cldf` **v5.4** (pinned tag) on 2026-12-21. Names, ISO codes,
coordinates, countries, family and level were unchanged for all 445 languages with a
Glottocode, and v5.4 adds no new languages in the ten countries. Changes applied:

- Endangerment (AES): Terik not endangered → shifting; Hehe and Kerewe not endangered → threatened.
- Language node `sida1247` renamed Sidaama-Hadiyya-Kambaata → Northern Highland East Cushitic (EALex ID `lexome_shka-nd` unchanged).
- Njalgulgule (`njal1239`) is now classified under Nyala Dajuic within Western Dajuic. Its Subfamily value is project-owned and was left as Western Dajuic.
- LanguageTable `Source_Name` now reads `Glottolog CLDF v5.4` for every language with a Glottocode (it previously mixed v5.2 and v5.3 labels; all names were checked against v5.3 and v5.4).

## Open items

1. **Geographic edge cases.** Country resolution was tested against Natural Earth
   1:110m polygons, which are too coarse to settle points within roughly 25 km of
   a border. Where the polygon test disagreed with Glottolog's country list, the
   country list was kept and nothing was removed. Applied wholesale, the polygon
   test wanted to drop Dahalik, Makonde, Nyakyusa-Ngonde and Segeju, which is
   plainly wrong; it is recorded here as unreliable at that scale.
2. **Nyiha — resolved, both excluded.** Neither `nyih1239` (Malawi) nor
   `nyih1240` (Tanzania) has a centre point inside the ten countries: the first
   falls in Malawi about 1 km from the border, the second in Zambia about 6 km
   from it. Both were excluded under the primarily-in-region rule. Note that the
   margins are below the resolution of the boundary data, so this is a rule-
   consistent decision rather than a confident geographic one.
3. **Mushungulu** (`mush1238`) was in the catalog; EALex carries
   Zigula-Mushungulu (`zigu1244`). Possible lump/split conflict, not resolved.
4. **Ngasa country.** Recorded as Kenya in both files. Glottolog's coordinate
   (−2.977, 37.528) falls on the **Kenyan** side of the border, so the recorded
   country is consistent with the coordinate. The substantive literature
   (Ethnologue, ELP, Ngara 2014) places the language on the eastern slopes of
   Kilimanjaro in **Tanzania**. Coordinate and literature disagree; the
   literature is the better authority and the country is probably wrong.
5. **Subfamily** is blank for the added rows; Glottolog exposes no equivalent field.
6. **Unclassifiable rows carry no coordinates or ISO codes** — Glottolog has none
   for them. They are recorded with a Comment noting the category.
