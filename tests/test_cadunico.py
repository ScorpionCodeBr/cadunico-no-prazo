"""Tests for CadÚnico no Prazo.

The REV26 deadline expectations are the official Quadro 7 of IN
Conjunta nº 2/2026 (Anexo I, August/2026 edition) on gov.br/MDS.
"""

from datetime import date

import pytest

from cadunico_prazo.calculator import calculate
from cadunico_prazo.checklist import build_checklist
from cadunico_prazo.cli import main
from cadunico_prazo.dates_util import add_months, add_months_to_date
from cadunico_prazo.explainer import explain, explain_all
from cadunico_prazo.rules import REV26_COHORTS

# ---------- month arithmetic, leap years ----------

def test_add_months_year_boundary():
    assert add_months(2023, 12, 1) == (2024, 1)
    assert add_months(2024, 1, 24) == (2026, 1)
    assert add_months(2024, 2, 48) == (2028, 2)


def test_add_months_to_date_leap_year_clamping():
    # 2024 is a leap year: 31 Jan + 1 month -> 29 Feb.
    assert add_months_to_date(date(2024, 1, 31), 1) == date(2024, 2, 29)
    # 2023 is not: -> 28 Feb.
    assert add_months_to_date(date(2023, 1, 31), 1) == date(2023, 2, 28)
    # 29 Feb 2024 + 48 months lands on 29 Feb 2028 (also leap).
    assert add_months_to_date(date(2024, 2, 29), 48) == date(2028, 2, 29)
    # 29 Feb 2024 + 12 months clamps to 28 Feb 2025.
    assert add_months_to_date(date(2024, 2, 29), 12) == date(2025, 2, 28)


# ---------- cohort boundaries ----------

def test_publico1_boundary_november_2023():
    r = calculate(2023, 11, beneficiary=True)
    assert r.status == "rev26" and r.publico == 1
    assert r.steps[0].when == "09/07/2026"
    assert r.steps[1].when == "08/10/2026"


def test_publico1_much_older_update_same_cohort():
    r = calculate(2022, 3, beneficiary=True)
    assert r.publico == 1


def test_publico2_december_2023():
    r = calculate(2023, 12, beneficiary=True)
    assert r.publico == 2
    assert r.steps[0].when == "06/08/2026"
    assert r.steps[1].when == "12/11/2026"


@pytest.mark.parametrize("year,month,publico", [
    (2024, 1, 3), (2024, 2, 4), (2024, 6, 8), (2024, 7, 9),
    (2024, 12, 14), (2025, 1, 15),
])
def test_monthly_cohorts(year, month, publico):
    r = calculate(year, month, beneficiary=True)
    assert r.status == "rev26" and r.publico == publico


def test_last_cohort_january_2025_deadlines():
    r = calculate(2025, 1, beneficiary=True)
    assert r.publico == 15
    assert r.steps[0].when == "10/06/2027"
    assert r.steps[1].when == "09/09/2027"
    # Official "**" flag: 2027 dates may change.
    assert any("**" in w for w in r.warnings)


def test_february_2025_beneficiary_not_called():
    r = calculate(2025, 2, beneficiary=True)
    assert r.status == "not_called"
    # General rule: update again within 24 months -> February/2027.
    assert "fevereiro de 2027" in r.steps[0].when


def test_cohort_table_matches_official_quadro7_august():
    by_month = {c.month: c for c in REV26_COHORTS if c.month}
    assert by_month[(2024, 7)].block_deadline == "10/12/2026"
    assert by_month[(2024, 7)].cancel_deadline == "11/03/2027"
    assert by_month[(2024, 9)].block_deadline == "11/02/2027"
    assert by_month[(2024, 10)].cancel_deadline == "10/06/2027"
    # August edition: Público 7's block date has no "**", its cancel
    # date does; Público 6 has no "**" at all.
    assert by_month[(2024, 5)].block_may_change is False
    assert by_month[(2024, 5)].cancel_may_change is True
    assert by_month[(2024, 4)].may_change is False


def test_every_step_carries_rule_and_source():
    r = calculate(2024, 4, beneficiary=True)
    for step in r.steps:
        assert step.rule and ("gov.br" in step.source or "MDS" in step.source)


def test_exclusion_is_48_month_month():
    r = calculate(2024, 1, beneficiary=True)
    assert r.steps[2].when == "janeiro de 2028"
    r2 = calculate(2023, 12, beneficiary=True)
    assert r2.steps[2].when == "dezembro de 2027"


def test_publico1_exclusion_window_floor():
    # A family last updated in 2022 completes 48 months before the
    # official exclusion window opens (March/2027 in the August
    # edition of Quadro 7).
    r = calculate(2022, 6, beneficiary=True)
    assert r.steps[2].when == "março de 2027"


# ---------- non-beneficiaries: Público 16 ----------

def test_publico16_no_block_no_cancel():
    r = calculate(2023, 12, beneficiary=False)
    assert r.status == "publico16" and r.publico == 16
    assert len(r.steps) == 1
    assert r.steps[0].when == "dezembro de 2027"


def test_publico16_window_clamp():
    r = calculate(2022, 1, beneficiary=False)
    # 48 months would be Jan/2026, before the official window opens.
    assert r.steps[0].when == "janeiro de 2027"


def test_non_beneficiary_recent_not_called():
    r = calculate(2024, 6, beneficiary=False)
    assert r.status == "not_called"


# ---------- no invented dates ----------

def test_averiguacao_refuses_precise_date():
    r = calculate(2024, 3, beneficiary=True, process="averiguacao")
    assert r.status == "unknown_cohort"
    assert r.steps == []
    assert "Não é possível calcular uma data exata" in r.summary
    # The August edition defines a single AVE26 público; its only
    # official date (exclusion, Quadro 6) appears as conditional
    # guidance, never as a computed step.
    assert any("12/08/2027" in w for w in r.warnings)


def test_invalid_month_rejected():
    with pytest.raises(ValueError):
        calculate(2024, 13, beneficiary=True)


# ---------- checklist composition ----------

def test_checklist_base_family():
    c = build_checklist()
    text = " ".join(c.mandatory)
    assert "CPF" in text and "FOTO" in text
    assert "declaração de residência" in text
    assert any("Certidão de Nascimento" in m for m in c.mandatory)


def test_checklist_children_notes_and_school_helpful():
    c = build_checklist(children=2)
    assert any("matrícula escolar" in h for h in c.helpful)
    assert any("NÃO é obrigatório" in h for h in c.helpful)
    assert any("crianças" in n or "criança" in n for n in c.notes)


def test_checklist_single_person_termo():
    c = build_checklist(single_person=True)
    assert any("Termo de Responsabilidade" in m for m in c.mandatory)
    assert any("entrevista em casa" in n for n in c.notes)


def test_checklist_legal_guardian_and_disability():
    c = build_checklist(legal_guardian=True, disability=True)
    text = " ".join(c.mandatory)
    assert "guarda" in text and "curatela" in text
    assert any("BPC" in n for n in c.notes)


def test_checklist_single_parent_no_extra_mandatory():
    base = build_checklist(children=1)
    single = build_checklist(children=1, single_parent=True)
    assert len(single.mandatory) == len(base.mandatory)
    assert any("NÃO pede nenhum documento extra" in n for n in single.notes)


def test_checklist_informal_work_no_income_proof_required():
    c = build_checklist(informal_work=True)
    assert any("NÃO exige comprovante" in h and "renda" in h
               for h in c.helpful)
    # Nothing about income proof may appear as mandatory.
    assert all("renda" not in m for m in c.mandatory)


def test_checklist_indigenous_exemptions():
    c = build_checklist(indigenous_or_quilombola=True)
    assert any("NÃO é obrigatório" in m for m in c.mandatory)


def test_checklist_elderly_bpc_note():
    c = build_checklist(elderly=1, disability=True)
    assert any("idosas" in n for n in c.notes)


# ---------- explainer ----------

def test_explainer_five_concepts():
    for key in ("averiguacao", "revisao", "bloqueio", "suspensao",
                "cancelamento"):
        assert len(explain(key)) > 100
    assert "EXCLUÍDO" in explain_all()


def test_explainer_unknown_concept():
    with pytest.raises(ValueError):
        explain("aposentadoria")


# ---------- CLI ----------

def test_cli_prazo(capsys):
    assert main(["prazo", "--ultima-atualizacao", "01/2024",
                 "--beneficiario"]) == 0
    out = capsys.readouterr().out
    assert "Público 3" in out and "10/09/2026" in out


def test_cli_prazo_json(capsys):
    assert main(["prazo", "--ultima-atualizacao", "12/2023",
                 "--beneficiario", "--json"]) == 0
    out = capsys.readouterr().out
    assert '"publico": 2' in out


def test_cli_documentos(capsys):
    assert main(["documentos", "--criancas", "2"]) == 0
    out = capsys.readouterr().out
    assert "DOCUMENTOS OBRIGATÓRIOS" in out


def test_cli_bad_date_format():
    assert main(["prazo", "--ultima-atualizacao", "2024-01"]) == 2
