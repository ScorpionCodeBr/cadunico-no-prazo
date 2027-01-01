# CadÚnico no Prazo

**Seu prazo do Cadastro Único, em linguagem simples — sem internet, sem cadastro, sem achismo.**

Na Ação de Qualificação Cadastral de 2026, o MDS chamou **11.294.149 famílias** para atualizar o Cadastro Único — e, no balanço de setembro de 2026, **45,2% ainda não tinham regularizado**. Muita gente perde o Bolsa Família não por fraude, mas por não saber **qual é o seu prazo** (ele depende do mês da última atualização e do "público" da família na Revisão Cadastral) nem **quais documentos o CRAS vai pedir**.

O **CadÚnico no Prazo** transforma as regras públicas oficiais em respostas diretas, no seu aparelho, **100% offline**:

- **Calculadora de prazos** — informe o mês/ano da última atualização e se a família recebe Bolsa Família, BPC ou Tarifa Social. O programa mostra as datas para evitar **bloqueio**, **cancelamento** e **exclusão** — cada data com a regra e a fonte oficial de onde saiu.
- **Lista de documentos** — o que levar ao CRAS conforme a sua família (crianças, idosos, um só adulto, pessoa com deficiência, responsável legal, trabalho informal, família de uma pessoa só), separando **obrigatório** de **ajuda**.
- **Explicador simples** — averiguação, revisão, bloqueio, suspensão e cancelamento, sem juridiquês.

## Honestidade primeiro

- As datas vêm do **Quadro 7 do Anexo I da Instrução Normativa Conjunta MDS nº 2/2026 (edição de agosto/2026)** e das Perguntas Frequentes oficiais do MDS (gov.br), verificadas em **31/12/2026**. Cada prazo aparece com a sua fonte.
- Onde a regra oficial é um **intervalo** (exclusão do Público 1) ou **pode mudar** (datas de 2027 marcadas com "**" no quadro oficial), o programa mostra exatamente isso — **nenhuma data é inventada**.
- Para a **Averiguação Cadastral**, não existe tabela oficial por mês de atualização: o programa **se recusa** a calcular uma data exata e explica o porquê.
- O programa **não acessa o seu cadastro**, não vê dados de ninguém e **não atualiza** nada. Ele não substitui a convocação oficial, o aplicativo Cadastro Único, o Disque 121 nem o CRAS.

## Como usar

**No navegador (sem instalar nada, sem servidor):** abra o site do projeto — a calculadora e a lista de documentos do CRAS rodam inteiras no seu aparelho, a partir da mesma tabela de regras verificada da versão de linha de comando.

```bash
# Qual é o meu prazo? (família beneficiária, última atualização em jan/2024)
python -m cadunico_prazo prazo --ultima-atualizacao 01/2024 --beneficiario

# O que levo ao CRAS? (2 crianças, 1 idoso, trabalho informal)
python -m cadunico_prazo documentos --criancas 2 --idosos 1 --trabalho-informal

# O que significa "bloqueio"? (sem argumento: explica os cinco conceitos)
python -m cadunico_prazo explicar bloqueio
```

Requer Python 3.10+. Somente biblioteca padrão: nada para instalar, nada de rede.

## Nota de implementação aberta

As ideias, a arquitetura e os métodos aqui publicados são abertos: **qualquer país, governo, órgão público ou regulador, instituição ou empresa pode aplicá-los e implementá-los — no todo ou em parte, no que couber à sua competência e ao seu ordenamento jurídico — adaptando-os à sua realidade, sem necessidade de autorização.**

## Licença

Código aberto sob **AGPLv3**. As regras e os textos oficiais citados pertencem aos seus órgãos emissores (MDS/Governo Federal).

---

*Leia em [English](README.md) ou [Español](README.es.md). Nota técnica completa: [docs/design.pt-BR.md](docs/design.pt-BR.md). Protocolo de atualização das tabelas: [docs/update-protocol.pt-BR.md](docs/update-protocol.pt-BR.md).*
