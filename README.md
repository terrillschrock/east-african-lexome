# East African Lexome (EALex)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25631929.svg)](https://doi.org/10.5281/zenodo.25631929)

A comprehensive, machine-readable lexical database for the languages of Eastern Africa, built as research infrastructure for Africanist etymology and historical linguistics in an age of big — or at least bigger — data and computational methods.

EALex aims to bring "lexomics" to a region whose linguistic richness has long been studied through patchwork sources rather than as an integrated whole. The project is structured as a lexical "genome" or **lexome**: a registry of the lexical roots and stems from which each language's lexicon is generated, rather than a catalog of every form each language has ever produced. The goal is to document the etymological substrate of East African languages, organized for both cross-linguistic comparison and language-specific lexicography.

## Scope

EALex covers **446 languages** spoken across **ten Eastern African nations**: Burundi, Eritrea, Ethiopia, Kenya, Rwanda, Somalia, South Sudan, Sudan, Tanzania, and Uganda. The languoid inventory mirrors Glottolog CLDF v5.4 (pinned; regenerated on each Glottolog release rather than edited in place), with four documented divergences where regional expertise or the documentation literature warranted it: two dialects promoted to languages (Sengwer, Labwor), one language with no Glottolog entry (Ketebo), and one identifier correction. See the Languages section of [SCHEMA.md](SCHEMA.md) and [RECONCILIATION.md](RECONCILIATION.md).

The languages span many families. The largest are Atlantic-Congo (170 languages, largely Bantu), Afro-Asiatic (64), and Nilotic (59), followed by Central Sudanic, Ta-Ne-Omotic, Nubian, Surmic, Heibanic and others, plus 19 isolates and unclassified languages.

About 43 percent of the languages in scope (190 of 446) are classified as threatened, shifting, moribund, or nearly extinct under Glottolog's Agglomerated Endangerment Status (AES) ratings, and a further 27 are extinct, making documentation efforts time-sensitive.

## What's in the lexome

EALex's data model has three core entities:

- **Forms** — lexical roots, stems, and admitted compounds drawn from each language's lexicon. The data model is *root-centric*: broad IPA transcription and cognate identification target the root, since that's where etymological comparison happens. Morphological analysis describes how the citation form decomposes into the root plus any inflectional or derivational material. Spontaneously inflected forms, transparent derivations, and multi-word expressions are excluded by design.
- **Meanings** — semantic nodes that one or more languages have lexicalized. The registry contains both densely-attested comparative concepts (drawn from SIL CAWL, Leipzig-Jakarta, Swadesh, and community contributions) and sparsely-attested language-specific senses surfaced during import. A meaning's position on the core-to-satellite continuum is observed from attestation density, not assigned a priori.
- **Languages** — the 446 East African speech varieties in scope, with geographic, genealogical, sociolinguistic, and per-language citation-policy metadata.

A separate `MeaningRelations` table (not yet exported) records explicit semantic relationships between meanings — synonymy, colexification, taxonomic siblings, attested semantic shifts — providing a home for emic observations about how specific languages organize semantic space.

For the full data model, see [SCHEMA.md](SCHEMA.md).

The public files contain only data cleared for publication. The master spreadsheet they are generated from also holds private working material, including contact details of people involved in the project, which is never published (see [ETHICS.md](ETHICS.md)).

## Goal

The project's working target is **one million attested lexical roots and stems** — an average of roughly 2,400 entries per language.

## Data format

EALex is published in [CLDF (Cross-Linguistic Data Format)](https://cldf.clld.org/) at the top level, with extensions documented in SCHEMA.md to support EALex's lexome model. The CLDF dataset describes the full lexome, including language-specific senses.

The `cldf/` folder contains:

| File | Contents |
|---|---|
| `languages.csv` | The 446 languages with Glottocodes, ISO codes, coordinates, family classifications, country assignments, and AES endangerment ratings |
| `languagenodes.csv` | The Glottolog families and subfamilies above those languages, used for loan donors known only to a group |
| `parameters.csv` | The meaning registry (called `MeaningTable` in the master spreadsheet; CLDF calls these parameters), with Concepticon IDs and semantic domains where applicable, and `Broader_ID` links from specific to more general meanings |
| `forms.csv` | Attested lexical forms with their roots (grouped by `Root_ID`), morphological analysis, plurals, segmentations, and source provenance |
| `cognates.csv` / `cognatesets.csv` | **Etymon-based cognates**: each set groups all reflexes of one etymon, *including borrowed ones*, and a `Transmission` column marks each as inherited, borrowed or unknown (see [SCHEMA.md](SCHEMA.md#etymon-based-cognates)). 525 Kuliak sets so far (1,432 root-level judgments), with segment slices and alignments |
| `borrowings.csv` | Loanwords, each linked to its donor language and, when attested, donor form |
| `morphlabels.csv` | The labels used in morphological analyses, with their meanings, per language |
| `partsofspeech.csv` | The 15 coarse part-of-speech codes, and how each source's own labels map onto them |
| `orthographies.csv` | A registry of orthographic systems and transliteration conventions used in source materials |
| `sources.bib` | The sources cleared for publication (openly licensed, or used with the rights holder's permission) |
| `Wordlist-metadata.json` | The CLDF schema describing the dataset structure |

**Prefer a spreadsheet?** [EALex.xlsx](EALex.xlsx) in the top folder holds the same data in one Excel workbook, with one tab per file above plus a sources tab. It opens in Excel, LibreOffice or Google Sheets. To get it, click the file and then the download button. The CSV files in `cldf/` are the authoritative version, and the workbook is regenerated from them with every update.

A column-by-column guide to the newer fields is in [FIELDS.md](FIELDS.md). The `MeaningRelations` table described in SCHEMA.md is not yet exported.

Semantic domain tagging uses the SIL Rapid Word Collection (RWC) hierarchy under CC BY-SA 4.0. RWC domain IDs serve as etic organizational scaffolding rather than claims about indigenous semantic structure.

## Project status

EALex is in the **early data phase**. The three Kuliak languages of Uganda are in as inaugural datasets: Ik (5,448 forms, mainly from Schrock 2017), Soo (1,660 forms, from Bernd Heine's materials) and Nyang'i (859 forms, mainly from Samuel Beer's materials, with additions from Heine 1976), with Kuliak cognate sets and loanwords recorded. See [RELEASE_NOTES.md](RELEASE_NOTES.md) for what the current version contains and what is not yet included.

Active work:

1. Kuliak: first DOI release, and continued cognate and loan work
2. Southern Nilotic: Pökoot and Sengwer data in preparation for import
3. Openly licensed dictionaries of Ruuli, Beja, and Moro in pipeline
4. Eastern Nilotic and Great Lakes Bantu on the horizon
5. Systematic source acquisition and lexical data harvesting, language by language

## Contributing

EALex is currently maintained as a **curated dataset** by the project lead, with a view toward opening more broadly to trusted collaborators as the project matures.

### Lexical data contributions

Lexical data is contributed through spreadsheets rather than through GitHub directly, so linguists and area specialists don't need to know version control. There are two ways to work:

**Shared Google Sheet (preferred).** The project lead sets up a Google Sheet for your contribution, based on the EALex template, and shares it with you. You enter or paste your data directly. The project lead can follow along, answer questions and resolve problems as the work goes, so the data needs little back-and-forth once it's done. You need a Google account to edit.

**Emailed spreadsheet.** If you'd rather work offline or don't use Google, the project lead will send you the template as an Excel file. You fill it in and email it back.

To contribute:

1. Email **terrill.schrock@gmail.com** with a brief description of what you'd like to contribute (e.g., "wordlist for [language]" or "regional concept additions in domain X"), and say which way you'd like to work.
2. The project lead will share a Google Sheet or send the template spreadsheet.
3. Complete the spreadsheet. A shared sheet is done when you say so. An emailed one, when you send it back.
4. Contributions are integrated into the master dataset and acknowledged in the project's release notes and in the data itself, through a source record in the contributor's name.

A lexome covering 446 languages is far beyond what one person can build. EALex depends on the knowledge and data of researchers working on many languages and language families across the region, from well-studied languages to those with little documentation. If you work on a language in scope, your contribution is welcome, whether it's a full dictionary, a wordlist, or corrections to data already in EALex. The SourceTable shows where documentation is thinnest, so EALex also serves as a map of where contributions would help most.

All contributors are asked to review the project's [Ethics Statement](ETHICS.md) and the [Contributing Guide](CONTRIBUTING.md). They describe how published-source data and direct contributions are handled, the takedown and correction process, and EALex's broader ethical commitments.

### Issue reports

For data corrections, new language proposals, source additions, and general questions, please use the [Issues](../../issues/new/choose) tab to submit a structured report.

## Citation

> Schrock, Terrill (2026). *East African Lexome (EALex): A Comparative Lexical Database for East African Languages.* Version 0.2.0. Zenodo. https://doi.org/10.5281/zenodo.25631930

This DOI identifies version 0.2.0 exactly; cite it when you need a fixed reference to the data you used. To refer to EALex in general, use the all-versions DOI, which always resolves to the latest version: https://doi.org/10.5281/zenodo.25631929.

## License

The EALex dataset is released under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), matching the licensing of Glottolog and the broader open comparative linguistics ecosystem.

EALex's semantic domain tagging draws on the SIL Rapid Word Collection domain hierarchy, which is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). EALex uses RWC domain IDs as reference annotations; any extensions to the hierarchy developed within EALex will be published as separately-licensed CC BY-SA artifacts. See [LICENSE.txt](LICENSE.txt) for full licensing details.

## Maintainer

EALex is maintained by **Terrill B. Schrock**, a linguist with eight years of fieldwork on Ik, one of three remaining Kuliak languages of northeastern Uganda. Author of *A Grammar of Ik* (LOT, 2014) and *The Ik Language: Dictionary and Grammar Sketch* (Language Science Press, 2017).

## A note on AI collaboration

EALex is built with substantial help from Anthropic's Claude AI, used as a working collaborator throughout the project. Claude helped shape the documentation and data model and now writes and runs the import scripts, applies the maintainer's conventions across datasets (orthography, tone, segmentation, roots, POS), proposes meaning links, semantic-domain tags, and cognate candidates, and keeps the master and its CLDF export up to date. The maintainer reviews all AI output, and every scholarly decision remains his. See the [Ethics Statement](ETHICS.md) for details.

## Acknowledgements

EALex builds on the open scholarly infrastructure of [Glottolog](https://glottolog.org), [Concepticon](https://concepticon.clld.org), [CLDF](https://cldf.clld.org), [SIL International](https://www.sil.org), and the SIL [Rapid Word Collection](https://www.rapidwords.net) semantic domain hierarchy, as well as the descriptive labor of generations of Africanist linguists whose work fills the SourceTable. The project also draws on the network and community of the [Rift Valley Network](https://www.riftvalley.net).
