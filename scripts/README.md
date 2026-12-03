# Scripts

## `regenerate_cldf.py`

Exports the master spreadsheet to the CLDF files in `cldf/` (the master is the source of truth; `cldf/` is generated).

    pip install openpyxl
    python3 regenerate_cldf.py /path/to/EALex_Master.xlsx /path/to/east-african-lexome/cldf

What it does:

- Exports every named column of `LanguageTable`, `MeaningTable` (as `parameters.csv`), `FormTable` (`Meaning_ID` becomes `Parameter_ID`), `CognateTable`, `CognatesetTable`, `BorrowingTable` (as `borrowings.csv`) and `OrthoRegistry`, in sheet order. Internal bookkeeping and look-up helper columns are left out: `Citation_Policy_Notes`, `Sources_acquired`, `Data_extracted`/`Data_imported`, `Lexemes_collected`, `Link_count`; CognateTable `Language_ID`, `Root_Segments`; CognatesetTable `Aligned_Forms`; BorrowingTable `Target_Language`, `Target_Form_Root`, `Source_Form_Root`.
- Skips retired meanings (MeaningTable rows with a blank Name).
- Writes `True`/`False` cells as CLDF `true`/`false`.
- Writes `sources.bib` from `SourceTable` (multiple authors separated by `;` become BibTeX `and`).
- Gives any FormTable, CognateTable or BorrowingTable row with a blank ID the next free `form-NNNNNNNN`, `cog-NNNNNNN` or `bor-NNNNNNN`. Existing IDs are never changed. The master itself is not modified, so paste the printed IDs back into the master when you publish.
- Reads cached formula values: open and save the master in Excel/LibreOffice first.

`cldf/Wordlist-metadata.json` is not regenerated. When you add a column to a sheet, add it to the matching table in that file too, then check with `pip install pycldf` and `cldf validate cldf/Wordlist-metadata.json`.

After running: review the diff, commit, push.
