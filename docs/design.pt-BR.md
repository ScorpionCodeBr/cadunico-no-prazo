# CadÚnico no Prazo — Nota Técnica

## 1. O problema

O Cadastro Único é a porta de entrada do Bolsa Família, do BPC e da Tarifa Social de Energia Elétrica. Para manter a base confiável, o MDS realiza a **Ação de Qualificação Cadastral**. Na ação de 2026, segundo o próprio MDS, **11.294.149 famílias** foram incluídas nos processos de qualificação; no balanço de setembro de 2026, **45,2% das famílias chamadas na revisão ainda não haviam regularizado** o cadastro. Em 2025, 6,4 milhões de famílias passaram por processos de qualificação.

A família perde o benefício, na maioria das vezes, sem má-fé: ela não sabe **qual é o seu prazo** — porque o prazo depende do mês da última atualização e do grupo ("público") em que ela caiu — nem **quais documentos o CRAS vai pedir**. A informação oficial existe, mas está espalhada por uma instrução normativa de dezenas de páginas, quadros e perguntas frequentes.

## 2. O que esta ferramenta faz

O **CadÚnico no Prazo** é um programa gratuito, de código aberto e **100% offline** que transforma as regras públicas oficiais em três respostas simples:

1. **Calculadora de prazos** — a família informa o mês/ano da última atualização e se recebe benefício; o programa diz em qual público da Revisão Cadastral 2026 ela está e mostra as datas para evitar **bloqueio**, **cancelamento** e **exclusão**, cada data acompanhada da regra e da fonte oficial de onde saiu.
2. **Lista de documentos do CRAS** — gerada conforme a composição da família (crianças, idosos, um só adulto, pessoa com deficiência, responsável legal, trabalho informal, família de uma pessoa só), separando o que é **obrigatório** do que apenas **ajuda**.
3. **Explicador em linguagem simples** — a diferença entre averiguação, revisão, bloqueio, suspensão e cancelamento.

## 3. As regras, verificadas nas fontes oficiais

Regras verificadas em **31/12/2026** nas fontes oficiais do MDS (gov.br):

- **Atualização a cada 24 meses** — o Cadastro Único deve ser atualizado pelo menos a cada 24 meses, mesmo sem mudança na família (Decreto nº 11.016/2022; Portaria MC nº 810/2022). Beneficiários podem ser convocados entre 18 e 24 meses (Lei nº 15.077/2024).
- **Revisão Cadastral 2026 (REV26)** — famílias beneficiárias (Bolsa Família, BPC ou Tarifa Social) foram divididas em públicos pelo mês da última atualização: Público 1 = até novembro/2023; Público 2 = dezembro/2023; Públicos 3 a 15 = janeiro/2024 a janeiro/2025, um por mês. As datas-limite de bloqueio e cancelamento de cada público estão no **Quadro 7 do Anexo I da Instrução Normativa Conjunta SAGICAD/SENARC/SNAS/SNBA/MDS nº 2, de 30/01/2026 (edição de agosto/2026)** — a edição de maio/2026 prorrogou os prazos da Revisão, e a de agosto/2026 é a que vale. Famílias **sem** benefício e sem atualizar desde dezembro/2023 formam o Público 16: para elas não há bloqueio nem cancelamento, apenas exclusão.
- **Exclusão aos 48 meses** — sem atualização, o cadastro é excluído no mês em que completa 48 meses desatualizado (Portaria MC nº 810/2022, art. 27). Para o Público 1, o quadro oficial apresenta um **intervalo** (março/2027 a novembro/2027), porque esse público reúne muitos meses diferentes — a ferramenta mostra o intervalo e o mês dos 48 meses da família, nunca um dia inventado.
- **Regularização** — conta como regularizada a atualização feita a partir de **12/01/2026** (IN Conjunta nº 2/2026, Anexo I, item 4.2).
- **Documentos obrigatórios** — Responsável Familiar: CPF (de preferência) ou Título de Eleitor, documento de identificação com foto e comprovante de residência (ou declaração de residência assinada). Demais pessoas da família: pelo menos um documento de uma lista oficial (CPF, certidões, RG, Carteira de Trabalho, Título de Eleitor, RANI para indígenas). Responsável Legal: CPF e prova da guarda/tutela/curatela, mais os documentos da pessoa representada. Famílias de uma pessoa só: inclusão do documento com foto no sistema e Termo de Responsabilidade (IN Conjunta nº 4/2023), com exceções para famílias indígenas, quilombolas e em situação de rua (Portaria MC nº 810/2022; IN Conjunta nº 2/2026, Anexo I, item 10; Perguntas Frequentes do MDS, pergunta 75).
- **BPC** — cadastro desatualizado há mais de 24 meses pode gerar notificação do INSS, bloqueio (por até dois pagamentos), suspensão e, 30 dias depois, cessação do benefício (IN Conjunta nº 2/2026, Anexo I, item 5.4).

### O que a ferramenta se recusa a inventar

- **Averiguação Cadastral 2026 (AVE26):** desde a edição de maio/2026, a Averiguação tem um público único (famílias sem benefício, escolhidas por sinais de divergência — composição familiar ou renda CNIS), e não pelo mês da última atualização. Não existe tabela oficial que ligue o mês da última atualização a um prazo da Averiguação. O único prazo do quadro oficial da Averiguação (Quadro 6) é a data para evitar a exclusão, 12/08/2027, válida para quem foi de fato chamado para esse público. Por isso, para quem foi chamado pela Averiguação, a ferramenta **não calcula data exata**: ela explica o porquê e orienta a família a seguir o prazo da sua convocação.
- **Datas marcadas com "\*\*" no quadro oficial** (na edição de agosto/2026: o cancelamento dos Públicos 7 a 9 e os prazos de 2027 dos Públicos 10 a 15) podem mudar conforme o calendário operacional de 2027. A ferramenta mostra a data oficial **e** esse aviso, junto.
- Municípios em situação de emergência ou calamidade reconhecida podem ter prazos prorrogados pela gestão do programa — a ferramenta não conhece o município da família e diz isso.

## 4. Os cinco conceitos, em linguagem simples

- **Averiguação cadastral** — uma conferência: o governo cruza o cadastro com outras bases e chama a família se houver diferença (quem mora na casa, renda).
- **Revisão cadastral** — a chamada de quem está há mais de 24 meses sem atualizar.
- **Bloqueio** — o pagamento fica retido, mas o benefício continua existindo; no processo de qualificação, dura até três meses, e a regularização libera os valores conforme a regra do programa.
- **Suspensão** — nas regras do BPC, depois da notificação e do bloqueio sem atualização, o pagamento deixa de ser enviado; a pessoa tem 30 dias para atualizar antes da cessação.
- **Cancelamento** — o benefício termina; a volta depende de reversão pela gestão municipal ou de nova análise. Sem atualizar por 48 meses, o cadastro é **excluído**.

## 5. Limites honestos

- A ferramenta **não acessa** o Cadastro Único, **não vê** dados de nenhuma família e **não atualiza** cadastro. Ela trabalha só com as regras públicas e com o que a própria família digita, no seu aparelho, sem internet.
- Ela **não substitui** a convocação oficial (que pode trazer a data exata da família), o aplicativo Cadastro Único, o Disque 121 nem o atendimento no CRAS.
- As regras são as verificadas na data indicada no programa ("regras em"). Se o MDS publicar nova edição da instrução normativa, os quadros precisam ser atualizados — o código guarda cada data junto da sua fonte justamente para essa conferência ser possível. O procedimento repetível dessa reverificação e atualização está documentado em `docs/update-protocol.pt-BR.md`.

## 6. Arquitetura

Python puro, somente biblioteca padrão, sem rede: `rules.py` guarda os quadros oficiais com as fontes; `calculator.py` transforma mês/ano + situação da família na linha do tempo de prazos; `checklist.py` monta a lista de documentos por composição familiar; `explainer.py` traz os conceitos em linguagem simples; `cli.py` é a interface de linha de comando. Testes automatizados cobrem os meses de fronteira de cada público, anos bissextos, as composições da lista de documentos e os casos em que nenhuma data pode ser calculada.
