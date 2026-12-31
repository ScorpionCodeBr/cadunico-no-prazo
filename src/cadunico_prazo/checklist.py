"""CRAS document checklist generator, by family composition.

The mandatory documents come from Portaria MC nº 810/2022 as restated
in the official MDS sources (IN Conjunta nº 2/2026, Anexo I, item 10,
and the MDS FAQ, question 75). Items that are merely helpful — never
mandatory — are kept in a separate list and labelled as such, so the
checklist never invents a requirement.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .rules import SOURCE_DOCS

MEMBER_DOCS = (
    "Para CADA pessoa da família, pelo menos UM destes documentos: "
    "CPF (de preferência), Certidão de Nascimento, Certidão de "
    "Casamento, Carteira de Identidade (RG), Carteira de Trabalho ou "
    "Título de Eleitor. Para indígenas que só tenham esse documento, "
    "vale a Certidão Administrativa de Nascimento do Indígena (RANI)."
)


@dataclass
class Checklist:
    mandatory: list[str] = field(default_factory=list)
    helpful: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    source: str = SOURCE_DOCS


def build_checklist(children: int = 0, elderly: int = 0,
                    single_parent: bool = False,
                    single_person: bool = False,
                    legal_guardian: bool = False,
                    disability: bool = False,
                    informal_work: bool = False,
                    indigenous_or_quilombola: bool = False,
                    street_situation: bool = False) -> Checklist:
    """Build the checklist for a family composition.

    ``legal_guardian`` means the person going to CRAS is a Responsável
    Legal (guardian/curator) rather than the family head; ``disability``
    adds guidance for a represented person with a disability.
    """
    c = Checklist()
    exempt_docs = indigenous_or_quilombola or street_situation

    if legal_guardian:
        c.mandatory.append(
            "Responsável Legal: CPF e o documento que prova a guarda, a "
            "tutela ou a curatela da pessoa representada."
        )
        c.mandatory.append(
            "Da pessoa representada: CPF (de preferência) ou Título de "
            "Eleitor; documento de identificação com foto; comprovante "
            "de residência ou, se não tiver, declaração de residência "
            "assinada pelo Responsável Legal."
        )
        if disability:
            c.notes.append(
                "Se a pessoa representada recebe ou vai pedir o BPC, o "
                "cadastro dela precisa estar atualizado: o INSS pode "
                "notificar, bloquear e até suspender o BPC de cadastro "
                "desatualizado há mais de 24 meses (IN Conjunta "
                "nº 2/2026, Anexo I, item 5.4)."
            )
    else:
        if exempt_docs:
            c.mandatory.append(
                "Responsável Familiar de família indígena, quilombola "
                "ou em situação de rua: NÃO é obrigatório apresentar "
                "CPF/Título de Eleitor, documento com foto nem "
                "comprovante de residência — qualquer documento aceito "
                "pelo Cadastro Único pode ser apresentado."
            )
        else:
            c.mandatory.append(
                "Responsável Familiar: CPF (de preferência) ou Título "
                "de Eleitor."
            )
            c.mandatory.append(
                "Responsável Familiar: documento de identificação COM "
                "FOTO (RG, carteira de motorista ou carteira de "
                "trabalho, por exemplo)."
            )
            c.mandatory.append(
                "Comprovante de residência (conta de luz, água ou "
                "telefone, por exemplo) OU, se não tiver, uma declaração "
                "de residência assinada pelo próprio Responsável "
                "Familiar — o modelo é gratuito e está no site do MDS."
            )

    if single_person:
        c.mandatory.append(
            "Família de uma pessoa só (unipessoal): o documento oficial "
            "com foto será incluído no sistema e é preciso assinar o "
            "Termo de Responsabilidade (Instrução Normativa Conjunta "
            "nº 4/2023), salvo se a família for indígena, quilombola "
            "ou estiver em situação de rua."
        )
        c.notes.append(
            "Para famílias unipessoais que recebem Bolsa Família ou "
            "BPC e estão na Revisão 2026: até 30 de junho de 2027, a "
            "atualização pode ser feita no posto de atendimento, sem "
            "esperar entrevista em casa (Portaria MDS nº 1.199/2026; "
            "IN Conjunta nº 2/2026, Anexo I, itens 4.5 e 4.19, edição "
            "de agosto/2026). A entrevista em casa volta a ser "
            "obrigatória a partir de 1º de julho de 2027, com exceções "
            "(área de violência, local de difícil acesso, calamidade, "
            "família indígena ou quilombola, situação de rua, entre "
            "outras). Pergunte no CRAS como fica no seu caso."
        )
    else:
        c.mandatory.append(MEMBER_DOCS)

    if children > 0:
        plural = "crianças/adolescentes" if children > 1 else "criança/adolescente"
        artigo = "as" if children > 1 else "a"
        c.notes.append(
            f"Para {artigo} {children} {plural}: vale o documento de cada um "
            "da lista acima — na prática, a Certidão de Nascimento ou o "
            "CPF da criança/adolescente."
        )
        c.helpful.append(
            "Comprovante de matrícula escolar das crianças e jovens "
            "até 17 anos (NÃO é obrigatório, mas ajuda no atendimento)."
        )
    if elderly > 0:
        c.notes.append(
            "Para as pessoas idosas da família: vale o documento de "
            "cada uma da lista acima (CPF, RG, Certidão de Casamento "
            "ou Carteira de Trabalho, por exemplo)."
        )
        if disability:
            c.notes.append(
                "Pessoa idosa ou com deficiência que recebe BPC: "
                "manter o cadastro atualizado é o que evita a "
                "notificação e o bloqueio do benefício pelo INSS."
            )
    if single_parent:
        c.notes.append(
            "Família com um só adulto responsável pelas crianças: a "
            "lista oficial NÃO pede nenhum documento extra por isso. "
            "Leve os seus documentos e os das crianças, da lista acima."
        )
    if informal_work:
        c.helpful.append(
            "Trabalho informal: a lista oficial NÃO exige comprovante "
            "de renda. Se tiver Carteira de Trabalho (mesmo sem "
            "registro), ela serve como documento de identificação de "
            "membro da família."
        )
    c.helpful.append(
        "Comprovante de endereço, de preferência a conta de luz (ajuda "
        "também para a Tarifa Social de Energia Elétrica)."
    )
    c.notes.append(
        "A atualização é GRATUITA e feita com um entrevistador, no "
        "CRAS ou no posto do Cadastro Único da sua cidade. Ninguém "
        "pode cobrar taxa para agendar ou atualizar."
    )
    return c
