"""Command-line interface for CadÚnico no Prazo (100% offline)."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .calculator import calculate
from .checklist import build_checklist
from .explainer import CONCEPTS, explain, explain_all
from .rules import RULES_AS_OF


def _print_result(result) -> None:
    print(result.summary)
    if result.publico:
        print(f"Público: {result.publico}")
    for step in result.steps:
        print(f"\n- {step.title}: {step.when}")
        print(f"  Regra: {step.rule}")
        print(f"  Fonte: {step.source}")
    for warning in result.warnings:
        print(f"\nATENÇÃO: {warning}")
    print(f"\nRegras consultadas em: {result.rules_as_of}. "
          "Este programa não acessa o seu cadastro e não substitui a "
          "convocação oficial nem o atendimento no CRAS.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="cadunico-no-prazo",
        description="Calculadora de prazos e lista de documentos do "
                    "Cadastro Único — 100% offline, só com regras "
                    "públicas oficiais (regras em " + RULES_AS_OF + ").",
    )
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_prazo = sub.add_parser(
        "prazo", help="calcula os prazos da família na qualificação 2026")
    p_prazo.add_argument("--ultima-atualizacao", required=True,
                         help="mês/ano da última atualização, ex.: 01/2024")
    p_prazo.add_argument("--beneficiario", action="store_true",
                         help="a família recebe Bolsa Família, BPC ou "
                              "Tarifa Social")
    p_prazo.add_argument("--processo", default="revisao",
                         choices=["revisao", "averiguacao", "desconhecido"],
                         help="processo da convocação (padrão: revisao)")
    p_prazo.add_argument("--json", action="store_true",
                         help="imprime o resultado em JSON")

    p_docs = sub.add_parser(
        "documentos", help="monta a lista de documentos para levar ao CRAS")
    p_docs.add_argument("--criancas", type=int, default=0)
    p_docs.add_argument("--idosos", type=int, default=0)
    p_docs.add_argument("--so-um-adulto", action="store_true",
                        help="um só adulto responsável pelas crianças")
    p_docs.add_argument("--mora-sozinho", action="store_true",
                        help="família de uma pessoa só (unipessoal)")
    p_docs.add_argument("--responsavel-legal", action="store_true",
                        help="quem vai ao CRAS é guardião/curador")
    p_docs.add_argument("--deficiencia", action="store_true",
                        help="há pessoa com deficiência ou BPC na família")
    p_docs.add_argument("--trabalho-informal", action="store_true")
    p_docs.add_argument("--indigena-quilombola", action="store_true")
    p_docs.add_argument("--situacao-de-rua", action="store_true")

    p_exp = sub.add_parser(
        "explicar", help="explica um conceito em linguagem simples")
    p_exp.add_argument("conceito", nargs="?", default=None,
                       help="averiguacao, revisao, bloqueio, suspensao "
                            "ou cancelamento (sem argumento: todos)")

    args = parser.parse_args(argv)

    if args.cmd == "prazo":
        try:
            mm, yyyy = args.ultima_atualizacao.split("/")
            month, year = int(mm), int(yyyy)
        except Exception:
            print("Use o formato MM/AAAA, por exemplo 01/2024.",
                  file=sys.stderr)
            return 2
        try:
            result = calculate(year, month, args.beneficiario,
                               args.processo)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps({
                "status": result.status,
                "publico": result.publico,
                "resumo": result.summary,
                "prazos": [
                    {"etapa": s.title, "quando": s.when,
                     "regra": s.rule, "fonte": s.source}
                    for s in result.steps
                ],
                "atencao": result.warnings,
                "regras_em": result.rules_as_of,
            }, ensure_ascii=False, indent=2))
        else:
            _print_result(result)
        return 0

    if args.cmd == "documentos":
        c = build_checklist(
            children=args.criancas, elderly=args.idosos,
            single_parent=args.so_um_adulto,
            single_person=args.mora_sozinho,
            legal_guardian=args.responsavel_legal,
            disability=args.deficiencia,
            informal_work=args.trabalho_informal,
            indigenous_or_quilombola=args.indigena_quilombola,
            street_situation=args.situacao_de_rua,
        )
        print("DOCUMENTOS OBRIGATÓRIOS:")
        for item in c.mandatory:
            print(f"- {item}")
        if c.helpful:
            print("\nNÃO É OBRIGATÓRIO, MAS AJUDA:")
            for item in c.helpful:
                print(f"- {item}")
        if c.notes:
            print("\nOBSERVAÇÕES:")
            for item in c.notes:
                print(f"- {item}")
        print(f"\nFonte: {c.source}")
        return 0

    if args.cmd == "explicar":
        if args.conceito is None:
            print(explain_all())
        else:
            try:
                print(explain(args.conceito))
            except ValueError as exc:
                print(str(exc), file=sys.stderr)
                return 2
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
