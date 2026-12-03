# Release notes

## v0.2.0 (draft, December 2026): Ik and Soo

The first version of EALex that contains lexical data. The dataset is published in CLDF; see [README.md](README.md), [SCHEMA.md](SCHEMA.md) and [FIELDS.md](FIELDS.md).

### What's in it

| | |
|---|---|
| Languages | 446 (Glottolog CLDF v5.3, with documented divergences) |
| Forms | 7,102: Ik 5,446 (mainly Schrock 2017, *The Ik Language: Dictionary and Grammar Sketch*, Language Science Press); Soo 1,656 (Heine 1987, 1988, 1999; Heine & Carlin 2010) |
| Meanings | 5,885, of which 4,700 are linked to at least one form |
| Cognates | 296 cognate sets, 690 cognate judgments (Ik 349, Soo 341) |
| Borrowings | 280 Ik loanwords, 108 with a donor language identified |
| Sources | 20 |
| Orthographies | 5 |

Forms are given in IPA, with source spellings kept in `Source_Form`, `Source_Plural` and `Source_Singular`. Each form records its root, morphological analysis, plural or singular where recorded, and segmentation of the root.

### Changes since v0.1.0 (April 2026)

- Language inventory reconciled and expanded from 420 to 446 languages
- Ik and Soo forms imported; 337 new meanings added for Soo
- New forms columns: `Morphological_Analysis`, `Root`, `Segments`, `Plural_Form`, `Source_Plural`, `Singular_Form`, `Source_Singular`, `Part_Of_Speech`, `Source_POS`, `POS_Subcategory`, `Source_Gloss`, `Dialect`, `Lexeme_ID`
- Removed forms columns: `LoanSource_Language`, `LoanSource_Form_ID`, `Cognate_ID`, `Cognate_Set_ID`, `Collector`, `Collection_Date`, `Elicitation_Context`
- New `borrowings.csv` (CLDF BorrowingTable)
- Cognate model: etymon-based cognate sets with a `Transmission` column; no proto-form columns
- New parameters columns: `Broader_ID` (general/specific hierarchy), `Source_Language`, `Concepticon_Mapping_Notes`; `Semantic_Field` now `ID Label` pairs separated by `; `
- New SourceTable fields for tone, ATR/phonation and vowel-length marking
- Sources and orthographies trimmed to those the data use (from 475 and 20 to 20 and 5)
- `Data_Source_Type` gains `grey literature`
- IDs fixed for forms, meanings, cognates, cognate sets and borrowings; never renumbered
- Rewritten export script (`scripts/regenerate_cldf.py`), updated schema, new `FIELDS.md`

### Known limitations

- Two languages have forms so far. This is a first release of the infrastructure plus two Kuliak languages, not yet a broad comparative resource.
- Soo forms have `Source_POS` but not yet the standardized `Part_Of_Speech`.
- Soo data come largely from semi-speakers and vary from token to token; treat apparent Ik–Soo irregularities with caution.
- Semantic-field tags are under review; some still list both a domain and its parent.
- A form links to one meaning (CLDF's `Parameter_ID` takes a single value). Very specific meanings connect to general ones through `Broader_ID`; `Lexeme_ID` is reserved but not yet used.
- No donor forms are linked in `borrowings.csv` yet (`Source_Form_ID` is empty until donor-language data is imported).
- The `MeaningRelations` table and the nested comparative wordlist described in SCHEMA.md are not yet exported.

### Credit and licensing

Data: CC BY 4.0. Ik data: Terrill Schrock. See `CITATION.cff` for how to cite. DOI: *to be added after the Zenodo release.*
