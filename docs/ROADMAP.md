# Roadmap and honest ruler

The ruler counts **only what this project controls**: design, code,
tests, documentation and the public site ("só nós e código" — only us
and code). It does **not** count anything that depends on the MDS, on
municipalities, on families adopting the tool, or on future editions
of official rules. Version stayed **0.1.x** until the ruler was full; at 14/14 the version is **1.0.0**.

## Sub-milestones

| # | Sub-milestone | Status |
|---|---|---|
| A1 | Problem framing and pain evidence (11,294,149 families called in 2026; 45.2% not regularised in the September balance — MDS) | done |
| A2 | Official rules verified against MDS/gov.br sources, with per-date citations and a "rules as of" stamp | done |
| B1 | Deadline calculator: REV26 cohorts (Públicos 1–15) by month of last update, with block/cancel deadlines from the official Table 7 (August/2026 edition; formerly Table 4) | done |
| B2 | Público 16 handling (no block/cancel; exclusion only) and official exclusion ranges shown as ranges | done |
| B3 | 24-month general update rule and 18–24-month beneficiary summons window for families not called in REV26 | done |
| B4 | No-invented-date behaviour: Averiguação refuses a precise date and explains why; "**" dates flagged as changeable | done |
| C1 | CRAS document checklist by family composition (children, elderly, single adult, single-person, legal guardian, disability, informal work, indigenous/quilombola, street situation) | done |
| C2 | Plain-language explainer: averiguação, revisão, bloqueio, suspensão, cancelamento | done |
| D1 | Automated tests: cohort boundary months, leap years, checklist compositions, no-date cases, CLI | done |
| D2 | CLI with plain-language and JSON output, 100% offline, stdlib only | done |
| E1 | Trilingual documentation and site (PT/EN/ES) generated from sources | done |
| E2 | Simple static web version of the calculator and checklist usable in the browser (no server) | done |
| E3 | WhatsApp-style printable one-page summary (PDF-ready HTML) of the family's deadline and checklist | done |
| E4 | Update protocol: a documented, repeatable procedure to re-verify and refresh the rule tables when the MDS publishes a new edition of the normative instruction (`docs/update-protocol.md`, PT/EN/ES, with a check log) | done |

**Current: 14 / 14 = 100% of v1.0.**

## Post-v1.0 (not counted in the ruler)

- New qualification actions (e.g. a future REV27) and their tables —
  these depend on the MDS publishing new rules, so they are an
  operational update, not a v1.0 milestone.
- Distribution through app stores, CRAS partnerships or messaging
  bots — adoption by third parties is never part of the denominator.
