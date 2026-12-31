"""Plain-language explanations of the five key CadÚnico concepts.

The definitions follow the official MDS sources for the 2026
qualification action (IN Conjunta nº 2/2026, Anexo I, and the MDS FAQ).
"""

from __future__ import annotations

CONCEPTS: dict[str, str] = {
    "averiguacao": (
        "AVERIGUAÇÃO CADASTRAL — É uma conferência. O governo cruza o "
        "que está no seu cadastro com outras bases de dados oficiais. "
        "Se aparece uma diferença — por exemplo, quem mora na casa ou "
        "a renda da família — a família é chamada para corrigir o "
        "cadastro. Na Averiguação de 2026, há um público único de "
        "famílias sem benefício, escolhidas por sinais de divergência "
        "no cadastro — e não pelo mês da última atualização; o prazo "
        "de cada família é o da sua convocação."
    ),
    "revisao": (
        "REVISÃO CADASTRAL — É a chamada de quem está com o cadastro "
        "velho: mais de 24 meses sem atualizar. Na Revisão de 2026, "
        "cada família entrou em um grupo (chamado de 'público') "
        "conforme o mês da última atualização, e cada público tem suas "
        "datas para evitar bloqueio, cancelamento e exclusão."
    ),
    "bloqueio": (
        "BLOQUEIO — O pagamento do Bolsa Família fica RETIDO, mas o "
        "benefício continua existindo. No processo de qualificação, o "
        "bloqueio dura até três meses: se a família atualizar o "
        "cadastro nesse período, o pagamento é liberado, inclusive os "
        "valores retidos, conforme a regra do programa; sem "
        "regularização, o benefício é cancelado (IN Conjunta "
        "nº 2/2026, Anexo I, item 5.2.1). Bloqueio NÃO é o fim do "
        "benefício."
    ),
    "suspensao": (
        "SUSPENSÃO — É um passo além do bloqueio, previsto nas regras "
        "do BPC: se, depois da notificação e do bloqueio, a pessoa não "
        "atualizar o cadastro, o pagamento do BPC deixa de ser "
        "enviado. Depois da suspensão, a pessoa tem 30 dias para "
        "atualizar o cadastro; se não atualizar, o benefício é cessado "
        "(IN Conjunta nº 2/2026, Anexo I, item 5.4)."
    ),
    "cancelamento": (
        "CANCELAMENTO — O benefício TERMINA. Na Revisão Cadastral, "
        "quem não atualiza até a data-limite de cancelamento perde o "
        "Bolsa Família e a Tarifa Social. Diferente do bloqueio, não "
        "basta esperar: depois de atualizar o cadastro, a volta "
        "depende de reversão do cancelamento pela gestão municipal ou "
        "de nova análise do programa. E, sem atualizar por 48 meses, "
        "o cadastro é EXCLUÍDO do Cadastro Único."
    ),
}


def explain(concept: str) -> str:
    key = concept.strip().lower()
    key = (key.replace("ç", "c").replace("ã", "a").replace("á", "a")
              .replace("é", "e").replace("í", "i").replace("ó", "o")
              .replace("ú", "u").replace(" ", ""))
    aliases = {
        "averiguacao": "averiguacao", "averiguacaocadastral": "averiguacao",
        "revisao": "revisao", "revisaocadastral": "revisao",
        "bloqueio": "bloqueio", "suspensao": "suspensao",
        "cancelamento": "cancelamento",
    }
    if key not in aliases:
        raise ValueError(
            "conceito desconhecido; use: averiguacao, revisao, "
            "bloqueio, suspensao ou cancelamento"
        )
    return CONCEPTS[aliases[key]]


def explain_all() -> str:
    return "\n\n".join(CONCEPTS[k] for k in
                       ("averiguacao", "revisao", "bloqueio",
                        "suspensao", "cancelamento"))
