# Rule-table update protocol

A repeatable procedure to re-verify and refresh the deadline tables
when the MDS publishes a new edition of Joint Normative Instruction
nº 2/2026 (or a successor instruction). Whoever runs this protocol
does not need to know the project: just follow the steps in order.
Expected time: under an hour when nothing changes; one careful
working day when the table changes.

## Rules that never change in this process

- **Never invent a date.** If the new edition does not define a
  cohort by month of last update (as with the Cadastral
  Cross-Checking — AVE26), the calculator keeps returning "unknown",
  with the explanation — never a date computed from another table.
- **Every date carries its rule and its official source.** No date
  enters the table without the table/item it was copied from.
- **A range stays a range.** If the official source gives a range
  (e.g. Público 1 exclusion) or a "may change" mark (`**`), the
  table stores the range and the mark **per date** — never an
  invented single day or a generic mark.
- **Mandatory and helpful documents stay strictly separate**, in
  all three languages.
- **Single source:** `src/cadunico_prazo/rules.py` is the only copy
  of the table. The site and the in-browser calculator are
  **generated** from it by `tools/build_site.py` — never hand-edit
  the table in HTML or JavaScript.

## Step 1 — Check the official source

1. Open the official MDS legislation page (gov.br), normative
   instructions section for the Cadastral Qualification Action, and
   download the Annex I PDF of the instruction in force.
2. Note, from the PDF's first page: the instruction's number and
   date, its **edition** (month/year) and how many editions there
   have been (each edition's introduction summarises what the
   previous ones changed).
3. Also check the gov.br FAQ page of the 2026 Cadastral
   Qualification Action (update date in the page footer) and any
   Cadastro Único official bulletins citing the instruction.
4. Record the check — date, edition found and official address —
   before touching any file.

**If the edition is the same one already encoded** (compare with the
`rules.py` header and `SOURCE_IN2`): no rule changed. Note the check
in `CHANGELOG.md` (three languages) and **stop here** — the
`RULES_AS_OF` stamp does **not** move, because it marks the date of
the rules in force, not of the last look.

## Step 2 — Compare, table by table

With the new PDF open, compare against `rules.py`, item by item:

- cohort organisation (who is in each cohort, and by which month of
  last update);
- the Review deadline table (blocking, cancellation, exclusion) —
  date by date, cohort by cohort, **including the `**` marks kept
  separately for blocking and cancellation**;
- the Cross-Checking deadline table (whether cohorts are defined;
  which dates exist, and for whom they apply);
- the date from which an update counts as regularisation;
- rules cited outside the tables and used by the tool (e.g. blocking
  duration, the 24-month rule, exclusion at 48 months, the documents
  item in the general guidance, flexibilities with an end date);
- the FAQ entries cited in `rules.py` (`SOURCE_FAQ`, `SOURCE_DOCS`)
  — number and text of each question used.

Write down every difference as "before → after", with the new
source's table/item. A difference not on that list does not enter
the code.

## Step 3 — Update the single source

1. Edit **only** `src/cadunico_prazo/rules.py`: dates, per-date `**`
   marks, exclusion ranges, source strings (`SOURCE_*`) and the
   module header (edition, tables, honesty notes).
2. Update `RULES_AS_OF` to the date of this re-verification — the
   stamp changes **whenever** any rule changes.
3. If a new cohort appears or a cohort's definition changes, adjust
   `calculator.py`/`checklist.py` only where the Step 2 difference
   list says so — and preserve the no-invented-date behaviour for
   cohorts with no by-month table.
4. Update the texts that cite dates or tables: `docs/design.md`,
   `docs/design.pt-BR.md`, `docs/design.es.md`, the three `README.*`
   files and the examples in `examples/` — always in all three
   languages.

## Step 4 — Test

1. First run the tests targeted at what changed:
   `python -m pytest tests/ -k <pattern>` (and update the tests that
   encode old dates, citing the new edition in the comment).
2. Then run the full suite **once**: `python -m pytest tests/`.
3. The JavaScript↔Python parity of the site calculator
   (`tests/test_web_calculator.py`) must pass without exception: it
   guarantees the browser uses the same table as `rules.py`.

## Step 5 — Rebuild the site and check

1. `python tools/build_site.py`
2. Check in the diff that the four pages changed together when the
   table changes: `index.html`, `pt/index.html`, `en/index.html`,
   `es/index.html` — and that the displayed "rules as of" stamp is
   the new `RULES_AS_OF`.

## Step 6 — Record and publish

1. A `CHANGELOG.md` entry, in the three languages, with: old edition
   → new edition, examples of dates that changed (before → after),
   what did **not** change, and the new rules stamp.
2. Personal-data scan before committing: the maintainer's name (all
   variants) and any personal data — the result must be **zero**.
   No personal authorship in commits or files.
3. Commit, push and, once the site is live, verify HTTP 200 on `/`,
   `/pt/`, `/en/` and `/es/`.
4. If the update closes a `docs/ROADMAP.md` milestone, update the
   table and the percentage in the same commit.

## Check log

| Date | Edition found | Result |
|---|---|---|
| 2026-12-31 | August/2026 (4th edition) | Table updated from the March/2026 edition to the August/2026 edition (Table 7) |
| 2027-01-01 | August/2026 (4th edition) | No change; stamp kept at 2026-12-31 |
| 2027-01-01 | August/2026 (4th edition) | No change; E4 protocol documented in this file |
| 2027-01-01 | August/2026 (4th edition) | No change; stamp kept at 2026-12-31 |
| 2027-01-02 | August/2026 (4th edition) | No change; stamp kept at 2026-12-31 |
