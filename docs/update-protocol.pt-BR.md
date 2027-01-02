# Protocolo de atualização das tabelas de regras

Procedimento repetível para reverificar e atualizar as tabelas de
prazos quando o MDS publicar uma nova edição da Instrução Normativa
Conjunta nº 2/2026 (ou de uma instrução sucessora). Quem executar este
protocolo não precisa conhecer o projeto: basta seguir os passos na
ordem. Tempo esperado: menos de uma hora quando nada muda; um dia de
trabalho cuidadoso quando a tabela muda.

## Regras que nunca mudam neste processo

- **Nunca invente uma data.** Se a nova edição não define um público
  por mês de atualização (como a Averiguação Cadastral — AVE26), a
  calculadora continua devolvendo "desconhecido", com a explicação —
  nunca uma data calculada a partir de outro quadro.
- **Cada data carrega a sua regra e a sua fonte oficial.** Nenhuma
  data entra na tabela sem o quadro/item de onde foi copiada.
- **Intervalo continua intervalo.** Se a fonte oficial traz um
  intervalo (ex.: exclusão do Público 1) ou uma marca de "pode mudar"
  (`**`), a tabela guarda intervalo e marca **por data** — nunca um
  dia único inventado nem uma marca genérica.
- **Documentos obrigatórios e úteis ficam sempre separados**, nas
  três línguas.
- **Fonte única:** `src/cadunico_prazo/rules.py` é a única cópia da
  tabela. O site e a calculadora no navegador são **gerados** a partir
  dela por `tools/build_site.py` — nunca edite a tabela à mão em
  HTML ou JavaScript.

## Passo 1 — Verificar a fonte oficial

1. Abra a página oficial de legislação do MDS (gov.br), seção de
   instruções normativas da Ação de Qualificação Cadastral, e baixe o
   PDF do Anexo I da instrução vigente.
2. Anote, da primeira página do PDF: número e data da instrução,
   **edição** (mês/ano) e quantas edições já houve (o texto de
   introdução de cada edição resume o que as anteriores mudaram).
3. Confira também a página de Perguntas Frequentes da Ação de
   Qualificação Cadastral de 2026 no gov.br (data de atualização no
   rodapé da página) e eventuais informes do Cadastro Único que citem
   a instrução.
4. Registre a verificação — data, edição encontrada e endereço
   oficial — no topo do trabalho, antes de tocar em qualquer arquivo.

**Se a edição for a mesma já codificada** (compare com o cabeçalho de
`rules.py` e com `SOURCE_IN2`): nenhuma regra mudou. Anote a
verificação no `CHANGELOG.md` (três línguas) e **pare aqui** — o
carimbo `RULES_AS_OF` **não** muda, porque ele marca a data das
regras em vigor, não a da última olhada.

## Passo 2 — Comparar, quadro a quadro

Com o PDF novo aberto, compare com `rules.py`, item a item:

- organização dos públicos (quem entra em cada público e por qual
  mês de atualização);
- quadro de prazos da Revisão (bloqueio, cancelamento, exclusão) —
  data por data, público por público, **incluindo as marcas `**`
  separadas para bloqueio e cancelamento**;
- quadro de prazos da Averiguação (públicos definidos ou não; datas
  que existirem, e para quem valem);
- data a partir da qual uma atualização conta como regularização;
- regras citadas fora dos quadros e usadas pela ferramenta (ex.:
  duração do bloqueio, regra dos 24 meses, exclusão aos 48 meses,
  documentos do item de orientações gerais, flexibilidades com data
  de fim);
- perguntas frequentes citadas em `rules.py` (`SOURCE_FAQ`,
  `SOURCE_DOCS`) — número e texto de cada pergunta usada.

Anote cada diferença como "antes → depois", com o quadro/item da
fonte nova. Diferença que não estiver nessa lista não entra no código.

## Passo 3 — Atualizar a fonte única

1. Edite **somente** `src/cadunico_prazo/rules.py`: datas, marcas
   `**` por data, intervalos de exclusão, textos de fonte
   (`SOURCE_*`) e o cabeçalho do módulo (edição, quadros, notas de
   honestidade).
2. Atualize `RULES_AS_OF` para a data desta reverificação — o carimbo
   muda **sempre** que qualquer regra muda.
3. Se um público novo surgir ou um público mudar de definição, ajuste
   `calculator.py`/`checklist.py` apenas onde a lista de diferenças do
   Passo 2 mandar — e preserve o comportamento de não inventar data
   para públicos sem tabela por mês.
4. Atualize os textos que citam datas ou quadros: `docs/design.md`,
   `docs/design.pt-BR.md`, `docs/design.es.md`, os três `README.*` e
   os exemplos em `examples/` — sempre nos três idiomas.

## Passo 4 — Testar

1. Rode primeiro os testes dirigidos ao que mudou:
   `python -m pytest tests/ -k <trecho>` (e atualize os testes que
   codificam datas antigas, citando a edição nova no comentário).
2. Depois rode a suíte completa **uma vez**:
   `python -m pytest tests/`.
3. A paridade JavaScript↔Python da calculadora do site
   (`tests/test_web_calculator.py`) precisa passar sem exceção: ela
   garante que o navegador usa a mesma tabela do `rules.py`.

## Passo 5 — Reconstruir o site e conferir

1. `python tools/build_site.py`
2. Confira no diff que as quatro páginas mudaram juntas quando a
   tabela muda: `index.html`, `pt/index.html`, `en/index.html`,
   `es/index.html` — e que o carimbo "regras em" exibido é o novo
   `RULES_AS_OF`.

## Passo 6 — Registrar e publicar

1. Entrada no `CHANGELOG.md`, nas três línguas, com: edição antiga →
   edição nova, exemplos de datas que mudaram (antes → depois), o que
   **não** mudou e o novo carimbo de regras.
2. Varredura de dados pessoais antes do commit: nome do mantenedor
   (todas as variantes) e qualquer dado pessoal — resultado precisa
   ser **zero**. Sem autoria pessoal em commits ou arquivos.
3. Commit, push e, com o site no ar, conferir HTTP 200 em `/`,
   `/pt/`, `/en/` e `/es/`.
4. Se a atualização fechar um marco do `docs/ROADMAP.md`, atualize a
   tabela e o percentual no mesmo commit.

## Registro de verificações

| Data | Edição encontrada | Resultado |
|---|---|---|
| 2026-12-31 | Agosto/2026 (4ª edição) | Tabela atualizada da edição de março/2026 para a de agosto/2026 (Quadro 7) |
| 2027-01-01 | Agosto/2026 (4ª edição) | Sem mudança; carimbo mantido em 2026-12-31 |
| 2027-01-01 | Agosto/2026 (4ª edição) | Sem mudança; protocolo E4 documentado neste arquivo |
| 2027-01-01 | Agosto/2026 (4ª edição) | Sem mudança; carimbo mantido em 2026-12-31 |
| 2027-01-02 | Agosto/2026 (4ª edição) | Sem mudança; carimbo mantido em 2026-12-31 |
