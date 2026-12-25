# EALex Data Model

This document describes the conceptual data model of the East African Lexome (EALex). It is the authoritative reference for what the data represents, how the parts relate, and what conventions govern each field.

EALex is currently encoded as a multi-sheet spreadsheet with a CLDF (Cross-Linguistic Data Format) export, but the conceptual model is intentionally portable across encodings. This document describes the model first, then notes how the current encoding implements it. When EALex eventually migrates to a database-backed architecture, this document is the specification for the new schema.

---

## Overview

EALex is a registry of lexicalized meanings and the forms that express them across the languages of East Africa. The data model has three core entities:

- **Meanings** — semantic nodes that one or more languages have lexicalized
- **Forms** — lexical roots, stems, and admitted compounds drawn from each language's lexicon
- **Languages** — the speech varieties in scope, with their geographic, genealogical, and sociolinguistic metadata

Supporting entities:

- **Sources** — the publications, datasets, and direct contributions from which forms are extracted
- **MeaningRelations** — explicit semantic relationships between meanings
- **Cognates / Cognate Sets** — historical relationships between roots
- **Borrowings** — loanwords and their donors
- **Language nodes** — Glottolog families and subfamilies above the languages, used where a donor is known only to a group
- **OrthoRegistry** — orthographic systems referenced by sources

The master also holds internal tables that are never exported: dashboards and a private PeopleTable of contact details (see [Private and internal tables](#private-and-internal-tables)).

The data model is **root-centric**: forms exist primarily to record the etymologically interesting roots and stems of each language. Spontaneously inflected forms (a plural derived from a singular citation, a past tense of a present citation), transparent derivations, and multi-word expressions are excluded by design — see "Lexome scope" below. The `Root` field carries the root, in IPA, not the citation form. Morphological analysis describes how the citation form decomposes into the root plus any inflectional or derivational material.

The data model is also **concept-centric at the meaning layer**: meanings represent semantic content abstracted from grammatical category. The same meaning can be expressed by a noun in one language, a verb in another, and a complex predicate in a third; all three forms link to the same meaning. This abstraction is from grammatical category, not from cultural specificity: language-specific meanings (those lexicalized by only one or a few languages and reflecting culturally specific referents) are first-class citizens of the registry.

---

## Lexome scope

The lexome contains the building blocks from which each language's lexicon is generated, not every form the language has ever produced. Specifically:

### Admitted

- **Lexical roots** — the morphological units that bear etymological identity, recorded in the form the language's tradition supports (a bare root where the language allows it, or an abstract bound root where the language requires affixation for all surface forms). Bound roots are marked with the language's conventional marker (often a trailing hyphen).
- **Stems** — root plus derivational morphology, where the stem rather than the root is the language's standard citation form. The choice between root and stem is per-language and documented in each language's citation policy (LanguageTable `Citation_Policy_Notes`).
- **Citation forms with conventional inflection** — many languages cite nouns and verbs with obligatory inflectional morphology: Ik nouns in the singular nominative, Bantu nouns with their noun-class prefix, Semitic verbs in a 3sg perfect, and so on. The citation form is admitted as the lexome entry shape per the language's citation policy; the Root field captures the underlying morphological identity, and Morphological_Analysis records the decomposition.
- **Compounds with stable lexical identity** — admitted when the compound has acquired meaning or distribution that isn't fully predictable from its components.
- **Lexicalized derivatives** — admitted when the meaning of the derivative has specialized beyond what the derivational process predicts.
- **Bound lexical morphemes** — admitted when they carry lexical content, regardless of restricted distribution. Includes cranberry morphs, fossilized roots, and similar.
- **Loanwords** — admitted as lexome material in the borrowing language, with the source language recorded where known.

### Excluded

- **Spontaneously inflected forms beyond the citation convention** — once a citation form is established for a language, derived inflections (a plural from a singular citation, a past tense from a present citation, an accusative from a nominative citation) are not separate entries. They reflect predictable application of the grammar to lexome material, not lexome material themselves.
- **Transparent derivational outputs** — *developer* and *development* are not separate entries when they derive predictably from *develop*. The root suffices.
- **Bound grammatical morphemes** — affixes marking case, tense, aspect, mood, agreement, valency, etc. (These appear in Morphological_Analysis fields when decomposing citation forms, but they don't get their own FormTable rows.)
- **Multi-word expressions** — idioms, fixed phrases, light-verb constructions, serial verb constructions, and similar combinations of lexome material.

---

## Meanings

### What a meaning represents

A meaning is a semantic node — a concept that one or more languages have lexicalized. Meanings are abstracted from grammatical category: HUNGER is one meaning regardless of whether a language expresses it as a noun, a verb, a stative predicate, or otherwise. Meanings are not abstracted from cultural specificity, however. A meaning like "clear liquid in the stomach of a slaughtered elephant" is highly language-specific in its conceptualization and may be attested in only one language; it remains a legitimate row in the registry because some language has lexicalized it.

Meanings are not curated comparative concepts in the lexibank sense, though a curated subset (the comparative-anchor layer) provides interoperability with that tradition. Most meanings will enter the database through extraction from language-specific sources, capturing meanings that any in-scope language has found worth lexicalizing.

### The core-to-satellite continuum

Meanings vary in attestation density. Some are densely attested across most languages in scope (BODY, WATER, EAT, NUMBERS); these are at the core end of the continuum. Some are attested in only one or a handful of languages (CLEAR LIQUID IN THE STOMACH OF A SLAUGHTERED ELEPHANT, specific ritual roles, specific ethnobotanical categories); these are at the satellite end.

The continuum is observed rather than imposed. A meaning's position is a function of how many forms attest it across the imported corpus, and shifts as the corpus grows. The classification is computed rather than assigned: MeaningTable's `Link_count` counts the forms linked to each meaning (a working column, not exported).

### Comparative anchors

A subset of meanings are tied to established comparative concept lists, recorded in four columns, each holding the item's number or ID on that list:

- `CAWL_ID` — SIL Comparative African Wordlist
- `Swadesh_100` — Swadesh 100-item list
- `Swadesh_207` — Swadesh 207-item list
- `LJ_100` — Leipzig-Jakarta 100-item list

A meaning may be on several lists. These anchors enable interoperability with the lexibank tradition. They are annotation, not gatekeeping: meanings are admitted to the registry regardless of anchor status.

### Meaning origin

`Source_Language` records the language whose import created the meaning, because no existing meaning matched the form being imported (e.g., `lexome_ikkk-ug`). It is blank for meanings that came from the comparative lists, from input solicited from the Rift Valley Network, or from the maintainer's perusal of several dictionaries before the import of any data.

### Broader meanings

`Broader_ID` links a specific meaning to a more general one (e.g., a particular kind of honeycomb to *honeycomb*), so that language-specific meanings stay connected to the general meanings other languages lexicalize.

### Concepticon mapping

Meanings that correspond to entries in the Concepticon catalog carry a `Concepticon_ID` referencing the Concepticon Set ID, with the matching `Concepticon_Gloss`. This is a partial overlay — populated for most comparative-anchor meanings and almost no language-specific meanings — and provides stable cross-dataset identifiers for the meanings where it applies. Non-obvious mapping decisions go in `Comment`.

### Semantic field

Meanings carry one or more semantic domains from the SIL Rapid Word Collection (RWC) hierarchy. The `Semantic_Field` field holds RWC domain IDs with their labels, separated by `; ` (e.g., `1.6.1.2 Bird; 6.3.1 Domestic animal`). The first domain is the primary one.

Tagging conventions:

- Tag the most specific applicable domain only; parent domains are implied by the hierarchy and are not listed.
- Tag lexical meaning, not cultural association. A domain is kept only if a speaker of any language could reasonably file the meaning there. Associations specific to one community (e.g., a word tied to a ritual context in one culture) are out of scope for this field; genuine polysemy gets its own meaning instead.

The RWC hierarchy is used as an organizational tool for finding and browsing meanings, not as a claim about indigenous semantic structure. Domain assignment is part of the import workflow; for sources without pre-existing tags, an AI-assisted suggestion tool generates candidates that the maintainer reviews.

### Name

Each meaning's `Name` is a natural-language English gloss, used for display, search, and AI processing. Conventions: verbs without "to" (`walk`, not `to walk`); modifiers in natural English position (`dwarf mongoose`); articles dropped; lowercase except proper nouns; American spelling; numerals as digits when part of quantities (`20-liter`); parenthetical disambiguators for sense ambiguity or argument-structure splits (`light (adj, pale)`, `walk (vi)`).

### Etic scaffolding

Meaning-level apparatus — comparative anchors, RWC domain tags, Concepticon IDs — is etic scaffolding. It organizes the data for cross-linguistic comparison and retrieval. It does not claim to represent indigenous semantic structure. Emic observations about how specific languages organize meaning live in the MeaningRelations table.

---

## Forms

### What a form represents

A form is a lexical entry in a specific language, linked to a meaning by `Meaning_ID` (exported as CLDF `Parameter_ID`). `Source_Gloss` keeps the source's own gloss, with English spelling errors corrected and spelling standardized to American English. Forms are the empirical data of the lexome — what the languages actually use to express each meaning.

A single meaning typically has multiple forms attesting it across languages (one per language that lexicalizes the meaning). A single language may have multiple forms linked to the same meaning when grammatical packagings differ (e.g., a noun and a verb both meaning "hunger") or when synonymy/dialectal variation produces multiple lexicalizations.

### Citation form, source form, and root

Three representations of the form, with distinct jobs:

- **Source_Form** — the form as it appeared in the source, in whatever script and convention the source used. Non-Roman scripts (Ge'ez for Ethiopian Semitic, Arabic for some Sudanese languages, etc.) live in this field. Source_Form is the provenance anchor: it preserves the source's representation faithfully and enables reproducibility.
- **Form** — the citation form in a Roman-alphabet representation. Form serves two purposes. First, it provides a Roman-script counterpart when Source_Form is in a non-Roman script, so EALex's data is uniformly readable across languages. Second, it provides the natural-language citation shape — what a reader of the language would recognize as the word, in EALex's normalized conventions. The orthography of each source is recorded on the source (SourceTable `Orthography`, a reference to OrthoRegistry), since orthography describes how a source writes forms. Form, Root, Plural_Form, Singular_Form and Segments are normalized to IPA. When EALex adopts the source's Roman-script representation directly, Form and Source_Form are identical.
- **Root** — the lexical root underlying the citation form, recovered by stripping the conventional inflectional or morphological material that the citation form carries. Root is the comparative-analytical surface of FormTable: this is where etymological work happens, where cognate candidates are identified, and what phonological similarity is computed against (via `Segments`). For languages where citation form equals root (no morphological stripping required), Root is populated with the same value as Form. For languages where they differ (Ik, Bantu, Cushitic, Semitic, and many others), Root captures the etymologically interesting unit.

The three fields move from provenance (Source_Form) through human-readable citation (Form) to comparative-analytical identity (Root). Source_Form and Form together represent the citation form at two levels of provenance — what the source said versus what EALex says the language uses. Root is conceptually distinct, the analytical recovery underneath both. Source_Form and Form are means; Root is the goal.

### Root-centric analysis

The phonological and morphological apparatus describes the root, not the citation form. `Root` is given in broad IPA, phonemic by default, with tone marked where it is known; `Segments` tokenizes it (see [Segmentation](#segmentation)). Where Form and Root differ, `Morphological_Analysis` explains how.

Earlier drafts of this schema had separate `Root_IPA`, `Source_IPA` and `Form_Type` fields. They were dropped: Root is itself IPA, and form type (root vs. stem) is recoverable by comparing Form and Root.

### Inflected forms

Regular, predictable inflections are not recorded. Lexically idiosyncratic ones are: `Plural_Form` / `Source_Plural` hold a recorded plural, and `Singular_Form` / `Source_Singular` a recorded singular where the headword is plural or collective (e.g., singulative/collective pairs), each in IPA and as spelled in the source.

### Root grouping

`Root_ID` (`root-NNNNNNNN`) groups the rows of one language that share a root: the several senses of one word (since `Meaning_ID` takes a single value), and a noun and a verb built on the same root. Rows with the same `Root` get the same `Root_ID`, unless they are homonyms, which are split. Root_IDs are the unit of cognate judgment (see [Cognates](#cognates)). They replace the earlier, never-populated `Lexeme_ID`.

### Morphological analysis

The `Morphological_Analysis` field records how the citation form decomposes into the root plus its inflectional, derivational, or compositional material. An Ik noun in its nominative citation form is `root-NOM`; an Ik intransitive verb in its infinitive citation form is `root-INF.INTR-NOM`.

This field is populated whenever the relationship between Form and Root requires explanation. For languages like Ik, Bantu languages, Semitic languages, and others where citation forms carry conventional inflection or class markers, this field is populated for most or all forms. For languages where Form equals Root, the field is typically blank or contains only a note about the form's compound or derivative status.

For compounds, each member is analysed and the members are joined with `+` (e.g., `root-NOM+root-NOM`).

Format:

- The cell is a closed-vocabulary string of labels, with no free text; explanations go in `Comment`.
- `root` (lowercase) stands for the unanalysable base; all other labels are UPPERCASE.
- `-` separates affixes, in surface order, and the string always begins with `root` (prefixes, where analysed, precede it).
- `+` separates compound members.
- `.` joins two categories fused in one morpheme (Leipzig convention), e.g. `INF.TR`.
- The analysis is underlying, not surface. Ik `NOM`, for example, is replacive (it replaces the final vowel of the morpheme it attaches to) and surfaces full, devoiced or deleted, but is always written; it is always the last suffix.
- Suffixes whose function is undetermined are labelled by shape (`root-Vk`, `root-Vs`), not with a guessed function. A form with no analysable structure, including an unanalysable loan, is just `root`.

Every label, with its meaning and per-language notes, is listed in the master's MorphLabelTable and exported as `morphlabels.csv`. A label is added there before it is used in the data.

### Part of speech

Part of speech is a property of the form, not the meaning — the same meaning can have noun-typed forms in one language and verb-typed forms in another. It is recorded in three layers:

- `Part_Of_Speech` — a deliberately coarse cross-linguistic vocabulary of 15 codes, meant as a first filter: `ADJ`, `ADV`, `COMP`, `CONJ`, `DEM`, `INTER`, `INTJ`, `N`, `NEG`, `NUM`, `PART`, `PREP`, `PRO`, `QUANT`, `V`
- `Source_POS` — the label as the source gives it (e.g., `n.`, `v.t.`)
- `POS_Subcategory` — finer distinctions, e.g. `transitive`, `intransitive`, `stative`, `adjectival`, `passive`, `plural`

Each source's labels are mapped onto `Part_Of_Speech` in a crosswalk kept in the master (POStable) and exported as `partsofspeech.csv`: one row per source label, with its code's name and description. Rows from sources not cleared for release are withheld. All forms have a `Part_Of_Speech`.

### Provenance

Each form records:

- **Source** — foreign key to SourceTable, identifying the publication or dataset the form was extracted from
- **Source_Page** — page reference within the source
- **Dialect** — the dialect, where the source specifies one

Whether data came from a publication or a direct contribution is a property of the source, not the form, so it is recorded once per source (SourceTable `Data_Stream`) rather than on every form.

### Loan flag

`Loan` is a true/false flag indicating that the form is borrowed. As with `Transmission = borrowed` (see [Etymon-based cognates](#etymon-based-cognates)), this covers loans into the language itself or into one of its ancestors, at a stage that is often unknown. A root judged `borrowed` in the CognateTable has all its forms flagged. Details of each borrowing (donor language and donor form) are recorded in the BorrowingTable, not on the form (see [Borrowings](#borrowings)). Cognacy is likewise recorded only in the CognateTable; forms carry no cognate columns.

---

## Languages

### Inventory scope

The LanguageTable is a **mirror of Glottolog**, not an independently maintained list. Its membership and its Glottolog-derived fields are regenerated from a pinned release rather than edited in place.

**Currently synchronised against Glottolog CLDF v5.4** (446 languoids). The pinned version is recorded here and in the README; a resync updates both. The reconciliation that set up this inventory is recorded in [RECONCILIATION.md](RECONCILIATION.md).

Membership rules:

| Rule | Definition |
|---|---|
| Region | The ten East African nations: Burundi, Eritrea, Ethiopia, Kenya, Rwanda, Somalia, South Sudan, Sudan, Tanzania, Uganda. |
| Geographic test | A languoid is in scope if it is **primarily** spoken in those countries, not merely present in them. Operationally, its Glottolog centre-point coordinate must fall inside one of the ten; single-country languoids qualify automatically. |
| Level | Glottolog `level = language`, plus documented promotions (see below). |
| Categories included | ordinary, extinct, unclassifiable. |
| Categories excluded | pidgins and creoles, sign languages, bookkeeping nodes (Glottolog placeholders), and unattested languoids (those for which no linguistic data exists). |

Extinct languoids are **retained**. EALex is an accumulating attestation record, and a fragmentary wordlist for a language that died in the nineteenth century is exactly the kind of attestation that has nowhere else to go. Unclassifiable languoids are retained for the same reason: they typically have fragmentary data. Unattested languoids are excluded because there is nothing to attest.

Sign languages are out of scope: EALex records spoken lexical forms with phonological transcriptions and cognate relationships, and signed languages need a different representation than FormTable provides.

Pidgins and creoles are also excluded. EALex is organised around inherited lexical material and the cognate relationships that follow from descent; contact languages assemble their lexicon by a different mechanism, and admitting them would place forms into cognate sets on terms the data model does not express. Identifying them cannot rely on Glottolog's family labels alone: Glottolog files its `pidg1258` pseudo-family separately, but classifies Arabic-lexifier creoles such as Nubi and Juba Arabic under Afro-Asiatic, and English- and Portuguese-lexifier creoles under Indo-European. Exclusions are therefore maintained as an explicit list, not derived from a family filter.

The geographic test depends on coordinate precision. Boundary datasets at 1:110m cannot resolve points within roughly 25 km of a border, and applying such a test mechanically produces obvious errors (it will place Afar in Djibouti and drop Dahalik, Makonde and Segeju). Where a coordinate test disagrees with Glottolog's country list near a border, the country list governs and the case is recorded rather than silently decided.

### Documented divergences from Glottolog

EALex diverges from Glottolog at four points. **These divergences are not recoverable from Glottolog and will be lost by a naive resync.** Any regeneration must reapply them.

| Languoid | Divergence | Rationale |
|---|---|---|
| Sengwer (`seng1286`) | Glottolog codes it a dialect of Markweeta (`mark1255`); EALex treats it as a language. | Treated as distinct in the documentation literature. |
| Labwor (`labw1238`) | Glottolog codes it a dialect of Acholi (`acol1236`); EALex treats it as a language. | Project decision. |
| Ketebo | No Glottocode or ISO 639-3 assigned. | Included on independent ethnolinguistic grounds; see the blank-code convention below. |
| Lango-Logire-Logir | EALex uses `lang1322`. | `imot1234` (Imotong) is a dialect node of it and is not used as a language identifier. |

### Resync procedure

Language metadata is the one part of EALex that is **replaced rather than accumulated**. Form data is never overwritten (see "Lexome scope"), but the LanguageTable mirrors an external authority, so replacement is correct there. Version pinning does the work that accumulation does elsewhere.

On each Glottolog release:

1. Pull from the versioned `glottolog-cldf` release (a tagged DOI release, never `master`) and record the version string.
2. Regenerate only the Glottolog-derived fields: Name, Glottocode, ISO639P3code, Latitude, Longitude, Family, Country, Endangerment. Regenerate LanguagenodeTable from the same release.
3. Never touch project-owned fields: ID, Comment, Citation_Policy_Notes, Sources_acquired, Data_imported, Forms_collected, Roots_collected, EA_Countries, Subfamily.
4. Reapply the documented divergences above.
5. Produce a **diff, not an overwrite**. The valuable output is the change report. Retired or merged Glottocodes are the real risk: a retired code silently breaks `FormTable.Language_ID` and BorrowingTable donor references in a way an endangerment change never will.

### Identification

Each language has:

- **ID** — an EALex-specific identifier in the format `lexome_<short>-<country>` (e.g., `lexome_ikkk-ug` for Ik in Uganda). The short code is typically a 4-character abbreviation; the country suffix is a 2-character lowercase ISO 3166 code indicating the language's primary country of distribution.
- **Name** — the canonical name used by EALex
- **Source_Name** — where the name was taken from (e.g., a Glottolog release)
- **Glottocode** — Glottolog identifier when one exists; blank when no Glottolog entry covers the language
- **ISO639P3code** — ISO 639-3 code when one exists; blank when none assigned

The blank-code convention applies when EALex includes a language on independent ethnolinguistic grounds despite no current Glottolog or ISO entry (e.g., Ketebo). The absence is a known finding, not a data error.

### Geographic and genealogical metadata

- **Latitude, Longitude** — point coordinates, typically the geographic center of the speech community or the location of the largest population concentration
- **Country** — the primary country of the language's distribution. For cross-border languages, this is the country with the largest population concentration or strongest historical center. This may diverge from the country implied by the Glottolog coordinate; where they conflict, the documentary literature governs and the conflict is noted in the row's Comment (e.g. Ngasa, whose Glottolog point falls on the Kenyan side of the border while the literature places the language on the Tanzanian slopes of Kilimanjaro)
- **EA_Countries** — pipe-separated ISO 3166 codes for all East African countries where the language is spoken (e.g., `KE|SS|UG`)
- **Family** — the broad language family (Nilotic, Atlantic-Congo, Afro-Asiatic, etc.)
- **Subfamily** — finer-grained subfamily classification

### Sociolinguistic metadata

- **Speaker_Population** — estimated number of speakers, when known
- **Endangerment** — AES (Agglomerated Endangerment Scale) status. Six levels: `not_endangered`, `threatened`, `shifting`, `moribund`, `nearly_extinct`, `extinct`. Blank where Glottolog carries no AES rating. Visualized via row-color fill in the spreadsheet encoding.

  AES values are inherited from Glottolog, which relays Ethnologue's assessment. The underlying evidence is often thin and sometimes carries an explicit confidence figure (Nyang'i's is recorded at 20 percent certainty). The value is therefore a pointer to a judgment, not a measurement.

  Where the project holds better information than the source, the value may be overridden locally. An override must be documented per-language in the row's Comment, never applied silently, and must be listed among the documented divergences above so that a resync reapplies it. **No local overrides are currently in force.**

### Citation policy

The `Citation_Policy_Notes` field documents per-language conventions for what counts as a lexome entry: whether forms are recorded as roots, stems, or full citation forms; what morphological stripping is applied to get from the citation form to the Root; and how bound roots are marked. Most languages share patterns; each gets its own brief note as it's imported. The field is a working note in the master and is not exported.

### Progress tracking

Four columns track the project's progress per language. They feed the Dashboard and are not exported:

- **Sources_acquired** — non-empty when sources for the language have been obtained
- **Data_imported** — non-empty when the language's data is in the master
- **Forms_collected** — count of forms entered for this language
- **Roots_collected** — count of distinct Root_IDs for this language

---

## Sources

The SourceTable is the project's bibliography: the publications, datasets, databases and direct contributions that EALex draws on, including sources identified for future work. Each record has standard bibliographic fields (`Type`, author, year, title, publisher, etc.), what the source covers (`Language_Covered`, `Region_Covered`), what kind of resource it is (`Source_Type`: dictionary, grammar, wordlist, database, misc), and EALex-specific provenance metadata: `Data_Stream` (`published`, `grey literature` or `direct contribution`), the orthography the source uses, copyright holder, license and permission status, and three data-quality fields — `Tone_Marking`, `ATR_Phonation_Marking` and `Vowel_Length_Marking` (`yes` / `partial` / `no` / `unknown`) — recording whether the source marks these features. A source lacking tone marking is not excluded; the field makes the gap explicit so untoned forms are never mistaken for toned ones.

### Permission status and the release filter

`Permission_Status` is one of `not_required` (openly licensed or bibliography only), `pending`, `requested`, `granted`, `declined`. Only data whose sources are `granted` or `not_required` is published; a blank status counts as not releasable. Sources still awaiting permission may be imported into the master for private work, and the export script withholds their forms, cognates and borrowings, along with their bibliography entries.

---

## MeaningRelations

A table of explicit semantic relationships between meanings. Each row records a directed or undirected relation between two meanings, with a relation type:

- `synonym` — fully equivalent meanings in some context
- `near_synonym` — partially overlapping meanings
- `colexified` — meanings that some language expresses with a single form
- `taxonomic_sibling`, `taxonomic_parent`, `taxonomic_child` — hierarchical relationships
- `attested_shift` — meanings between which documented semantic shift has occurred
- `meronym_holonym` — part-whole relationships

MeaningRelations is the natural home for **emic observations** about how specific languages organize semantic space. A row recording that Ik colexifies HORNBILL and WOODPECKER is a language-specific claim about Ik's semantic structure, distinct from the etic organizational scaffolding (RWC domains, Concepticon IDs) that the meaning-level fields carry.

The table is populated opportunistically as imports and analysis surface relationships, not as a systematic pass.

---

## Cognates

CognateTable and CognatesetTable record cognacy. The CognateTable is the only place cognacy is recorded.

### Etymon-based cognates

**EALex cognate sets are etymon-based, not inheritance-based.** A cognate set groups *all reflexes of a single etymon*, however each reached its language: by inheritance, by borrowing, or by diffusion through a contact area. Borrowed reflexes are members of the set, not exclusions from it. An inherited Ik form and its re-borrowed Teso-Turkana doublet therefore sit in the same set, and so do a Turkanic loan in Ik and the same loan in Soo.

This is a deliberate departure from the convention of most cognate databases and of tools such as LingPy and EDICTOR, where "cognate" means "inherited from a common ancestor" and loans are excluded or coded separately. In East Africa, where Kuliak, Nilotic, Cushitic and Bantu languages have a long history of borrowing from each other, an inheritance-only coding would hide much of the lexical history the database exists to record, and would force a decision (inherited or borrowed?) that often cannot honestly be made.

Every judgment therefore carries a `Transmission` value, so that users can recover a narrower view:

- `inherited` — the reflex descends from an ancestral form within the family (for Kuliak, a native Kuliak etymon, not a loan).
- `borrowed` — the etymon is known to be a loan, borrowed into this language or into one of its ancestors. The stage is often not known: a Teso-Turkana loan in Ik may have entered Ik itself, or Proto-West Kuliak or Proto-Kuliak and been inherited from there. `borrowed` records that the etymon is a loan, not that this language borrowed it directly.
- `unknown` — whether the reflex is inherited or borrowed has not yet been determined.

**For inheritance-only work,** filter to `Transmission = inherited`. `unknown` reflexes may turn out to be either, so leave them out for a strict view. Borrowing claims tied to specific forms, with their donors, are in `borrowings.csv`.

### Judgments are made on roots

Each master CognateTable row links one root (`Root_ID`) to one cognate set. A root's senses can drift apart, and different senses of one root may correspond best to different senses of its cognate in another language; judging the root keeps that whole semantic range inside the set instead of tying it to one sense.

**Export.** CLDF needs a form on every cognate row, so the export expands each root-level judgment to one row per form of that root, ordered by Form_ID. The exported row ID is the judgment ID plus a running number (`cog-0000001-1`, `cog-0000001-2`), and each row also carries `Root_ID` and `Judgment_ID`. The judgment ID is the stable identifier; the running number can shift if a sense is later added to or removed from the root. Users who want one form per language per set (as LingPy and EDICTOR expect) can filter by meaning.

### Columns

CognateTable columns:

- `Root_ID`, `Cognateset_ID` — the link (in the export, also `Form_ID` and `Judgment_ID`)
- `Segment_Slice` — which segments of the root's `Segments` belong to the cognate, counted by segment position starting at 1 (e.g., `1:3`); blank means the whole form
- `Transmission` — `inherited`, `borrowed`, or `unknown` (see [Etymon-based cognates](#etymon-based-cognates))
- `Alignment` — the sliced segments only, aligned so that every member of a set has the same number of positions (gaps as `-`). Alignments compare roots, not citation forms. Where one source writes a labialized or palatalized consonant as one unit (`ɡʷ`) and another as two (`kʼ w`), the Alignment splits it into C + `w` / `j` so that correspondences line up (`kʼ:ɡ`, `w:w`); `Segments` and the forms keep each source's own analysis. Gaps are kept for real absences, not for differences of analysis. Contrastive unit phonemes (Ik `ɦʲ`) are not split. Because of this, an Alignment with its gaps removed may not match `Segments` exactly.
- `Alignment_Method` — `manual`, or `SCA (draft)` for LingPy-suggested alignments not yet edited; an edited alignment becomes `manual`
- `Doubt`, `Comment`, `Source`

The master also has look-up helper columns (`Language_ID`, `Set_Description`, `Root_Segments`; CognatesetTable `Aligned_Forms`) for reading the sheet by eye. They are not exported.

CognatesetTable rows have a generic ID (`cogset-000001` …), which does not encode any language grouping, since classifications change; a `Description` (a short lowercase label for the set's core meaning, not a list of all member senses); and a `Comment`.

EALex does not foreground proto-language reconstructions: there are no proto-form or proto-language columns, and tentative reconstructions appear only in comments. The data are structured so that those who do reconstruction can use them.

Cognate work began with Ik and Soo and now covers all three Kuliak languages (Ik, Nyang'i, Soo). Candidates were proposed with LingPy (SCA, LexStat) and every judgment was reviewed by hand.

---

## Borrowings

The BorrowingTable (CLDF `BorrowingTable`) records loanwords. Each row links a borrowed form (`Target_Form_ID`) to its donor: `Source_Form_ID` when the donor form is itself in EALex, otherwise only `Source_Language` when known. `Source_Language` is a LanguageTable ID when the donor language is known, or a language-node ID (e.g., `lexome_tkic-nd` Turkanic, `lexome_tstk-nd` Teso-Turkana, `lexome_enil-nd` Eastern Nilotic) when the donor can only be placed in a group. Each loan is tagged with the lowest node the evidence supports. `Doubt`, `Comment` and `Source` qualify the claim: `Doubt` is `true` for a tentative borrowing and `false` for a confident one, and `Source` cites the work that identifies the borrowing (not necessarily the source of the form, which is recorded in the FormTable). A blank `Source` means the judgment is not yet attributed; such rows are still published when their form is. Every form whose `Loan` flag is true has a BorrowingTable row; in the FormTable, `Loan` is `true` when a borrowing is claimed and blank when none has been identified (not a claim that the form is native).

The master's `Target_Language`, `Target_Form_Root` and `Source_Form_Root` columns are look-up helpers and are not exported.

Donor forms are linked retroactively as donor-language data is imported; until then `Source_Form_ID` is empty.

---

## Language nodes

LanguagenodeTable (exported as `languagenodes.csv`) lists the Glottolog v5.4 family and subfamily nodes above the languages in LanguageTable. IDs are `lexome_xxxx-nd`; each row has `Name`, `Glottocode`, `Level` (`family` or `subfamily`) and `Parent_ID`. Its main use is as a donor value in the BorrowingTable.

---

## OrthoRegistry

A registry of orthographic systems used across the languages. Each orthography record describes a writing system (modern standard, historical/missionary, linguist-specific notation, etc.) with provenance and conventions. Sources reference the registry via SourceTable's `Orthography` field, identifying which writing system each source uses (its `Source_Form` spellings). IDs are lowercase, `ortho-<language code>-<descriptor>` (e.g., `ortho-ikkk-lingo`, `ortho-sooo-ipa`, `ortho-ruul-practical`), with `ortho-ipa` and `ortho-custom` for general cases.

---

## Private and internal tables

Some master sheets exist only for running the project and are never published:

- **PeopleTable** — people involved in EALex (contributors, permission contacts, community contacts), with contact details such as phone numbers and email addresses. It is private. It stays in the master, is never exported, and the master itself is never published or shared. Public credit for contributors goes in the release notes, CITATION.cff and source records, by name only.
- **Dashboard**, **Language_Summary**, **README** — working views of the master.

The export script reads only the sheets it is told to export. As a safeguard, it also refuses to run if PeopleTable is ever added to the export, if an exported column looks like contact data, or if an email address or any of PeopleTable's phone numbers or emails would appear in the output.

---

## Derived outputs

The EALex master spreadsheet is the source of truth. A regeneration script produces derived outputs:

### Top-level CLDF dataset

The full lexome encoded in CLDF, with `parameters.csv` (MeaningTable) containing all meanings (comparative-anchored and language-specific) and `FormTable` containing all forms. This is the comprehensive view of EALex.

### Segmentation

`Segments` holds the space-separated segmentation of `Root` (not of `Form`), in IPA, and is the input for alignment and cognate-detection tools. (For the separate handling of labialized consonants in cognate alignments, see [Cognates](#cognates).) Conventions:

- Segmentation follows the phonological analysis behind the source, where there is one. Labialized and palatalized consonants are single segments (`kʷ`) where the source's analysis treats them as unit phonemes, and two segments, C + `w` / `j` (`k w ɛ̀ t á`), where it does not. So Ik (Schrock) and Soo (Carlin) split them, while Nyang'i (Beer) keeps them as units.
- Contrastive unit phonemes stay single segments even where similar sequences are split, e.g. Ik `ɦʲ`.
- Every vowel carries a tone mark; unmarked (low) vowels are written with a grave accent.
- Ik's single rhotic is written `r`, although Schrock (2014) analyses it as a flap `ɾ` with a trill allophone; the two vary freely, and `r` aligns Ik with the other Kuliak data.

---

## Encoding notes

The current encoding is a multi-sheet Google Sheets spreadsheet with one sheet per entity. The regeneration script reads an export of it and emits CLDF CSVs.

This encoding is a pragmatic medium-term choice. The conceptual model described above is what migrates when EALex eventually adopts a database-backed architecture (PostgreSQL or similar). At that point:

- Meanings, Forms, Languages, Sources, MeaningRelations, Cognates become database tables with proper indexing and foreign key constraints.
- A separate Media table joins to Forms via Form_ID for audio, video, and image references (deferred from the current schema; will be added when multimedia work begins).
- The web frontend, API, and any community contribution tooling sits on top of the database.
- CLDF remains an export format produced from the database, alongside other export formats (JSON-LD, GraphQL, etc.) as needed.

The conceptual model described in this document is the specification for that eventual migration.

---

## Versioning

EALex follows semantic versioning at the dataset level:

- **MAJOR** version bumps for breaking schema changes (renaming tables, changing foreign keys, removing fields)
- **MINOR** version bumps for additive changes (new languages, new columns, new rows)
- **PATCH** version bumps for corrections (typos, coordinate adjustments, gloss fixes)

The version number is recorded in the CLDF metadata and in repository tags.
