# CadÚnico no Prazo — Technical Note

## 1. The problem

The Cadastro Único (Single Registry) is the gateway to Bolsa Família, the BPC benefit and the Social Electricity Tariff (Tarifa Social) in Brazil. To keep the registry reliable, the Ministry of Social Development (MDS) runs a **Cadastral Qualification Action**. In the 2026 action, according to the MDS itself, **11,294,149 families** were included in the qualification processes; in the September 2026 balance, **45.2% of the families called in the review had not yet regularised** their registration. In 2025, 6.4 million families went through qualification processes.

Families usually lose the benefit without any bad faith: they do not know **what their deadline is** — because the deadline depends on the month of the last update and on the group ("público") they fell into — nor **which documents the CRAS office will require**. The official information exists, but it is spread across a normative instruction of dozens of pages, tables and FAQs.

## 2. What this tool does

**CadÚnico no Prazo** is a free, open-source, **100% offline** program that turns the official public rules into three simple answers:

1. **Deadline calculator** — the family enters the month/year of the last update and whether it receives a benefit; the program identifies its cohort in the 2026 Cadastral Review and shows the dates to avoid **blocking**, **cancellation** and **exclusion**, each date accompanied by the rule and the official source it came from.
2. **CRAS document checklist** — generated from the family's composition (children, elderly members, a single adult, a person with a disability, a legal guardian, informal work, a single-person family), separating what is **mandatory** from what merely **helps**.
3. **Plain-language explainer** — the difference between averiguação (cross-checking), revisão (review), bloqueio (blocking), suspensão (suspension) and cancelamento (cancellation).

## 3. The rules, verified against official sources

Rules verified on **2026-12-31** in the official MDS sources (gov.br):

- **Update every 24 months** — the Cadastro Único must be updated at least every 24 months, even if nothing changed in the family (Decree nº 11.016/2022; Portaria MC nº 810/2022). Beneficiaries may be called between 18 and 24 months (Law nº 15.077/2024).
- **2026 Cadastral Review (REV26)** — beneficiary families (Bolsa Família, BPC or Social Tariff) were divided into cohorts by the month of the last update: Público 1 = up to November/2023; Público 2 = December/2023; Públicos 3 to 15 = January/2024 to January/2025, one per month. The blocking and cancellation deadlines of each cohort are in **Table 7 of Annex I of Joint Normative Instruction SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, of 30/01/2026 (August/2026 edition)** — the May/2026 edition postponed the Review deadlines, and the August edition is the one in force. Families **without** a benefit and without an update since December/2023 form Público 16: for them there is no blocking or cancellation, only exclusion.
- **Exclusion at 48 months** — without an update, the registration is excluded in the month it completes 48 months outdated (Portaria MC nº 810/2022, art. 27). For Público 1, the official table presents a **range** (March/2027 to November/2027), because that cohort gathers many different months — the tool shows the range and the family's own 48-month month, never an invented day.
- **Regularisation** — an update made on or after **12/01/2026** counts as regularised (Joint IN nº 2/2026, Annex I, item 4.2).
- **Mandatory documents** — Family Head (Responsável Familiar): CPF (preferably) or Voter ID, a photo identity document and proof of residence (or a signed residence declaration). Other family members: at least one document from an official list (CPF, certificates, RG identity card, Work Card, Voter ID, RANI for Indigenous people). Legal Guardian (Responsável Legal): CPF and proof of guardianship/curatorship, plus the represented person's documents. Single-person families: the photo document is included in the system and a Responsibility Term is signed (Joint IN nº 4/2023), with exceptions for Indigenous, quilombola and homeless families (Portaria MC nº 810/2022; Joint IN nº 2/2026, Annex I, item 10; MDS FAQ, question 75).
- **BPC** — a registration outdated for more than 24 months can lead to an INSS notification, blocking (for up to two payments), suspension and, 30 days later, cessation of the benefit (Joint IN nº 2/2026, Annex I, item 5.4).

### What the tool refuses to invent

- **2026 Cadastral Cross-Checking (AVE26):** since the May/2026 edition, the cross-checking has a single cohort (non-beneficiary families selected by divergence signs — family composition or CNIS income), not by the month of the last update. There is no official table linking the month of the last update to a cross-checking deadline. The only date in the official cross-checking table (Table 6) is the deadline to avoid exclusion, 12/08/2027, for families actually called into that cohort. So, for families called by the cross-checking process, the tool **does not compute an exact date**: it explains why and tells the family to follow the deadline in its own summons.
- **Dates marked with "\*\*" in the official table** (in the August/2026 edition: the cancellation dates of Públicos 7 to 9 and the 2027 deadlines of Públicos 10 to 15) may change with the 2027 operational calendar. The tool shows the official date **and** that warning, together.
- Municipalities under a recognised emergency or public calamity may have deadlines extended by the programme management — the tool does not know the family's municipality and says so.

## 4. The five concepts, in plain language

- **Averiguação cadastral (cross-checking)** — a check: the government cross-references the registry with other databases and calls the family if there is a difference (who lives in the house, income).
- **Revisão cadastral (review)** — the call for those who have not updated for more than 24 months.
- **Bloqueio (blocking)** — the payment is held, but the benefit still exists; in the qualification process it lasts up to three months, and regularisation releases the amounts under the programme's rules.
- **Suspensão (suspension)** — under the BPC rules, after notification and blocking without an update, the payment stops being sent; the person has 30 days to update before cessation.
- **Cancelamento (cancellation)** — the benefit ends; returning depends on reversal by the municipal management or on a new analysis. Without an update for 48 months, the registration is **excluded**.

## 5. Honest limits

- The tool **does not access** the Cadastro Único, **does not see** any family's data and **does not update** any registration. It works only with the public rules and with what the family itself types, on its own device, without internet.
- It **does not replace** the official summons (which may carry the family's exact date), the Cadastro Único app, the 121 hotline or the CRAS office.
- The rules are those verified on the date shown by the program ("rules as of"). If the MDS publishes a new edition of the normative instruction, the tables must be updated — the code keeps every date next to its source precisely so that this check is possible. The repeatable procedure for that re-verification and update is documented in `docs/update-protocol.md`.

## 6. Architecture

Pure Python, standard library only, no network: `rules.py` holds the official tables with their sources; `calculator.py` turns month/year + family situation into the deadline timeline; `checklist.py` builds the document list by family composition; `explainer.py` carries the concepts in plain language; `cli.py` is the command-line interface. Automated tests cover the boundary months of every cohort, leap years, the checklist compositions and the cases in which no date may be computed.
