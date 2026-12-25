"""
EALex CLDF Regeneration Script (v4.1, December 2026)
=====================================================
Reads the master spreadsheet and writes CLDF-format files to the cldf/ folder.

USAGE
-----
    python3 regenerate_cldf.py MASTER.xlsx PATH/TO/REPO/cldf

(or edit the two defaults below and run with no arguments).

Export rules
------------
* Only the sheets listed in TABLES, plus SourceTable (for sources.bib),
  MorphLabelTable (for morphlabels.csv) and POStable (for partsofspeech.csv),
  are read for export. Every other sheet stays in the master only.
* Private sheets: PeopleTable (contact details of people involved in EALex)
  and the other sheets in PRIVATE_SHEETS are never exported. The script stops
  if one is ever added to TABLES, if an exported column looks like contact
  data (email, phone, ...), or if any email address or any value from
  PeopleTable's contact columns turns up anywhere in the output. Files are
  written to a temporary folder first and only copied into cldf/ after these
  checks pass, so a failed check leaves cldf/ untouched.
* Every column with a header in an exported sheet is exported, in sheet
  order, except those listed as excluded in TABLES (internal bookkeeping and
  look-up helpers). Duplicate headers stop the script.
* Master names that differ from CLDF names are mapped in TABLES
  (MeaningTable -> parameters.csv; FormTable.Meaning_ID -> Parameter_ID).
* FormTable, CognateTable and BorrowingTable rows with a blank ID get the next
  free number (form-NNNNNNNN, cog-NNNNNNN, bor-NNNNNNN).
  IDs already present are never changed. Because the master is not modified,
  paste the printed new IDs back into the master once you publish, so that
  they stay fixed.
* Cognates: the master's CognateTable links roots (Root_ID), not forms, so
  that a cognate judgment covers the whole semantic range of a root. On export
  each judgment is expanded to one cognates.csv row per form with that
  Root_ID, ordered by Form_ID. The exported ID is the judgment's ID plus a
  running number (cog-0000001-1, cog-0000001-2, ...); Root_ID and
  Judgment_ID are exported too.
* Whole numbers stored as floats in the master (e.g. Pages 80.0) are written
  without the trailing .0 in every output, sources.bib included.
* Cached formula values are exported (open and save the master in Excel or
  LibreOffice first, or download it from Google Sheets as .xlsx).
* Release filter: only data from sources whose SourceTable Permission_Status
  is in RELEASABLE ('granted', 'not_required') is exported. A blank status
  counts as not releasable. Withheld: forms whose Source is not releasable;
  cognates and borrowings whose own Source is not releasable or whose form
  was withheld (a withheld donor form is only unlinked; a borrowing with a
  blank Source, i.e. an unattributed judgment, is kept); cognate sets left
  with no members; sources.bib entries for non-releasable sources.
  IDs are still assigned to withheld rows, so numbering never collides.
* Unicode: every value read from the master is normalized to NFC (e.g.
  a + U+0301 -> U+00E1), so text typed with different keyboards or imported
  from different sources matches. Vowel + diacritic pairs with no precomposed
  form (ɔ̀, ɛ́) stay two code points, which is correct NFC. The master is not
  modified; the script prints how many cells it changed.
* EALex.xlsx: the same public tables are also written to one workbook in the
  repo root (one tab per CSV, plus a sources tab and an About tab), for people
  who prefer spreadsheets. It is built from the staged CSVs after the privacy
  checks, so it never holds anything cldf/ doesn't.
"""
import csv, os, re, shutil, sys, tempfile, unicodedata

try:
    from openpyxl import load_workbook
except ImportError:
    sys.exit("openpyxl missing: pip install openpyxl")

SPREADSHEET = os.path.expanduser("~/Documents/Linguistics/East African Lexome/EALex_Master.xlsx")
REPO_CLDF_FOLDER = os.path.expanduser("~/Documents/GitHub/east-african-lexome/cldf")
if len(sys.argv) >= 3:
    SPREADSHEET, REPO_CLDF_FOLDER = sys.argv[1], sys.argv[2]

# Sheets that must never be exported, whatever else changes.
PRIVATE_SHEETS = {"PeopleTable"}
# An exported column whose header matches this is treated as contact data.
CONTACT_HEADER = re.compile(r"e-?mail|phone|whats\s*app|contact|active_medium|street|postal", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")

# sheet -> (output file, columns to leave out, {master name: CLDF name})
TABLES = [
    ("LanguageTable",     "languages.csv",     {"Citation_Policy_Notes", "Sources_acquired", "Data_extracted", "Data_imported",
                                                "Lexemes_collected", "Forms_collected", "Roots_collected"}, {}),
    ("LanguagenodeTable", "languagenodes.csv", set(), {}),
    ("MeaningTable",      "parameters.csv",    {"Link_count"}, {}),
    ("FormTable",         "forms.csv",         set(), {"Meaning_ID": "Parameter_ID"}),
    # Language_ID, Set_Description and Root_Segments are look-up helpers for reading the sheet by eye
    ("CognateTable",      "cognates.csv",      {"Language_ID", "Set_Description", "Root_Segments"}, {}),
    ("CognatesetTable",   "cognatesets.csv",   {"Aligned_Forms"}, {}),
    ("BorrowingTable",    "borrowings.csv",    {"Target_Language", "Target_Form_Root", "Source_Form_Root"}, {}),
    ("OrthoRegistry",     "orthographies.csv", set(), {}),
]
# sheet -> (ID prefix, digits) for rows whose ID is blank
AUTO_ID = {"FormTable": ("form", 8), "CognateTable": ("cog", 7), "BorrowingTable": ("bor", 7)}

leaked = PRIVATE_SHEETS & {t[0] for t in TABLES}
if leaked: sys.exit(f"STOP: private sheet(s) {sorted(leaked)} listed for export. Remove from TABLES.")

if not os.path.exists(SPREADSHEET): sys.exit(f"Spreadsheet not found: {SPREADSHEET}")
if not os.path.isdir(REPO_CLDF_FOLDER): sys.exit(f"cldf folder not found: {REPO_CLDF_FOLDER}")
print(f"Reading: {SPREADSHEET}\nWriting: {REPO_CLDF_FOLDER}\n")
wb = load_workbook(SPREADSHEET, data_only=True, read_only=True)

nfc_changed = 0
def nfc(v):  # NFC-normalize and strip one cell; count cells that change
    global nfc_changed
    t = str(v).strip()
    n = unicodedata.normalize("NFC", t)
    if n != t: nfc_changed += 1
    return n

def read_sheet(name):
    rows = wb[name].iter_rows(values_only=True)
    header = next(rows)
    keep = [i for i, h in enumerate(header) if h not in (None, "")]
    names = [str(header[i]).strip() for i in keep]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes: sys.exit(f"STOP: {name} has duplicate column headers {dupes}. Rename them in the master.")
    out = []
    for r in rows:
        d = {n: ("" if i >= len(r) or r[i] is None else nfc(r[i])) for n, i in zip(names, keep)}
        if any(d.values()): out.append(d)
    return names, out

# Contact values from private sheets, used only to check that none reaches the output.
private_values = set()
for sheet in PRIVATE_SHEETS & set(wb.sheetnames):
    names, rows = read_sheet(sheet)
    for r in rows:
        for c in names:
            v = r.get(c, "")
            if CONTACT_HEADER.search(c) and len(re.sub(r"\D", "", v)) >= 6 or EMAIL.search(v):
                private_values.add(v)

def check_private(label, cols, rows):
    bad = [c for c in cols if CONTACT_HEADER.search(c)]
    if bad: sys.exit(f"STOP: {label} would export contact-like column(s) {bad}. Nothing was written to cldf/.")
    for r in rows:
        for v in (r.values() if isinstance(r, dict) else r):
            v = str(v)
            if EMAIL.search(v) or v in private_values:
                sys.exit(f"STOP: {label} contains contact data ({v[:3]}...). Nothing was written to cldf/.")

# ── release filter ────────────────────────────────────────────────────────────
RELEASABLE = {"granted", "not_required"}
_, _sources = read_sheet("SourceTable")
cleared = {r["ID"] for r in _sources if r.get("Permission_Status", "").lower() in RELEASABLE}

def releasable(source_field):  # all listed sources must be cleared; no source = withheld
    refs = [re.sub(r"\[.*?\]", "", s).strip() for s in source_field.split(";") if s.strip()]
    return bool(refs) and all(s in cleared for s in refs)

released_forms, live_sets, forms_by_root = set(), set(), {}

def release_filter(sheet, rows):
    kept = rows
    if sheet == "FormTable":
        kept = [r for r in rows if releasable(r.get("Source", ""))]
        released_forms.update(r["ID"] for r in kept)
        for r in kept:
            if r.get("Root_ID"): forms_by_root.setdefault(r["Root_ID"], []).append(r["ID"])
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
        # A blank Source means the borrowing judgment is not attributed yet; the data
        # itself is cleared through the target form. A cited Source must be cleared.
        kept = [r for r in rows if r["Target_Form_ID"] in released_forms
                and (not r.get("Source", "").strip() or releasable(r.get("Source", "")))]
        for r in kept:
            if r.get("Source_Form_ID") and r["Source_Form_ID"] not in released_forms:
                r["Source_Form_ID"] = ""
    if sheet != "FormTable" and len(kept) < len(rows):
        print(f"  [withheld {len(rows) - len(kept)} {sheet} rows]")
    return kept

def expand_cognates(cols, rows):
    """Root-level judgments -> one row per released form of the root."""
    out, unmatched = [], []
    for r in rows:
        forms = sorted(forms_by_root.get(r["Root_ID"], []))
        if not forms: unmatched.append(r["ID"]); continue
        for k, fid in enumerate(forms, 1):
            out.append({**r, "ID": f"{r['ID']}-{k}", "Judgment_ID": r["ID"], "Form_ID": fid})
    if unmatched: print(f"  [{len(unmatched)} cognate judgments have no released form for their Root_ID]")
    i = cols.index("Root_ID")
    cols = cols[:1] + ["Form_ID"] + cols[1:i] + ["Root_ID", "Judgment_ID"] + cols[i + 1:]
    return cols, out

def clean(v):  # whole numbers read back as '12.0' from float cells; booleans as CLDF expects
    if v in ("True", "False"): return v.lower()
    return v[:-2] if re.fullmatch(r"-?\d+\.0", v) else v

staging = tempfile.mkdtemp(prefix="ealex-cldf-")
outputs = []

for sheet, fname, exclude, rename in TABLES:
    names, rows = read_sheet(sheet)
    cols = [c for c in names if c not in exclude]
    if sheet == "MeaningTable":  # retired IDs are kept in the master (blank Name) but not exported
        retired = [r["ID"] for r in rows if not r["Name"]]
        rows = [r for r in rows if r["Name"]]
        if retired: print(f"  [skipped {len(retired)} retired meaning IDs: {', '.join(retired)}]")
    if sheet not in AUTO_ID and "ID" in cols:  # e.g. a totals row under LanguageTable
        blank = [r for r in rows if not r["ID"]]
        if blank:
            rows = [r for r in rows if r["ID"]]
            print(f"  [skipped {len(blank)} {sheet} row(s) with no ID (totals or notes)]")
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
    if sheet == "CognateTable" and "Form_ID" not in cols:
        n = len(rows)
        cols, rows = expand_cognates(cols, rows)
        print(f"  [{n} root-level cognate judgments -> {len(rows)} form rows]")
    rows = release_filter(sheet, rows)
    if sheet == "LanguageTable" and "Macroarea" not in cols:
        cols.insert(cols.index("Family"), "Macroarea")
        for r in rows: r["Macroarea"] = "Africa"
    if sheet == "OrthoRegistry":  # Name is required by Wordlist-metadata.json
        unnamed = [r.get("Ortho_ID", "?") for r in rows if not r.get("Name")]
        if unnamed: print(f"  [WARNING: {len(unnamed)} orthography row(s) have no Name and will fail CLDF validation: {', '.join(unnamed)}]")
    check_private(fname, cols, rows)
    with open(os.path.join(staging, fname), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([rename.get(c, c) for c in cols])
        for r in rows: w.writerow([clean(r.get(c, "")) for c in cols])
    outputs.append(fname)
    print(f"  {fname:<18}{len(rows):>6} rows")

# ── morphlabels.csv ───────────────────────────────────────────────────────────
# MorphLabelTable has two blocks side by side: the master label list (A-D:
# Label, Name, Description, Count) and per-language use (E-H: Language_ID,
# Label, Notes, Count). Exported as one row per language and label.
ml = list(wb["MorphLabelTable"].iter_rows(values_only=True))
hdr = [str(h).strip() if h else "" for h in ml[0]]
if hdr[:3] != ["Label", "Name", "Description"] or hdr[4:7] != ["Language_ID", "Label", "Notes"]:
    sys.exit(f"STOP: MorphLabelTable layout changed ({hdr[:8]}). Update the morphlabels export.")
s = lambda v: "" if v is None else nfc(v)
master = {s(r[0]): (s(r[1]), s(r[2])) for r in ml[1:] if s(r[0])}
labels = []
for r in ml[1:]:
    if len(r) > 5 and s(r[5]):
        if s(r[5]) not in master: sys.exit(f"STOP: MorphLabelTable label {s(r[5])} ({s(r[4])}) is not in the master list.")
        labels.append({"ID": f"{s(r[4])}_{s(r[5])}", "Language_ID": s(r[4]), "Label": s(r[5]), "Name": master[s(r[5])][0],
                       "Description": master[s(r[5])][1], "Notes": s(r[6])})
labels.sort(key=lambda d: (d["Language_ID"], d["Label"]))
ml_cols = ["ID", "Language_ID", "Label", "Name", "Description", "Notes"]
check_private("morphlabels.csv", ml_cols, labels)
with open(os.path.join(staging, "morphlabels.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(ml_cols)
    for d in labels: w.writerow([d[c] for c in ml_cols])
outputs.append("morphlabels.csv")
print(f"  {'morphlabels.csv':<18}{len(labels):>6} rows")

# ── partsofspeech.csv ─────────────────────────────────────────────────────────
# POStable has two blocks side by side: the 15 Part_Of_Speech codes (A-C: ID,
# Name, Description) and the crosswalk from each source's labels (D-H:
# Language_ID, Source, Source_POS, Part_Of_Speech, Count). Exported as one row
# per source label, with its code's Name and Description; rows from sources
# that are not cleared for release are withheld.
pt = list(wb["POStable"].iter_rows(values_only=True))
hdr = [s(h) for h in pt[0]]
if hdr[:7] != ["ID", "Name", "Description", "Language_ID", "Source", "Source_POS", "Part_Of_Speech"]:
    sys.exit(f"STOP: POStable layout changed ({hdr[:8]}). Update the partsofspeech export.")
codes = {s(r[0]): (s(r[1]), s(r[2])) for r in pt[1:] if s(r[0])}
pos, pos_withheld = [], 0
for r in pt[1:]:
    if len(r) < 7 or not s(r[5]): continue
    code = s(r[6])
    if code not in codes: sys.exit(f"STOP: POStable maps {s(r[5])} ({s(r[4])}) to {code}, which is not in the code list.")
    if s(r[4]) not in cleared: pos_withheld += 1; continue
    pos.append({"ID": f"{s(r[3])}_{s(r[4])}_{s(r[5])}", "Language_ID": s(r[3]), "Source": s(r[4]), "Source_POS": s(r[5]),
                "Part_Of_Speech": code, "Name": codes[code][0], "Description": codes[code][1]})
pos.sort(key=lambda d: (d["Part_Of_Speech"], d["Language_ID"], d["Source"], d["Source_POS"]))
if len({d["ID"] for d in pos}) < len(pos): sys.exit("STOP: POStable has duplicate Language_ID/Source/Source_POS rows.")
if pos_withheld: print(f"  [withheld {pos_withheld} POStable rows from uncleared sources]")
pos_cols = ["ID", "Language_ID", "Source", "Source_POS", "Part_Of_Speech", "Name", "Description"]
check_private("partsofspeech.csv", pos_cols, pos)
with open(os.path.join(staging, "partsofspeech.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(pos_cols)
    for d in pos: w.writerow([d[c] for c in pos_cols])
outputs.append("partsofspeech.csv")
print(f"  {'partsofspeech.csv':<18}{len(pos):>6} rows")

# ── sources.bib ───────────────────────────────────────────────────────────────
_, sources = read_sheet("SourceTable")
esc = lambda s: s.replace("{", "\\{").replace("}", "\\}").replace("&", "\\&")
bib = []
for r in sources:
    if not r.get("ID") or r["ID"] not in cleared: continue
    if r.get("Author"): r["Author"] = re.sub(r"\s*;\s*", " and ", r["Author"])  # BibTeX name separator
    fields = [f"  {b} = {{{esc(clean(r[a]))}}}" for a, b in [
        ("Author","author"),("Year","year"),("Title","title"),("Publisher","publisher"),
        ("Place","address"),("Journal","journal"),("Volume","volume"),("Pages","pages"),("URL","url")] if r.get(a)]
    note = [f"{k}: {r[k]}" for k in ("Language_Covered","Region_Covered","Source_Type","Data_Stream","License","Comment") if r.get(k)]
    if note: fields.append(f"  note = {{{esc(' | '.join(note))}}}")
    bib.append(f"@{r.get('Type') or 'misc'}{{{r['ID']},\n" + ",\n".join(fields) + "\n}\n")
check_private("sources.bib", [], [bib])
with open(os.path.join(staging, "sources.bib"), "w", encoding="utf-8") as f:
    f.write("\n".join(bib))
outputs.append("sources.bib")
print(f"  sources.bib       {len(bib):>6} entries")

# ── final scan of everything staged, then copy into cldf/ ─────────────────────
for fname in outputs:
    text = open(os.path.join(staging, fname), encoding="utf-8").read()
    if EMAIL.search(text) or any(v and v in text for v in private_values):
        sys.exit(f"STOP: contact data found in {fname}. Nothing was written to cldf/. (Staged copy: {staging})")

# ── EALex.xlsx: the same public data in one workbook, for spreadsheet users ──
# Built from the staged CSVs after the privacy scan, so it holds exactly what cldf/ holds.
from openpyxl import Workbook
from openpyxl.styles import Font
from datetime import date

TAB_NAMES = {"parameters.csv": "meanings (parameters)"}
NUM = re.compile(r"-?(0|[1-9]\d{0,14})(\.\d+)?")  # no leading zeros, so IDs like 0012 stay text

def cell(v):
    if NUM.fullmatch(v): return float(v) if "." in v else int(v)
    return v

def add_tab(title, header, rows):
    ws = book.create_sheet(title[:31])
    ws.append(header)
    for r in rows: ws.append([cell(v) for v in r])
    for c in ws[1]: c.font = Font(bold=True)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

book = Workbook()
about = book.active
about.title = "About"
for line in [
    "East African Lexome (EALex)",
    f"Generated {date.today().isoformat()} from the CLDF files in the cldf/ folder of",
    "https://github.com/terrillschrock/east-african-lexome",
    "",
    "Each tab holds the same rows as one file in cldf/ (languages.csv, forms.csv, ...).",
    "The CLDF files are the authoritative version; this workbook is a convenience copy.",
    "Tables link by ID: e.g. forms.Parameter_ID -> meanings.ID, forms.Language_ID -> languages.ID.",
    "See README.md and SCHEMA.md in the repository for what each column means.",
    "",
    "License: CC BY 4.0 (semantic domain IDs from SIL Rapid Word Collection, CC BY-SA 4.0).",
    "Please cite EALex as given in README.md.",
]:
    about.append([line])
about["A1"].font = Font(bold=True, size=14)
about.column_dimensions["A"].width = 100

for fname in outputs:
    if not fname.endswith(".csv"): continue
    with open(os.path.join(staging, fname), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    add_tab(TAB_NAMES.get(fname, fname[:-4]), rows[0], rows[1:])

# sources.bib as a table: the same fields the .bib holds, cleared sources only
SRC_COLS = ["ID", "Author", "Year", "Title", "Publisher", "Place", "Journal", "Volume", "Pages", "URL",
            "Language_Covered", "Region_Covered", "Source_Type", "License"]
src_rows = [[clean(r.get(c, "")) for c in SRC_COLS] for r in sources if r.get("ID") in cleared]
check_private("sources tab", SRC_COLS, src_rows)
add_tab("sources", SRC_COLS, src_rows)

xlsx_path = os.path.join(os.path.dirname(os.path.abspath(REPO_CLDF_FOLDER)), "EALex.xlsx")
book.save(os.path.join(staging, "EALex.xlsx"))

for fname in outputs:
    shutil.copy(os.path.join(staging, fname), os.path.join(REPO_CLDF_FOLDER, fname))
shutil.copy(os.path.join(staging, "EALex.xlsx"), xlsx_path)
shutil.rmtree(staging)
print(f"  EALex.xlsx        written to {xlsx_path}")
if nfc_changed: print(f"  [NFC-normalized {nfc_changed} cell reads; the master still has the un-normalized text]")
print("\nPrivacy checks passed. Done. Review the diff, then commit and push.")
