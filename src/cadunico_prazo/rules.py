"""Verified official rules for the CadÚnico 2026 qualification action.

Every date in this module comes from an official MDS/gov.br source,
checked on 2026-12-31. Rules as of: 2026-12-31.

Primary source for the REV26 cohort table (públicos, deadlines to avoid
blocking and cancellation, exclusion months):

  Instrução Normativa Conjunta SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, de
  30 de janeiro de 2026, Anexo I (edição de março/2026), Quadro 1
  (organização dos públicos) e Quadro 4 (datas de convocações e
  repercussões da REV26). The same Quadro 4 is republished in the MDS
  official FAQ "Ação de Qualificação Cadastral de 2026" on gov.br
  (perguntas 9 e 16, updated 04/05/2026 and 26/10/2026).

IMPORTANT HONESTY NOTES
- Dates in Quadro 4 marked with "**" in the official table may change
  at the end of 2026, according to the 2027 operational calendar of the
  Bolsa Família programme. They are flagged here as ``may_change=True``.
- For Público 1 the official exclusion entry is a RANGE (the month in
  which each family completes 48 months without updating, starting in
  November/2026). This module therefore returns a range or a computed
  48-month month, never an invented single day.
- The Averiguação Cadastral 2026 (AVE26) family groups were, in the
  normative instruction itself, "to be defined and published during
  2026". There is NO official month-of-last-update table for AVE26, so
  this tool refuses to compute a precise AVE26 deadline.
"""

from __future__ import annotations

from dataclasses import dataclass

RULES_AS_OF = "2026-12-31"

SOURCE_IN2 = (
    "Instrução Normativa Conjunta SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, de "
    "30/01/2026, Anexo I (edição de março/2026), Quadros 1 e 4 — gov.br/MDS"
)
SOURCE_FAQ = (
    "MDS, Perguntas Frequentes da Ação de Qualificação Cadastral de 2026 "
    "(gov.br), perguntas 1, 7, 9 e 16, atualizadas em 2026"
)
SOURCE_DOCS = (
    "Portaria MC nº 810/2022 e Instrução Normativa Conjunta nº 2/2026, "
    "Anexo I, 'Orientações Gerais' (item 9); MDS, Perguntas Frequentes, "
    "pergunta 75 (documentos para atualização cadastral) — gov.br"
)
SOURCE_24_MONTHS = (
    "Decreto nº 11.016/2022 e Portaria MC nº 810/2022 (atualização do "
    "Cadastro Único pelo menos a cada 24 meses); Lei nº 15.077/2024 "
    "(convocação de beneficiários entre 18 e 24 meses) — gov.br/MDS"
)
SOURCE_48_MONTHS = (
    "Portaria MC nº 810/2022, art. 27, e Instrução Normativa Conjunta "
    "nº 2/2026, Anexo I, item 4.8 (exclusão lógica aos 48 meses sem "
    "atualização) — gov.br/MDS"
)


@dataclass(frozen=True)
class Cohort:
    """One REV26 público (cohort) and its official deadlines."""

    publico: int
    # (year, month) of last update that defines the cohort; None for
    # Público 1 (any month up to and including November/2023).
    month: tuple[int, int] | None
    block_deadline: str | None  # "DD/MM/YYYY" or None (does not apply)
    cancel_deadline: str | None
    may_change: bool  # official "**" flag: may change with the 2027 calendar
    exclusion_note: str  # official exclusion entry from Quadro 4


# Quadro 4 of IN Conjunta nº 2/2026 (Anexo I), generation reference
# 09/01/2026 for all cohorts below. Exclusion entries: "*" in the
# official table means "month in which the family completes 48 months
# without updating"; Público 1's entry is an explicit range.
REV26_COHORTS: tuple[Cohort, ...] = (
    Cohort(1, None, "09/04/2026", "11/06/2026", False,
           "intervalo: novembro de 2026 a novembro de 2027 (mês dos 48 meses)"),
    Cohort(2, (2023, 12), "07/05/2026", "09/07/2026", False, "dezembro de 2027"),
    Cohort(3, (2024, 1), "11/06/2026", "06/08/2026", False, "janeiro de 2028"),
    Cohort(4, (2024, 2), "07/05/2026", "09/07/2026", False, "fevereiro de 2028"),
    Cohort(5, (2024, 3), "11/06/2026", "06/08/2026", False, "março de 2028"),
    Cohort(6, (2024, 4), "09/07/2026", "10/09/2026", False, "abril de 2028"),
    Cohort(7, (2024, 5), "06/08/2026", "08/10/2026", False, "maio de 2028"),
    Cohort(8, (2024, 6), "10/09/2026", "12/11/2026", False, "junho de 2028"),
    Cohort(9, (2024, 7), "08/10/2026", "10/12/2026", True, "julho de 2028"),
    Cohort(10, (2024, 8), "12/11/2026", "07/01/2027", True, "agosto de 2028"),
    Cohort(11, (2024, 9), "10/12/2026", "11/02/2027", True, "setembro de 2028"),
    Cohort(12, (2024, 10), "07/01/2027", "11/03/2027", True, "outubro de 2028"),
    Cohort(13, (2024, 11), "11/02/2027", "08/04/2027", True, "novembro de 2028"),
    Cohort(14, (2024, 12), "11/03/2027", "06/05/2027", True, "dezembro de 2028"),
    Cohort(15, (2025, 1), "08/04/2027", "11/06/2027", True, "janeiro de 2029"),
)

# Público 16: non-beneficiary families (no PBF, BPC or TSEE) whose last
# update was in December/2023 or earlier. No blocking/cancellation
# applies; exclusion happens in the month the family completes 48
# months without updating, inside the official window January/2027 to
# dezembro de 2027 (Quadro 4).
PUBLICO_16_WINDOW = ((2027, 1), (2027, 12))

# A registration counts as regularised in REV26 when the family updates
# on or after 12/01/2026 (IN Conjunta nº 2/2026, Anexo I, item 4.2).
REGULARISATION_FROM = "12/01/2026"
