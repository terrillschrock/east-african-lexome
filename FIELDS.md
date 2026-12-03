# Column reference (December 2026)

A quick guide to every exported column that is EALex-specific or easy to misread. `SCHEMA.md` explains the reasoning; this file is the lookup table. All columns appear in `cldf/`.

| Table | Column | Meaning |
|---|---|---|
| forms.csv | Parameter_ID | Meaning the form expresses (master column `Meaning_ID`; links to `parameters.csv`) |
| | Lexeme_ID | Reserved for grouping rows of the same lexeme; not yet populated |
| | Form / Source_Form | Citation form in IPA / as spelled in the source |
| | Morphological_Analysis | Decomposition of the citation form as `root` + labels (e.g. `root-NOM`, `root-TR-INF`) |
| | Root | Root of the form, in IPA; final hyphen marks a bound root |
| | Segments | Space-separated segmentation of Root (not of Form) |
| | Plural_Form / Source_Plural | Recorded plural in IPA / as spelled in the source |
| | Singular_Form / Source_Singular | Recorded singular in IPA / as spelled in the source |
| | Part_Of_Speech | EALex controlled vocabulary (N, V, ADV, CONJ.SUB …); filled for Ik, not yet for Soo |
| | Source_POS / POS_Subcategory | POS label as given in the source / language-specific subclass |
| | Source_Gloss | The source's own gloss |
| | Dialect | Dialect, where the source gives one |
| | Loan | `true` if the form is borrowed; details in `borrowings.csv` |
| | Data_Source_Type | `published`, `grey literature` or `direct contribution` |
| parameters.csv | Broader_ID | More general meaning (general/specific hierarchy) |
| | Source_Language, Concepticon_Mapping_Notes | Language of a non-English source gloss; mapping notes |
| | Semantic_Field | RWC domains as `ID Label`, separated by `; `; primary domain first |
| cognates.csv | Segment_Slice | Positions in the form's Segments that belong to the cognate, counted from 1 (blank = whole form) |
| | Transmission | `inherited`, `borrowed` or `unknown` (cognate sets group all reflexes of one etymon) |
| | Alignment | The sliced segments only, aligned to equal width within the set |
| cognatesets.csv | Description | Short lowercase label for the set's core meaning |
| borrowings.csv | Target_Form_ID / Source_Form_ID | Borrowed form / donor form (when the donor is in EALex) |
| | Source_Language | Donor language when known (LanguageTable ID or Glottolog code) |
| sources.bib | `note` | Language/region covered, source type, license, comment |

**IDs** are a prefix plus a zero-padded number: `form-NNNNNNNN`, `meaning-NNNNNN`, `cog-NNNNNNN`, `cogset-NNNNNN`, `bor-NNNNNNN`. They are never reused or renumbered once published; deleted rows leave gaps. Retired meaning IDs stay in the master with a blank name and are not exported.

**Removed since v0.1/October 2026:** forms.csv `LoanSource_Language`, `LoanSource_Form_ID` (now in borrowings.csv), `Cognate_ID`, `Cognate_Set_ID` (cognacy lives only in cognates.csv), `Collector`, `Collection_Date`, `Elicitation_Context`; cognatesets.csv `Proto_Form`, `Proto_Language`.

## Language conventions

**Ik.** Form, Root, Plural_Form and Segments are in IPA with mid pitch written as low (it is low before high); only `Source_Form` and `Source_Plural` keep Schrock (2017) spelling. Labialized and palatalized consonants are segmented as C + `w`/`j`, except `ɦʲ`. The rhotic is written `r` (Schrock 2014's flap `ɾ` varies freely with a trill). Morphological labels: [IK_MORPHOLOGICAL_ANALYSIS.md](IK_MORPHOLOGICAL_ANALYSIS.md).

**Soo.** Forms come mainly from Heine (1987, 1988), with a few from Heine (1999) and Heine & Carlin (2010). Heine's orthography writes plain stops as capitals (B, D, G) and implosives as lowercase (b, d, g); EALex's IPA columns render these as b d ɡ and ɓ ɗ ɠ. Heine & Carlin (2010) swaps the two series throughout, and was corrected accordingly. `Source_*` columns keep the source spelling, including its tone marking as printed; IPA columns mark every unmarked vowel as low. Heine (2010) forms carry no tone. Segments split C + `w`/`j` as for Ik.
