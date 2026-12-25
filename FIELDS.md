# Column reference (December 2026)

A quick guide to every exported column that is EALex-specific or easy to misread. `SCHEMA.md` explains the reasoning; this file is the lookup table. All columns appear in `cldf/`.

| Table | Column | Meaning |
|---|---|---|
| forms.csv | Parameter_ID | Meaning the form expresses (master column `Meaning_ID`; links to `parameters.csv`) |
| | Root_ID | Groups forms of one language that share a root (`root-NNNNNNNN`); the unit of cognate judgment |
| | Form / Source_Form | Citation form in IPA / as spelled in the source |
| | Morphological_Analysis | Decomposition of the citation form as `root` + labels (e.g. `root-NOM`, `root-TR-INF`) |
| | Root | Root of the form, in IPA; final hyphen marks a bound root |
| | Segments | Space-separated segmentation of Root (not of Form) |
| | Plural_Form / Source_Plural | Recorded plural in IPA / as spelled in the source |
| | Singular_Form / Source_Singular | Recorded singular in IPA / as spelled in the source |
| | Part_Of_Speech | Coarse EALex code, one of 15: ADJ ADV COMP CONJ DEM INTER INTJ N NEG NUM PART PREP PRO QUANT V |
| | Source_POS / POS_Subcategory | POS label as given in the source / language-specific subclass |
| | Source_Gloss | The source's own gloss |
| | Dialect | Dialect, where the source gives one |
| | Loan | `true` if the form is borrowed; details in `borrowings.csv` |
| parameters.csv | Broader_ID | More general meaning (general/specific hierarchy) |
| | Source_Language | Language of a non-English source gloss |
| | Semantic_Field | RWC domains as `ID Label`, separated by `; `; primary domain first |
| cognates.csv | ID | Judgment ID plus a running number per form of the root (`cog-0000001-1`); the running number can shift if senses are added |
| | Root_ID / Judgment_ID | The root the judgment was made on / the judgment's ID in the master. Judgments are made on roots; each is exported once per form of the root |
| | Segment_Slice | Positions in the root's Segments that belong to the cognate, counted from 1 (blank = whole root) |
| | Transmission | `inherited`, `borrowed` or `unknown`. Cognate sets are **etymon-based**: they group all reflexes of one etymon, borrowed ones included. Filter to `inherited` for an inheritance-only view. `borrowed` means the etymon is a loan into this language *or an ancestor*, at a stage that is often unknown; `unknown` means not yet determined |
| | Alignment | The sliced segments only, aligned to equal width within the set; labialized/palatalized consonants split into C + `w`/`j` here even when Segments keeps them whole |
| | Alignment_Method | `manual`, or `SCA (draft)` for LingPy suggestions not yet edited |
| cognatesets.csv | Description | Short lowercase label for the set's core meaning |
| borrowings.csv | Target_Form_ID / Source_Form_ID | Borrowed form / donor form (when the donor is in EALex) |
| | Source_Language | Donor when known: a `languages.csv` ID, or a `languagenodes.csv` ID when the donor is known only to a group |
| morphlabels.csv | ID, Language_ID, Label, Name, Description, Notes | Every label used in `Morphological_Analysis`, per language: `Name` and `Description` are the label's general meaning, `Notes` its use in that language |
| partsofspeech.csv | ID, Language_ID, Source, Source_POS, Part_Of_Speech, Name, Description | Crosswalk from each source's labels (`Source_POS` in forms.csv) to the 15 `Part_Of_Speech` codes; `Name` and `Description` define the code |
| languagenodes.csv | ID, Level, Parent_ID | Glottolog v5.4 family/subfamily nodes (`lexome_xxxx-nd`) above the languages in scope |
| sources.bib | `note` | Language/region covered, source type, data stream (`published`, `grey literature`, `direct contribution`), license, comment |

**IDs** are a prefix plus a zero-padded number: `form-NNNNNNNN`, `root-NNNNNNNN`, `meaning-NNNNNN`, `cog-NNNNNNN`, `cogset-NNNNNN`, `bor-NNNNNNN`. They are never reused or renumbered once published; deleted rows leave gaps. Retired meaning IDs stay in the master with a blank name and are not exported.

**Removed since v0.1/October 2026:** forms.csv `LoanSource_Language`, `LoanSource_Form_ID` (now in borrowings.csv), `Cognate_ID`, `Cognate_Set_ID` (cognacy lives only in cognates.csv), `Collector`, `Collection_Date`, `Elicitation_Context`, `Lexeme_ID` (replaced by `Root_ID`), `Data_Source_Type` (now `Data_Stream`, per source, in sources.bib); parameters.csv `Concepticon_Mapping_Notes`; cognatesets.csv `Proto_Form`, `Proto_Language`. cognates.csv now links roots (see above).

## Language conventions

**Ik.** Form, Root, Plural_Form and Segments are in IPA with mid pitch written as low (it is low before high); only `Source_Form` and `Source_Plural` keep Schrock (2017) spelling. Labialized and palatalized consonants are segmented as C + `w`/`j`, except `ɦʲ`. The rhotic is written `r` (Schrock 2014's flap `ɾ` varies freely with a trill). Morphological labels: `morphlabels.csv`.

**Soo.** Forms come from Heine (1987, 1988) and Heine & Carlin (2010), with a few from Heine (1976). Heine's orthography writes plain stops as capitals (B, D, G) and implosives as lowercase (b, d, g); EALex's IPA columns render these as b d ɡ and ɓ ɗ ɠ. Heine & Carlin (2010) swaps the two series throughout, and was corrected accordingly. `Source_*` columns keep the source spelling, including its tone marking as printed; IPA columns mark every unmarked vowel as low. Heine (2010) forms carry no tone. Segments split C + `w`/`j` as for Ik.

**Nyang'i.** Forms come from Beer (2014), with additions from Heine (1976) and a few from Beer (2017). The source is IPA with primary and secondary stress marked; stress is kept only in `Source_*` columns. The data come largely from elderly semi-speakers, so irregular forms may reflect attrition rather than regular sound change. Suffixes of undetermined function are labelled by shape (`root-Vk`, `root-Vs`).
