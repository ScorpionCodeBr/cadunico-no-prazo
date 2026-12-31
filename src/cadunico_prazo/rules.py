"""Verified official rules for the CadÚnico 2026 qualification action.

Every date in this module comes from an official MDS/gov.br source,
checked on 2026-12-31. Rules as of: 2026-12-31.

Primary source for the REV26 cohort table (públicos, deadlines to avoid
blocking and cancellation, exclusion months):

  Instrução Normativa Conjunta SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, de
  30 de janeiro de 2026, Anexo I (EDIÇÃO DE AGOSTO/2026), Quadro 2
  (organização dos públicos da REV26) e Quadro 7 (datas de convocações
  e repercussões da REV26), and Quadro 6 for the AVE26 dates. The
  August/2026 edition is the fourth edition of the instruction: the
  May/2026 edition postponed the REV26 deadlines, and the August
  edition changed the home-interview rules for single-person REV26
  families and the AVE26 cancellation-reversal guidance. The deadlines
  encoded here are the AUGUST ones — they differ from the March/2026
  edition's Quadro 4 for almost every cohort.

IMPORTANT HONESTY NOTES
- Dates in Quadro 7 marked with "**" in the official table may change
  at the end of 2026, according to the 2027 operational calendar of the
  Bolsa Família programme. The flag is kept PER DATE here
  (``block_may_change`` / ``cancel_may_change``), because in the August
  table some cohorts have only the cancellation date marked.
- For Público 1 the official exclusion entry is a RANGE (starting in
  March/2027, in the month in which each family completes 48 months
  without updating, through November/2027). This module therefore
  returns a range or a computed 48-month month, never an invented
  single day.
- The Averiguação Cadastral 2026 (AVE26) has, since the May/2026
  edition, a single defined público (Público 1: non-beneficiary
  families selected by inconsistency criteria — family composition
  divergence or CNIS income member exclusion — NOT by the month of
  the last update). There is NO official month-of-last-update table
  for AVE26, so this tool refuses to compute a precise AVE26 deadline
  from the update month alone; the only AVE26 date in the official
  table (Quadro 6) is the deadline to avoid logical exclusion,
  12/08/2027, which applies to families actually called into that
  público.
"""

from __future__ import annotations

from dataclasses import dataclass

RULES_AS_OF = "2026-12-31"

SOURCE_IN2 = (
    "Instrução Normativa Conjunta SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, de "
    "30/01/2026, Anexo I (edição de agosto/2026), Quadros 2, 6 e 7 — gov.br/MDS"
)
SOURCE_FAQ = (
    "MDS, Perguntas Frequentes da Ação de Qualificação Cadastral de 2026 "
    "(gov.br), perguntas 1, 7, 9 e 16, atualizadas em 2026"
)
SOURCE_DOCS = (
    "Portaria MC nº 810/2022 e Instrução Normativa Conjunta nº 2/2026, "
    "Anexo I, 'Orientações Gerais' (item 10); MDS, Perguntas Frequentes, "
    "pergunta 75 (documentos para atualização cadastral) — gov.br"
)
SOURCE_24_MONTHS = (
    "Decreto nº 11.016/2022 e Portaria MC nº 810/2022 (atualização do "
    "Cadastro Único pelo menos a cada 24 meses); Lei nº 15.077/2024 "
    "(convocação de beneficiários entre 18 e 24 meses) — gov.br/MDS"
)
SOURCE_48_MONTHS = (
    "Portaria MC nº 810/2022, art. 27, e Instrução Normativa Conjunta "
    "nº 2/2026, Anexo I, item 4.16 (exclusão lógica aos 48 meses sem "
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
    block_may_change: bool  # official "**" flag on the block date
    cancel_may_change: bool  # official "**" flag on the cancel date
    exclusion_note: str  # official exclusion entry from Quadro 7

    @property
    def may_change(self) -> bool:
        """True when any of this cohort's dates carries the "**" flag."""
        return self.block_may_change or self.cancel_may_change


# Quadro 7 of IN Conjunta nº 2/2026 (Anexo I, August/2026 edition),
# generation reference 09/01/2026 for all cohorts below. Exclusion
# entries: "*" in the official table means "month in which the family
# completes 48 months without updating"; Público 1's entry is an
# explicit range (March/2027 to November/2027).
REV26_COHORTS: tuple[Cohort, ...] = (
    Cohort(1, None, "09/07/2026", "08/10/2026", False, False,
           "intervalo: março de 2027 a novembro de 2027 (mês dos 48 meses)"),
    Cohort(2, (2023, 12), "06/08/2026", "12/11/2026", False, False, "dezembro de 2027"),
    Cohort(3, (2024, 1), "10/09/2026", "10/12/2026", False, False, "janeiro de 2028"),
    Cohort(4, (2024, 2), "09/07/2026", "08/10/2026", False, False, "fevereiro de 2028"),
    Cohort(5, (2024, 3), "06/08/2026", "12/11/2026", False, False, "março de 2028"),
    Cohort(6, (2024, 4), "10/09/2026", "10/12/2026", False, False, "abril de 2028"),
    Cohort(7, (2024, 5), "08/10/2026", "07/01/2027", False, True, "maio de 2028"),
    Cohort(8, (2024, 6), "12/11/2026", "11/02/2027", False, True, "junho de 2028"),
    Cohort(9, (2024, 7), "10/12/2026", "11/03/2027", False, True, "julho de 2028"),
    Cohort(10, (2024, 8), "07/01/2027", "08/04/2027", True, True, "agosto de 2028"),
    Cohort(11, (2024, 9), "11/02/2027", "06/05/2027", True, True, "setembro de 2028"),
    Cohort(12, (2024, 10), "11/03/2027", "10/06/2027", True, True, "outubro de 2028"),
    Cohort(13, (2024, 11), "08/04/2027", "08/07/2027", True, True, "novembro de 2028"),
    Cohort(14, (2024, 12), "06/05/2027", "12/08/2027", True, True, "dezembro de 2028"),
    Cohort(15, (2025, 1), "10/06/2027", "09/09/2027", True, True, "janeiro de 2029"),
)

# Público 16: non-beneficiary families (no PBF, BPC or TSEE) whose last
# update was in December/2023 or earlier. No blocking/cancellation
# applies; exclusion happens in the month the family completes 48
# months without updating, inside the official window January/2027 to
# December/2027 (Quadro 7).
PUBLICO_16_WINDOW = ((2027, 1), (2027, 12))

# AVE26 (Quadro 6, August/2026 edition): a single público of
# non-beneficiary families, generation reference 08/05/2026. Blocking
# and cancellation do NOT apply; the only date is the deadline to
# regularise and avoid logical exclusion. Selection is by inconsistency
# criteria, never by the month of the last update.
AVE26_EXCLUSION_DEADLINE = "12/08/2027"
AVE26_REGULARISATION_FROM = "11/05/2026"

# A registration counts as regularised in REV26 when the family updates
# on or after 12/01/2026 (IN Conjunta nº 2/2026, Anexo I, item 4.2).
REGULARISATION_FROM = "12/01/2026"
