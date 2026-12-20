# East African Lexome (EALex)

A comprehensive, machine-readable lexical database for the languages of East Africa — designed as research infrastructure for African historical linguistics in the era of computational and quantitative methods.

EALex aims to bring "lexomics" to a region whose linguistic richness has long been studied through patchwork sources rather than as an integrated whole. The project is structured as a **lexome**: a registry of the lexical roots, stems, and admitted compounds from which each language's lexicon is generated, rather than a catalog of every form each language has ever produced. The goal is to document the etymologically heritable substrate of East African languages, organized for both cross-linguistic comparison and language-specific lexicography.

## Scope

EALex covers **446 languages** spoken across **ten East African nations**: Burundi, Eritrea, Ethiopia, Kenya, Rwanda, Somalia, South Sudan, Sudan, Tanzania, and Uganda. The languoid inventory mirrors Glottolog CLDF v5.3 (pinned; regenerated on each Glottolog release rather than edited in place), with four documented divergences where regional expertise or the documentation literature warranted it: two dialects promoted to languages (Sengwer, Labwor), one language with no Glottolog entry (Ketebo), and one identifier correction. See the Languages section of [SCHEMA.md](SCHEMA.md) and [RECONCILIATION.md](RECONCILIATION.md).

The languages span many families. The largest are Atlantic-Congo (170 languages, largely Bantu), Afro-Asiatic (64), and Nilotic (59), followed by Central Sudanic, Ta-Ne-Omotic, Nubian, Surmic, Heibanic and others, plus 19 isolates and unclassified languages.

About 42 percent of the languages in scope (187 of 446) are classified as threatened, shifting, moribund, or nearly extinct under Glottolog's Agglomerated Endangerment Status (AES) ratings, and a further 27 are extinct, making documentation efforts time-sensitive.

## What's in the lexome

EALex's data model has three core entities:

- **Forms** — lexical roots, stems, and admitted compounds drawn from each language's lexicon. The data model is *root-centric*: broad IPA transcription and cognate identification target the root, since that's where etymological comparison happens. Morphological analysis describes how the citation form decomposes into the root plus any inflectional or derivational material. Spontaneously inflected forms, transparent derivations, and multi-word expressions are excluded by design.
- **Meanings** — semantic nodes that one or more languages have lexicalized. The registry contains both densely-attested comparative concepts (drawn from SIL CAWL, Leipzig-Jakarta, Swadesh, and community contributions) and sparsely-attested language-specific senses surfaced during import. A meaning's position on the core-to-satellite continuum is observed from attestation density, not assigned a priori.
- **Languages** — the 446 East African speech varieties in scope, with geographic, genealogical, sociolinguistic, and per-language citation-policy metadata.

A separate `MeaningRelations` table records explicit semantic relationships between meanings — synonymy, colexification, taxonomic siblings, attested semantic shifts — providing a home for emic observations about how specific languages organize semantic space.

For the full data model, see [SCHEMA.md](SCHEMA.md).

The public files contain only data cleared for publication. The master spreadsheet they are generated from also holds private working material, including contact details of people involved in the project, which is never published (see [ETHICS.md](ETHICS.md)).

## Goal

The project's working target is **one million attested lexical roots and stems** — an average of roughly 2,400 entries per language, though some languages will contribute many more (the project lead's own Ik dictionary, the first language imported, contributes more than 5,000 forms) and others far fewer.

## Data format

EALex is published in [CLDF (Cross-Linguistic Data Format)](https://cldf.clld.org/) at the top level, with extensions documented in SCHEMA.md to support EALex's lexome model. The top-level CLDF dataset describes the full lexome including language-specific senses; a nested comparative wordlist provides lexibank-style interoperability for researchers using comparative concepts as the unit of analysis.

The `cldf/` folder contains:

| File | Contents |
|---|---|
| `languages.csv` | The 446 languages with Glottocodes, ISO codes, coordinates, family classifications, country assignments, and AES endangerment ratings |
| `languagenodes.csv` | The Glottolog families and subfamilies above those languages, used for loan donors known only to a group |
| `parameters.csv` | The meaning registry (called `MeaningTable` in the master spreadsheet; CLDF calls these parameters), with Concepticon IDs and semantic domains where applicable, and `Broader_ID` links from specific to more general meanings |
| `forms.csv` | Attested lexical forms with their roots (grouped by `Root_ID`), morphological analysis, plurals, segmentations, and source provenance |
| `cognates.csv` / `cognatesets.csv` | **Etymon-based cognates**: each set groups all reflexes of one etymon, *including borrowed ones*, and a `Transmission` column marks each as inherited, borrowed or unknown (see [SCHEMA.md](SCHEMA.md#etymon-based-cognates)). 501 Kuliak sets so far (1,328 root-level judgments), with segment slices and alignments |
| `borrowings.csv` | Loanwords, each linked to its donor language and, when attested, donor form |
| `morphlabels.csv` | The labels used in morphological analyses, with their meanings, per language |
| `partsofspeech.csv` | The 15 coarse part-of-speech codes, and how each source's own labels map onto them |
| `orthographies.csv` | A registry of orthographic systems and transliteration conventions used in source materials |
| `sources.bib` | The sources cleared for publication (openly licensed, or used with the rights holder's permission) |
| `Wordlist-metadata.json` | The CLDF schema describing the dataset structure |

**Prefer spreadsheets?** [EALex.xlsx](EALex.xlsx) in the top folder holds the same data in one Excel workbook, with one tab per file above plus a sources tab. It opens in Excel, LibreOffice or Google Sheets. To get it, click the file and then the download button. The CSV files in `cldf/` are the authoritative version, and the workbook is regenerated from them with every update.

A column-by-column guide to the newer fields is in [FIELDS.md](FIELDS.md). The `MeaningRelations` table and the nested comparative wordlist described in SCHEMA.md are not yet exported.

Semantic domain tagging uses the SIL Rapid Word Collection (RWC) hierarchy under CC BY-SA 4.0. RWC domain IDs serve as etic organizational scaffolding rather than claims about indigenous semantic structure.

## Project status

EALex is in the **early data phase**. The three Kuliak languages are in: Ik (5,448 forms, mainly from Schrock 2017), Soo (1,655 forms, from Bernd Heine's materials) and Nyang'i (799 forms, from Samuel Beer's materials), with Kuliak cognate sets and loanwords recorded. See [RELEASE_NOTES.md](RELEASE_NOTES.md) for what the current version contains and what is not yet included.

Active work:

1. Kuliak: first DOI release, and continued cognate and loan work
2. Southern Nilotic: Pokoot and Datooga, as permissions allow; openly licensed dictionaries from elsewhere in the region (e.g. Ruuli, Beja, Moro)
3. Concepticon mapping pass for the comparative-anchor layer
4. Systematic source acquisition and lexical data harvesting, language by language

## Contributing

EALex is currently maintained as a **curated dataset** by the project lead, with a view toward opening more broadly to trusted collaborators as the project matures.

### Lexical data contributions

During the current phase, lexical data is collected by **email** rather than through GitHub directly. This keeps the contribution process accessible to linguists and area specialists who may not be familiar with version control workflows.

To contribute:

1. Email **terrill.schrock@gmail.com** with a brief description of what you'd like to contribute (e.g., "wordlist for [language]" or "regional concept additions in domain X")
2. The project lead will respond with the appropriate template spreadsheet
3. Complete the spreadsheet and email it back
4. Contributions are integrated into the master dataset and acknowledged in the project's release notes and in the data itself, through a source record in the contributor's name

Researchers working on poorly-documented languages in scope of EALex (particularly in Sudan, South Sudan, and the smaller Kordofanian and Surmic groups) are especially encouraged to reach out — the SourceTable already documents where the documentation gaps are most acute, and EALex aims not just to be a data repository but a research roadmap.

All contributors are asked to review the project's [Ethics Statement](ETHICS.md) and the [Contributing Guide](CONTRIBUTING.md), which describe how published-source data and direct contributions are handled, the takedown and correction process, and EALex's broader ethical commitments.

### Issue reports

For data corrections, new language proposals, source additions, and general questions, please use the [Issues](../../issues/new/choose) tab to submit a structured report.

## Citation

> Schrock, Terrill (2026). *East African Lexome (EALex): A Comparative Lexical Database for East African Languages.* Version 0.2.0. https://github.com/terrillschrock/east-african-lexome

Once a version has a DOI, cite that version's DOI (listed in its release notes).

## License

The EALex dataset is released under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), matching the licensing of Glottolog and the broader open comparative linguistics ecosystem.

EALex's semantic domain tagging draws on the SIL Rapid Word Collection domain hierarchy, which is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). EALex uses RWC domain IDs as reference annotations; any extensions to the hierarchy developed within EALex will be published as separately-licensed CC BY-SA artifacts. See [LICENSE.txt](LICENSE.txt) for full licensing details.

## Maintainer

EALex is maintained by **Terrill Schrock**, a linguist with eight years of fieldwork on Ik, one of three remaining Kuliak languages of northeastern Uganda. Author of *A Grammar of Ik* (LOT, 2014) and *The Ik Language: Dictionary and Grammar Sketch* (Language Science Press, 2017).

## A note on AI collaboration

EALex is being built with the assistance of Anthropic's Claude as a sustained thinking partner and drafting tool. The AI plays a substantial role in compiling and organizing the source bibliography, drafting and refining documentation, structuring the data model, stress-testing methodological decisions through dialogue, and — looking ahead — assisting with semantic domain tagging at scale during import. The AI's outputs are reviewed, edited, and verified by the maintainer at every stage. Decisions about scholarly substance — the scope of the language inventory, the lexome model and root-centric architecture, the reconciliation of Glottolog and Ethnologue, override decisions for individual languages, and the project's overall methodological framing — remain the maintainer's. EALex is offered in the spirit of methodological transparency about how the project is being assembled.

## Acknowledgements

EALex builds on the open scholarly infrastructure of [Glottolog](https://glottolog.org), [Concepticon](https://concepticon.clld.org), [CLDF](https://cldf.clld.org), [SIL International](https://www.sil.org), and the SIL [Rapid Word Collection](https://www.rapidwords.net) semantic domain hierarchy, as well as the descriptive labor of generations of Africanist linguists whose work fills the SourceTable. The project also draws on the network and community of the [Rift Valley Network](https://www.riftvalley.net).
