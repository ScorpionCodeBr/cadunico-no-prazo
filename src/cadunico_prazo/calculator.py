"""Deadline calculator for CadÚnico qualification processes.

Input: month/year of the family's last cadastral update, whether the
family receives a social benefit (PBF, BPC or TSEE), and which process
the family was called into (revisão, averiguação, or unknown).

Output: a plain-language timeline in which EVERY date is shown with
the rule and the official source behind it. When the official rules do
not define a precise date for the family's situation, the calculator
refuses to invent one and explains why.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .dates_util import add_months, months_between
from .rules import (
    AVE26_EXCLUSION_DEADLINE,
    AVE26_REGULARISATION_FROM,
    PUBLICO_16_WINDOW,
    REGULARISATION_FROM,
    REV26_COHORTS,
    RULES_AS_OF,
    SOURCE_24_MONTHS,
    SOURCE_48_MONTHS,
    SOURCE_FAQ,
    SOURCE_IN2,
)

MONTHS_PT = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]


def month_label(year: int, month: int) -> str:
    return f"{MONTHS_PT[month - 1]} de {year}"


@dataclass
class Step:
    title: str
    when: str
    rule: str
    source: str


@dataclass
class Result:
    status: str  # rev26 | publico16 | not_called | unknown_cohort
    summary: str
    publico: int | None = None
    steps: list[Step] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    rules_as_of: str = RULES_AS_OF


def _cohort_for(year: int, month: int):
    for cohort in REV26_COHORTS:
        if cohort.month is not None and cohort.month == (year, month):
            return cohort
    if (year, month) <= (2023, 11):
        return REV26_COHORTS[0]  # Público 1: up to November/2023
    return None


def _exclusion_month(year: int, month: int) -> tuple[int, int]:
    """Month in which the registration completes 48 months outdated."""
    return add_months(year, month, 48)


def calculate(last_year: int, last_month: int, beneficiary: bool,
              process: str = "revisao") -> Result:
    """Compute the family's qualification timeline.

    ``process`` is one of: "revisao", "averiguacao", "desconhecido".
    """
    if not 1 <= last_month <= 12:
        raise ValueError("month must be between 1 and 12")

    if process == "averiguacao":
        return Result(
            status="unknown_cohort",
            summary=(
                "Não é possível calcular uma data exata para a Averiguação "
                "Cadastral 2026 só com o mês da última atualização. Na "
                "edição de agosto/2026 da norma, a Averiguação tem um "
                "público único (Público 1), formado por famílias SEM "
                "benefício escolhidas por sinais de divergência no "
                "cadastro (quem mora na casa ou pessoas excluídas após o "
                "cruzamento de renda do CNIS) — e não pelo mês da última "
                "atualização. Por isso o prazo da sua família é o que "
                "está na convocação que ela recebeu (mensagem no "
                "aplicativo do Cadastro Único, carta ou aviso do CRAS). "
                "Não aceite um prazo calculado por fora: confira a "
                "convocação ou ligue 121."
            ),
            warnings=[
                "Se a sua família foi chamada para o Público 1 da "
                "Averiguação 2026, o quadro oficial (Quadro 6) traz UMA "
                f"data: regularizar até {AVE26_EXCLUSION_DEADLINE} para "
                "evitar a exclusão do cadastro. Para esse público NÃO "
                "há bloqueio nem cancelamento de benefício. Vale como "
                "regularização a atualização feita a partir de "
                f"{AVE26_REGULARISATION_FROM}.",
                "A Averiguação confere diferenças entre o cadastro e "
                "outras bases do governo (por exemplo, quem mora na casa "
                "ou a renda). Para regularizar na Averiguação, a regra "
                "exige entrevista em casa para todas as famílias, com "
                "exceções (área de violência, local de difícil acesso, "
                "calamidade, família indígena ou quilombola, situação "
                "de rua, entre outras).",
            ],
        )

    if beneficiary:
        cohort = _cohort_for(last_year, last_month)
        if cohort is not None:
            ey, em = _exclusion_month(last_year, last_month)
            if cohort.publico == 1 and (ey, em) < (2027, 3):
                ey, em = (2027, 3)  # official window starts March/2027
            steps = [
                Step(
                    "Atualize até esta data para evitar o BLOQUEIO do "
                    "Bolsa Família",
                    cohort.block_deadline,
                    f"Sua família está no Público {cohort.publico} da "
                    "Revisão Cadastral 2026, definido pelo mês da última "
                    f"atualização ({month_label(last_year, last_month)}).",
                    SOURCE_IN2,
                ),
                Step(
                    "Atualize até esta data para evitar o CANCELAMENTO "
                    "do Bolsa Família e da Tarifa Social",
                    cohort.cancel_deadline,
                    "Se o cadastro continuar sem atualização depois do "
                    "bloqueio, o benefício é cancelado.",
                    SOURCE_IN2,
                ),
                Step(
                    "Exclusão do Cadastro Único",
                    month_label(ey, em),
                    "Sem atualização, o cadastro é excluído no mês em "
                    "que completa 48 meses desatualizado. No quadro "
                    f"oficial, a entrada deste público é: "
                    f"'{cohort.exclusion_note}'.",
                    SOURCE_48_MONTHS,
                ),
            ]
            warnings = [
                "Vale como regularização qualquer atualização feita a "
                f"partir de {REGULARISATION_FROM}.",
                "Bloqueio não é cancelamento: no bloqueio, o pagamento "
                "fica retido por até três meses e depois o benefício é "
                "cancelado se o cadastro continuar sem regularização "
                "(IN Conjunta nº 2/2026, Anexo I, item 5.2.1, edição de "
                "agosto/2026).",
            ]
            if cohort.may_change:
                warnings.append(
                    "ATENÇÃO: no quadro oficial, uma ou mais datas "
                    "deste público estão marcadas com '**': elas podem "
                    "mudar no fim de 2026, conforme o calendário "
                    "operacional de 2027. Confira a convocação da sua "
                    "família antes de confiar só nesta data."
                )
            return Result(
                status="rev26",
                summary=(
                    f"Sua família está na Revisão Cadastral 2026 "
                    f"(Público {cohort.publico}). Veja os prazos abaixo — "
                    "cada um com a regra oficial de onde ele saiu."
                ),
                publico=cohort.publico,
                steps=steps,
                warnings=warnings,
            )
        # Beneficiary whose last update is after January/2025: not in REV26.
        ny, nm = add_months(last_year, last_month, 24)
        cy, cm = add_months(last_year, last_month, 18)
        return Result(
            status="not_called",
            summary=(
                "Pelo mês da última atualização, sua família NÃO entra "
                "na Revisão Cadastral 2026: a revisão chamou quem "
                "atualizou por último entre dezembro de 2023 (ou antes) "
                "e janeiro de 2025. Mesmo assim, o cadastro tem prazo "
                "geral de validade — veja abaixo."
            ),
            steps=[
                Step(
                    "Prazo geral: atualize de novo até",
                    month_label(ny, nm),
                    "O Cadastro Único deve ser atualizado pelo menos a "
                    "cada 24 meses, mesmo que nada tenha mudado na "
                    "família.",
                    SOURCE_24_MONTHS,
                ),
                Step(
                    "Convocação do Bolsa Família pode chegar a partir de",
                    month_label(cy, cm),
                    "Famílias beneficiárias podem ser convocadas para "
                    "atualizar entre 18 e 24 meses depois da última "
                    "atualização (Lei nº 15.077/2024).",
                    SOURCE_24_MONTHS,
                ),
            ],
            warnings=[
                "Atualize antes do prazo sempre que algo mudar na "
                "família: endereço, renda, quem mora na casa, nascimento "
                "ou morte de alguém.",
            ],
        )

    # Non-beneficiary families.
    if (last_year, last_month) <= (2023, 12):
        ey, em = _exclusion_month(last_year, last_month)
        (wy1, wm1), (wy2, wm2) = PUBLICO_16_WINDOW
        if (ey, em) < (wy1, wm1):
            ey, em = (wy1, wm1)
        if (ey, em) > (wy2, wm2):
            ey, em = (wy2, wm2)
        return Result(
            status="publico16",
            summary=(
                "Sua família está no Público 16 da Revisão Cadastral "
                "2026 (famílias sem Bolsa Família, BPC ou Tarifa Social, "
                "com última atualização até dezembro de 2023). Para este "
                "público NÃO existe bloqueio nem cancelamento de "
                "benefício — o risco é a exclusão do cadastro."
            ),
            publico=16,
            steps=[
                Step(
                    "Exclusão do Cadastro Único",
                    month_label(ey, em),
                    "A exclusão acontece no mês em que o cadastro "
                    "completa 48 meses sem atualização, dentro da janela "
                    "oficial de janeiro de 2027 a dezembro de 2027 do "
                    "Quadro 7. O mês exato depende da data da última "
                    "atualização da sua família.",
                    SOURCE_IN2 + "; " + SOURCE_48_MONTHS,
                ),
            ],
            warnings=[
                f"Vale como regularização qualquer atualização feita a "
                f"partir de {REGULARISATION_FROM}.",
                "Mesmo sem benefício hoje, ficar fora do Cadastro Único "
                "atrapalha o acesso futuro a programas sociais.",
            ],
        )

    ny, nm = add_months(last_year, last_month, 24)
    return Result(
        status="not_called",
        summary=(
            "Pelo mês da última atualização, sua família NÃO entra na "
            "Revisão Cadastral 2026. Vale o prazo geral de atualização "
            "do Cadastro Único."
        ),
        steps=[
            Step(
                "Prazo geral: atualize de novo até",
                month_label(ny, nm),
                "O Cadastro Único deve ser atualizado pelo menos a "
                "cada 24 meses, mesmo que nada tenha mudado na família.",
                SOURCE_24_MONTHS,
            ),
        ],
        warnings=[
            "Se a família passar a receber Bolsa Família, BPC ou Tarifa "
            "Social, ela pode ser chamada em uma próxima revisão.",
        ],
    )


def age_in_months(last_year: int, last_month: int,
                  ref_year: int, ref_month: int) -> int:
    """Months between the last update and a reference month."""
    return months_between(last_year, last_month, ref_year, ref_month)
