# Scripts

## `regenerate_cldf.py`

Exports the master spreadsheet to the CLDF files in `cldf/` (the master is the source of truth; `cldf/` is generated).

    pip install openpyxl
    python3 regenerate_cldf.py /path/to/EALex_Master.xlsx /path/to/east-african-lexome/cldf

What it does:

- Exports every named column of `LanguageTable`, `LanguagenodeTable` (as `languagenodes.csv`), `MeaningTable` (as `parameters.csv`), `FormTable` (`Meaning_ID` becomes `Parameter_ID`), `CognateTable`, `CognatesetTable`, `BorrowingTable` (as `borrowings.csv`) and `OrthoRegistry`, in sheet order. No other sheet is read for export. Internal bookkeeping and look-up helper columns are left out: LanguageTable `Citation_Policy_Notes`, `Sources_acquired`, `Data_extracted`/`Data_imported`, `Lexemes_collected`, `Forms_collected`, `Roots_collected`; MeaningTable `Link_count`; CognateTable `Language_ID`, `Set_Description`, `Root_Segments`; CognatesetTable `Aligned_Forms`; BorrowingTable `Target_Language`, `Target_Form_Root`, `Source_Form_Root`. Rows with no ID (such as a totals row) are skipped, and duplicate column headers stop the script.
- **Never exports private data.** `PeopleTable` is never exported. The script stops, leaving `cldf/` untouched, if PeopleTable is added to the export list, if an exported column looks like contact data (email, phone, ...), or if an email address or any phone number or email from PeopleTable appears in any output file. Output is written to a temporary folder and copied into `cldf/` only after these checks pass.
- **Release filter.** Only data from sources whose SourceTable `Permission_Status` is `granted` or `not_required` is exported; forms, cognates, borrowings and bibliography entries from other sources are withheld. A borrowing with a blank `Source` (judgment not yet attributed) is kept as long as its target form is released.
- **Cognates.** The master's CognateTable links roots (`Root_ID`). Each judgment is exported once per form with that Root_ID, with ID `<judgment ID>-<n>` and extra columns `Root_ID` and `Judgment_ID`.
- Skips retired meanings (MeaningTable rows with a blank Name).
- Writes `True`/`False` cells as CLDF `true`/`false`.
- Writes `morphlabels.csv` from `MorphLabelTable`, one row per language and label, joining the per-language block (`Language_ID`, `Label`, `Notes`) to the master label list (`Name`, `Description`). The `Count` columns are not exported.
- Writes `sources.bib` from `SourceTable` (multiple authors separated by `;` become BibTeX `and`). Whole numbers stored as floats (Pages `80.0`) are written as `80` here and in every CSV.
- Warns about OrthoRegistry rows with no `Name`, which CLDF validation requires.
- Gives any FormTable, CognateTable or BorrowingTable row with a blank ID the next free `form-NNNNNNNN`, `cog-NNNNNNN` or `bor-NNNNNNN`. Existing IDs are never changed. The master itself is not modified, so paste the printed IDs back into the master when you publish.
- Reads cached formula values: download the master from Google Sheets as .xlsx (or open and save it in Excel/LibreOffice) first.

`cldf/Wordlist-metadata.json` is not regenerated. When you add a column to a sheet, add it to the matching table in that file too, then check with `pip install pycldf` and `cldf validate cldf/Wordlist-metadata.json`.

After running: review the diff, commit, push.
