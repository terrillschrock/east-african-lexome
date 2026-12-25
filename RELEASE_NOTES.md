# Release notes

## v0.2.0: Kuliak (Ik, Soo, Nyang'i)

The first version of EALex that contains lexical data. The dataset is published in CLDF; see [README.md](README.md), [SCHEMA.md](SCHEMA.md) and [FIELDS.md](FIELDS.md).

### What's in it

| | |
|---|---|
| Languages | 446 (Glottolog CLDF v5.4, with documented divergences) |
| Language nodes | 337 Glottolog families and subfamilies |
| Forms | 7,967, from 6,557 roots: Ik 5,448 (mainly Schrock 2017, *The Ik Language: Dictionary and Grammar Sketch*, Language Science Press; also Heine 1999); Soo 1,660 (Heine 1976, 1987, 1988; Heine & Carlin 2010); Nyang'i 859 (Beer 2014, 2017; Heine 1976) |
| Meanings | 5,959, of which 4,818 are linked to at least one form |
| Cognates | 525 cognate sets, 1,432 root-level judgments (Ik 585, Soo 428, Nyang'i 419), exported as 1,923 form rows; 428 judgments are credited to Heine (1976) |
| Borrowings | 1,598 loanwords (Ik 1,216, Nyang'i 207, Soo 175), each with a donor language or language group |
| Sources | 21 cleared for publication |
| Orthographies | 6 |
| Morphological labels | 45 labels, 55 language-specific uses |

Forms are given in IPA, with source spellings kept in `Source_Form`, `Source_Plural` and `Source_Singular`. Each form records its morphological analysis, lexical root, root segmentation, and plural or singular/singulative where recorded.

### Changes since v0.1.0 (April 2026)

- Language inventory reconciled and expanded from 420 to 446 languages
- Ik, Soo and Nyang'i forms imported; new meanings added for Soo and Nyang'i
- Heine (1976), *The Kuliak Languages of Eastern Africa*, added as a source: 65 forms (Nyang'i 60, Soo 5), 24 new cognate sets, and Heine's own cognate identifications credited to him in `cognates.csv` (`Source` = `Heine1976`)
- `Root_ID` groups the forms of each root; cognate judgments are made on roots and exported once per form of the root
- New `languagenodes.csv` (Glottolog family and subfamily nodes), used for loan donors known only to a group
- New `morphlabels.csv`: every label used in `Morphological_Analysis`, with its meaning, per language
- New `partsofspeech.csv`: the 15 `Part_Of_Speech` codes with definitions, and the crosswalk from each source's labels
- New `EALex.xlsx`: all public tables in one Excel workbook
- `Part_Of_Speech` reduced to 15 coarse codes and filled for every form
- Release filter: only data from sources with permission `granted` or `not_required` is exported
- Export script refuses to publish contact data from the private PeopleTable
- New forms columns: `Morphological_Analysis`, `Root_ID`, `Root`, `Segments`, `Plural_Form`, `Source_Plural`, `Singular_Form`, `Source_Singular`, `Part_Of_Speech`, `Source_POS`, `POS_Subcategory`, `Source_Gloss`, `Dialect`
- Removed forms columns: `LoanSource_Language`, `LoanSource_Form_ID`, `Cognate_ID`, `Cognate_Set_ID`, `Collector`, `Collection_Date`, `Elicitation_Context`, `Data_Source_Type` (now `Data_Stream` per source)
- New `borrowings.csv` (CLDF BorrowingTable)
- Cognate model: **etymon-based cognates**. Sets include borrowed reflexes as well as inherited ones, and a `Transmission` column records which is which (`inherited` 521, `borrowed` 212, `unknown` 699). `borrowed` marks known loans, chiefly from Teso-Turkana, Turkanic and other Eastern Nilotic sources, whether they entered the language itself or an ancestor. Filter to `inherited` for an inheritance-only view (see SCHEMA.md). There are no proto-form columns
- New parameters columns: `Broader_ID` (general/specific hierarchy), `Source_Language`; `Semantic_Field` now `ID Label` pairs separated by `; `, and every meaning has at least one
- New SourceTable fields for tone, ATR/phonation and vowel-length marking
- Sources and orthographies trimmed (from 475 and 20 to 21 and 6); orthography IDs now lowercase (`ortho-ikkk-lingo`)
- IDs fixed for forms, meanings, cognates, cognate sets and borrowings; never renumbered
- Rewritten export script (`scripts/regenerate_cldf.py`), updated schema, new `FIELDS.md`

### Known limitations

- Three languages have forms so far. This is a first release of the infrastructure plus the Kuliak languages, not yet a broad comparative resource.
- Soo and Nyang'i data come largely from semi-speakers and may vary from token to token; treat apparent irregularities with caution.
- A form links to one meaning (CLDF's `Parameter_ID` takes a single value). The senses of one root are grouped by `Root_ID`, and very specific meanings connect to general ones through `Broader_ID`.
- Because cognate judgments cover a root's whole range of meaning, a set may contain several senses per language. Filter by meaning if a tool expects one form per language per set.
- No donor forms are linked in `borrowings.csv` yet (`Source_Form_ID` is empty until donor-language data is imported).
- In `borrowings.csv`, `Source` cites the work that identifies the borrowing. For Soo and Nyang'i it is left blank in this version: most of these judgments are the maintainer's, and attribution will be added in a later version.
- The `MeaningRelations` table and the nested comparative wordlist described in SCHEMA.md are not yet exported.

### Credit and licensing

Data: CC BY 4.0. Ik data: Terrill Schrock. See `CITATION.cff` for how to cite. DOI: [10.5281/zenodo.25631930](https://doi.org/10.5281/zenodo.25631930) (all versions: [10.5281/zenodo.25631929](https://doi.org/10.5281/zenodo.25631929)).
