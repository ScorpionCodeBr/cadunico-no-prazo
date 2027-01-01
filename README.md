# CadÚnico no Prazo

**Your Cadastro Único deadline, in plain language — offline, no sign-up, no guesswork.**

In Brazil's 2026 Cadastral Qualification Action, the Ministry of Social Development (MDS) called **11,294,149 families** to update the Cadastro Único (the single registry behind Bolsa Família, the BPC benefit and the Social Electricity Tariff) — and, in the September 2026 balance, **45.2% had not yet regularised**. Many families lose the benefit not through fraud, but because they do not know **what their deadline is** (it depends on the month of the last update and on the family's cohort, the "público", in the Cadastral Review) nor **which documents the CRAS office will require**.

**CadÚnico no Prazo** turns the official public rules into direct answers, on your own device, **100% offline**:

- **Deadline calculator** — enter the month/year of the last update and whether the family receives Bolsa Família, BPC or the Social Tariff. The program shows the dates to avoid **blocking**, **cancellation** and **exclusion** — each date with the rule and the official source behind it.
- **Document checklist** — what to take to the CRAS office for your family (children, elderly members, a single adult, a person with a disability, a legal guardian, informal work, a single-person family), separating **mandatory** from **helpful**.
- **Plain-language explainer** — cross-checking, review, blocking, suspension and cancellation, without legalese.

## Honesty first

- The dates come from **Table 7 of Annex I of MDS Joint Normative Instruction nº 2/2026 (August/2026 edition)** and from the official MDS FAQ (gov.br), verified on **2026-12-31**. Every deadline is shown with its source.
- Where the official rule is a **range** (Público 1 exclusion) or **may change** (2027 dates marked "**" in the official table), the program shows exactly that — **no date is invented**.
- For the **Cadastral Cross-Checking (Averiguação)**, there is no official table by month of last update: the program **refuses** to compute an exact date and explains why.
- The program **does not access your registry**, sees nobody's data and **updates nothing**. It does not replace the official summons, the Cadastro Único app, the 121 hotline or the CRAS office.

## How to use

**In the browser (no install, no server):** open the project site — the calculator and the CRAS checklist run entirely on your device, from the same verified rule table as the command-line version.

```bash
# What is my deadline? (beneficiary family, last update in Jan/2024)
python -m cadunico_prazo prazo --ultima-atualizacao 01/2024 --beneficiario

# What do I take to CRAS? (2 children, 1 elderly member, informal work)
python -m cadunico_prazo documentos --criancas 2 --idosos 1 --trabalho-informal

# What does "bloqueio" (blocking) mean? (no argument: all five concepts)
python -m cadunico_prazo explicar bloqueio
```

Requires Python 3.10+. Standard library only: nothing to install, no network.

## Open implementation note

The ideas, architecture and methods published here are open: **any country, government, public body or regulator, institution or company may apply and implement them — in whole or in part, as applicable to its competence and legal order — adapting them to its own reality, without any need for authorization.**

## License

Open source under **AGPLv3**. The cited official rules and texts belong to their issuing bodies (MDS/Federal Government of Brazil).

---

*Read in [Português](README.pt-BR.md) or [Español](README.es.md). Full technical note: [docs/design.md](docs/design.md). Rule-table update protocol: [docs/update-protocol.md](docs/update-protocol.md).*
