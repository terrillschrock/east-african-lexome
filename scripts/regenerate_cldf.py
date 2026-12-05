"""
EALex CLDF Regeneration Script (v3, December 2026)
===================================================
Reads the master spreadsheet and writes CLDF-format files to the cldf/ folder.

USAGE
-----
    python3 regenerate_cldf.py MASTER.xlsx PATH/TO/REPO/cldf

(or edit the two defaults below and run with no arguments).

Export rules
------------
* Every column with a header in a master sheet is exported, in sheet order,
  except those listed in EXCLUDE (internal bookkeeping).
* Master names that differ from CLDF names are mapped in RENAME
  (MeaningTable -> parameters.csv; FormTable.Meaning_ID -> Parameter_ID).
* FormTable, CognateTable and BorrowingTable rows with a blank ID get the next
  free number (form-NNNNNNNN, cog-NNNNNNN, bor-NNNNNNN).
  IDs already present are never changed. Because the master is not modified,
  paste the printed new IDs back into the master once you publish, so that
  they stay fixed.
* Cached formula values are exported (open and save the master in Excel or
  LibreOffice first, so the values are current).
* Release filter: only data from sources whose SourceTable Permission_Status
  is in RELEASABLE ('granted', 'not_required') is exported. A blank status
  counts as not releasable. Withheld: forms whose Source is not releasable;
  cognates and borrowings whose own Source is not releasable or whose form
  was withheld (a withheld donor form is only unlinked); cognate sets left
  with no members; sources.bib entries for non-releasable sources.
  IDs are still assigned to withheld rows, so numbering never collides.
"""
import csv, os, re, sys

try:
    from openpyxl import load_workbook
except ImportError:
    sys.exit("openpyxl missing: pip install openpyxl")

SPREADSHEET = os.path.expanduser("~/Documents/Linguistics/East African Lexome/EALex_Master.xlsx")
REPO_CLDF_FOLDER = os.path.expanduser("~/Documents/GitHub/east-african-lexome/cldf")
if len(sys.argv) >= 3:
    SPREADSHEET, REPO_CLDF_FOLDER = sys.argv[1], sys.argv[2]

# sheet -> (output file, columns to leave out, {master name: CLDF name})
TABLES = [
    ("LanguageTable",   "languages.csv",     {"Citation_Policy_Notes", "Sources_acquired", "Data_extracted", "Data_imported", "Lexemes_collected"}, {}),
    ("MeaningTable",    "parameters.csv",    {"Link_count"}, {}),
    ("FormTable",       "forms.csv",         set(), {"Meaning_ID": "Parameter_ID"}),
    # Language_ID and Root_Segments are lookup helpers for reading the sheet by eye
    ("CognateTable",    "cognates.csv",      {"Language_ID", "Root_Segments"}, {}),
    ("CognatesetTable", "cognatesets.csv",   {"Aligned_Forms"}, {}),
    ("BorrowingTable",  "borrowings.csv",    {"Target_Language", "Target_Form_Root", "Source_Form_Root"}, {}),
    ("OrthoRegistry",   "orthographies.csv", set(), {}),
]
# sheet -> (ID prefix, digits) for rows whose ID is blank
AUTO_ID = {"FormTable": ("form", 8), "CognateTable": ("cog", 7), "BorrowingTable": ("bor", 7)}

if not os.path.exists(SPREADSHEET): sys.exit(f"Spreadsheet not found: {SPREADSHEET}")
if not os.path.isdir(REPO_CLDF_FOLDER): sys.exit(f"cldf folder not found: {REPO_CLDF_FOLDER}")
print(f"Reading: {SPREADSHEET}\nWriting: {REPO_CLDF_FOLDER}\n")
wb = load_workbook(SPREADSHEET, data_only=True, read_only=True)

def read_sheet(name):
    rows = wb[name].iter_rows(values_only=True)
    header = next(rows)
    keep = [i for i, h in enumerate(header) if h not in (None, "")]
    names = [str(header[i]).strip() for i in keep]
    out = []
    for r in rows:
        d = {n: ("" if i >= len(r) or r[i] is None else str(r[i]).strip()) for n, i in zip(names, keep)}
        if any(d.values()): out.append(d)
    return names, out

# ── release filter ────────────────────────────────────────────────────────────
RELEASABLE = {"granted", "not_required"}
_, _sources = read_sheet("SourceTable")
cleared = {r["ID"] for r in _sources if r.get("Permission_Status", "").lower() in RELEASABLE}

def releasable(source_field):  # all listed sources must be cleared; no source = withheld
    refs = [re.sub(r"\[.*?\]", "", s).strip() for s in source_field.split(";") if s.strip()]
    return bool(refs) and all(s in cleared for s in refs)

released_forms, live_sets = set(), set()

def release_filter(sheet, rows):
    kept = rows
    if sheet == "FormTable":
        kept = [r for r in rows if releasable(r.get("Source", ""))]
        released_forms.update(r["ID"] for r in kept)
        by_src = {}
        for r in rows:
            if r["ID"] not in released_forms:
                by_src[r.get("Source") or "(no source)"] = by_src.get(r.get("Source") or "(no source)", 0) + 1
        for s, n in sorted(by_src.items()):
            print(f"  [withheld {n} forms from {s}]")
    elif sheet == "CognateTable":
        kept = [r for r in rows if r["Form_ID"] in released_forms and releasable(r.get("Source", ""))]
        live_sets.update(r["Cognateset_ID"] for r in kept)
    elif sheet == "CognatesetTable":
        kept = [r for r in rows if r["ID"] in live_sets]
    elif sheet == "BorrowingTable":
        kept = [r for r in rows if r["Target_Form_ID"] in released_forms and releasable(r.get("Source", ""))]
        for r in kept:
            if r.get("Source_Form_ID") and r["Source_Form_ID"] not in released_forms:
                r["Source_Form_ID"] = ""
    if sheet != "FormTable" and len(kept) < len(rows):
        print(f"  [withheld {len(rows) - len(kept)} {sheet} rows]")
    return kept

def clean(v):  # whole numbers read back as '12.0' from float cells; booleans as CLDF expects
    if v in ("True", "False"): return v.lower()
    return v[:-2] if re.fullmatch(r"-?\d+\.0", v) else v

for sheet, fname, exclude, rename in TABLES:
    names, rows = read_sheet(sheet)
    cols = [c for c in names if c not in exclude]
    if sheet == "MeaningTable":  # retired IDs are kept in the master (blank Name) but not exported
        retired = [r["ID"] for r in rows if not r["Name"]]
        rows = [r for r in rows if r["Name"]]
        if retired: print(f"  [skipped {len(retired)} retired meaning IDs: {', '.join(retired)}]")
    if sheet in AUTO_ID:
        prefix, width = AUTO_ID[sheet]
        id_re = re.compile(rf"^{prefix}-(\d+)$")
        used = [int(m.group(1)) for r in rows if (m := id_re.match(r["ID"]))]
        nxt, new_ids = (max(used) if used else 0) + 1, []
        for r in rows:
            if not r["ID"]:
                r["ID"] = f"{prefix}-{nxt:0{width}d}"; new_ids.append(r["ID"]); nxt += 1
        if new_ids: print(f"  [{len(new_ids)} {sheet} rows had no ID: assigned {new_ids[0]} .. {new_ids[-1]}]")
        ids = [r["ID"] for r in rows]
        assert len(ids) == len(set(ids)), f"duplicate {sheet} IDs"
    rows = release_filter(sheet, rows)
    if sheet == "LanguageTable" and "Macroarea" not in cols:
        cols.insert(cols.index("Family"), "Macroarea")
        for r in rows: r["Macroarea"] = "Africa"
    with open(os.path.join(REPO_CLDF_FOLDER, fname), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([rename.get(c, c) for c in cols])
        for r in rows: w.writerow([clean(r.get(c, "")) for c in cols])
    print(f"  {fname:<18}{len(rows):>6} rows")

# ── sources.bib ───────────────────────────────────────────────────────────────
_, sources = read_sheet("SourceTable")
esc = lambda s: s.replace("{", "\\{").replace("}", "\\}").replace("&", "\\&")
bib = []
for r in sources:
    if not r.get("ID") or r["ID"] not in cleared: continue
    if r.get("Author"): r["Author"] = re.sub(r"\s*;\s*", " and ", r["Author"])  # BibTeX name separator
    fields = [f"  {b} = {{{esc(r[a])}}}" for a, b in [
        ("Author","author"),("Year","year"),("Title","title"),("Publisher","publisher"),
        ("Place","address"),("Journal","journal"),("Volume","volume"),("Pages","pages"),("URL","url")] if r.get(a)]
    note = [f"{k}: {r[k]}" for k in ("Language_Covered","Region_Covered","Source_Type","License","Comment") if r.get(k)]
    if note: fields.append(f"  note = {{{esc(' | '.join(note))}}}")
    bib.append(f"@{r.get('Type') or 'misc'}{{{r['ID']},\n" + ",\n".join(fields) + "\n}\n")
with open(os.path.join(REPO_CLDF_FOLDER, "sources.bib"), "w", encoding="utf-8") as f:
    f.write("\n".join(bib))
print(f"  sources.bib       {len(bib):>6} entries\n\nDone. Review the diff, then commit and push.")
