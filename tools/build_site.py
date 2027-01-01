#!/usr/bin/env python3
"""Build the trilingual GitHub Pages site from the Markdown sources.

Reads docs/design.<lang>.md + MANIFESTO.<lang>.md and writes
pt/index.html, en/index.html, es/index.html with a shared stylesheet.
Minimal, dependency-free Markdown converter (headings, paragraphs, lists,
tables, code blocks, blockquotes, bold/italic/links) — sufficient for the
controlled sources in this repository.
"""

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from cadunico_prazo.rules import (  # noqa: E402
    AVE26_EXCLUSION_DEADLINE,
    AVE26_REGULARISATION_FROM,
    PUBLICO_16_WINDOW,
    REGULARISATION_FROM,
    REV26_COHORTS,
    RULES_AS_OF,
    SOURCE_24_MONTHS,
    SOURCE_48_MONTHS,
    SOURCE_DOCS,
    SOURCE_IN2,
)


def calculator_data():
    """Rule data for the in-browser calculator, generated from the
    same rules.py table the Python CLI uses — never a second copy."""
    return {
        "rulesAsOf": RULES_AS_OF,
        "regularisationFrom": REGULARISATION_FROM,
        "aveExclusion": AVE26_EXCLUSION_DEADLINE,
        "aveFrom": AVE26_REGULARISATION_FROM,
        "publico16Window": [list(PUBLICO_16_WINDOW[0]), list(PUBLICO_16_WINDOW[1])],
        "sourceIn2": SOURCE_IN2,
        "source24": SOURCE_24_MONTHS,
        "source48": SOURCE_48_MONTHS,
        "sourceDocs": SOURCE_DOCS,
        "cohorts": [
            {
                "publico": c.publico,
                "month": list(c.month) if c.month else None,
                "block": c.block_deadline,
                "cancel": c.cancel_deadline,
                "blockMayChange": c.block_may_change,
                "cancelMayChange": c.cancel_may_change,
                "exclusionNote": c.exclusion_note,
            }
            for c in REV26_COHORTS
        ],
    }


CALC_UI = {
    "pt": dict(
        heading="Calculadora no navegador (sem servidor, nada sai do aparelho)",
        month="Mês/ano da última atualização", process="Processo da convocação",
        revisao="Revisão Cadastral", averiguacao="Averiguação Cadastral",
        desconhecido="Não sei", benef="A família recebe Bolsa Família, BPC ou Tarifa Social",
        calc="Calcular prazos", docs_heading="Lista de documentos para o CRAS",
        children="Crianças/adolescentes", elderly="Pessoas idosas",
        single_parent="Um só adulto responsável pelas crianças",
        single_person="Família de uma pessoa só (unipessoal)",
        guardian="Quem vai ao CRAS é responsável legal (guardião/curador)",
        disability="Há pessoa com deficiência ou BPC na família",
        informal="Há trabalho informal na família",
        indigenous="Família indígena ou quilombola", street="Família em situação de rua",
        docs_button="Montar a lista", stamp="Regras em",
        print_heading="Resumo de uma página para imprimir ou salvar em PDF",
        print_hint="Depois de calcular os prazos e montar a lista, use o botão abaixo: o resumo sai em uma página só, com prazos, regra e fonte de cada data e os documentos separados em obrigatórios e úteis.",
        print_button="Imprimir / salvar o resumo (uma página)",
    ),
    "en": dict(
        heading="Calculator in the browser (no server, nothing leaves the device)",
        month="Month/year of the last update", process="Summons process",
        revisao="Cadastral Review", averiguacao="Cadastral Cross-Checking",
        desconhecido="I don't know", benef="The family receives Bolsa Família, BPC or the Social Tariff",
        calc="Compute deadlines", docs_heading="Document checklist for the CRAS office",
        children="Children/adolescents", elderly="Elderly members",
        single_parent="A single adult responsible for the children",
        single_person="Single-person family",
        guardian="The person going to CRAS is a legal guardian/curator",
        disability="There is a person with a disability or BPC in the family",
        informal="There is informal work in the family",
        indigenous="Indigenous or quilombola family", street="Family in a street situation",
        docs_button="Build the checklist", stamp="Rules as of",
        print_heading="One-page summary to print or save as PDF",
        print_hint="After computing the deadlines and building the checklist, use the button below: the summary prints on a single page, with each deadline's rule and source and the documents separated into mandatory and helpful.",
        print_button="Print / save the summary (one page)",
    ),
    "es": dict(
        heading="Calculadora en el navegador (sin servidor, nada sale del aparato)",
        month="Mes/año de la última actualización", process="Proceso de la convocatoria",
        revisao="Revisión Catastral", averiguacao="Verificación Catastral",
        desconhecido="No lo sé", benef="La familia recibe Bolsa Família, BPC o Tarifa Social",
        calc="Calcular plazos", docs_heading="Lista de documentos para el CRAS",
        children="Niños/adolescentes", elderly="Personas mayores",
        single_parent="Un solo adulto responsable de los niños",
        single_person="Familia de una sola persona (unipersonal)",
        guardian="Quien va al CRAS es responsable legal (guardián/curador)",
        disability="Hay persona con discapacidad o BPC en la familia",
        informal="Hay trabajo informal en la familia",
        indigenous="Familia indígena o quilombola", street="Familia en situación de calle",
        docs_button="Armar la lista", stamp="Reglas al",
        print_heading="Resumen de una página para imprimir o guardar en PDF",
        print_hint="Después de calcular los plazos y armar la lista, use el botón de abajo: el resumen sale en una sola página, con la regla y la fuente de cada fecha y los documentos separados en obligatorios y útiles.",
        print_button="Imprimir / guardar el resumen (una página)",
    ),
}


def calculator_section(key):
    u = CALC_UI[key]
    return f"""<section class="calculator" aria-label="{u['heading']}">
<h2>{u['heading']}</h2>
<p class="calc-stamp">{u['stamp']}: {RULES_AS_OF}</p>
<form id="calc-form">
<label>{u['month']} <input type="month" id="calc-month" required min="2015-01" max="2030-12"></label>
<label>{u['process']}
<select id="calc-process">
<option value="revisao">{u['revisao']}</option>
<option value="averiguacao">{u['averiguacao']}</option>
<option value="desconhecido">{u['desconhecido']}</option>
</select></label>
<label class="check"><input type="checkbox" id="calc-benef"> {u['benef']}</label>
<button type="submit">{u['calc']}</button>
</form>
<div id="calc-result" aria-live="polite"></div>
<h3>{u['docs_heading']}</h3>
<form id="docs-form">
<label>{u['children']} <input type="number" id="docs-children" min="0" max="30" value="0"></label>
<label>{u['elderly']} <input type="number" id="docs-elderly" min="0" max="30" value="0"></label>
<label class="check"><input type="checkbox" id="docs-single-parent"> {u['single_parent']}</label>
<label class="check"><input type="checkbox" id="docs-single-person"> {u['single_person']}</label>
<label class="check"><input type="checkbox" id="docs-guardian"> {u['guardian']}</label>
<label class="check"><input type="checkbox" id="docs-disability"> {u['disability']}</label>
<label class="check"><input type="checkbox" id="docs-informal"> {u['informal']}</label>
<label class="check"><input type="checkbox" id="docs-indigenous"> {u['indigenous']}</label>
<label class="check"><input type="checkbox" id="docs-street"> {u['street']}</label>
<button type="submit">{u['docs_button']}</button>
</form>
<div id="docs-result" aria-live="polite"></div>
<div class="print-summary" id="print-summary">
<h3>{u['print_heading']}</h3>
<p>{u['print_hint']}</p>
<div id="print-text" class="print-text"></div>
<button type="button" id="print-button">{u['print_button']}</button>
</div>
</section>
<script id="cad-data" type="application/json">{json.dumps(calculator_data(), ensure_ascii=False)}</script>
<script src="../assets/calculator.js" defer></script>
"""

LANGS = {
    "pt": dict(
        folder="pt", html_lang="pt-BR", paper="docs/design.pt-BR.md",
        manifesto="MANIFESTO.pt-BR.md",
        brand="CADÚNICO NO PRAZO",
        title="CadÚnico no Prazo — Seu prazo do Cadastro Único, em linguagem simples",
        subtitle="Calculadora de prazos da Revisão Cadastral 2026 e lista de documentos do CRAS — 100% offline, só com regras públicas oficiais",
        open_note=("As ideias, a arquitetura e os métodos aqui publicados são abertos: "
                   "<strong>qualquer país, governo, órgão público ou regulador, instituição ou empresa pode "
                   "aplicá-los e implementá-los — no todo ou em parte, no que couber à sua competência e ao seu "
                   "ordenamento jurídico — adaptando-os à sua realidade, sem necessidade de autorização.</strong>"),
        paper_label="Nota Técnica — Regras Verificadas, Limites e Arquitetura",
        footer="CadÚnico no Prazo · Código aberto sob AGPLv3 · Nenhuma data inventada: cada prazo com a sua fonte.",
    ),
    "en": dict(
        folder="en", html_lang="en", paper="docs/design.md",
        manifesto="MANIFESTO.md",
        brand="CADÚNICO NO PRAZO",
        title="CadÚnico no Prazo — Your Cadastro Único Deadline, in Plain Language",
        subtitle="Deadline calculator for Brazil's 2026 Cadastral Review and CRAS document checklist — 100% offline, from verified public rules only",
        open_note=("The ideas, architecture and methods published here are open: "
                   "<strong>any country, government, public body or regulator, institution or company may apply "
                   "and implement them — in whole or in part, as applicable to its competence and legal order — "
                   "adapting them to its own reality, without any need for authorization.</strong>"),
        paper_label="Technical Note — Verified Rules, Limits and Architecture",
        footer="CadÚnico no Prazo · Open source under AGPLv3 · No invented dates: every deadline with its source.",
    ),
    "es": dict(
        folder="es", html_lang="es", paper="docs/design.es.md",
        manifesto="MANIFESTO.es.md",
        brand="CADÚNICO NO PRAZO",
        title="CadÚnico no Prazo — Su plazo del Cadastro Único, en lenguaje simple",
        subtitle="Calculadora de plazos de la Revisión Catastral 2026 y lista de documentos del CRAS — 100% sin conexión, solo con reglas públicas oficiales",
        open_note=("Las ideas, la arquitectura y los métodos aquí publicados son abiertos: "
                   "<strong>cualquier país, gobierno, órgano público o regulador, institución o empresa puede "
                   "aplicarlos e implementarlos — en todo o en parte, en lo que corresponda a su competencia y a "
                   "su ordenamiento jurídico — adaptándolos a su realidad, sin necesidad de autorización.</strong>"),
        paper_label="Nota Técnica — Reglas Verificadas, Límites y Arquitectura",
        footer="CadÚnico no Prazo · Código abierto bajo AGPLv3 · Ninguna fecha inventada: cada plazo con su fuente.",
    ),
}


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def md_to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i]); i += 1
            i += 1
            out.append("<pre>" + html.escape("\n".join(block)) + "</pre>")
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "".join(f"<th>{inline(c)}</th>" for c in header)
            tbody = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f"<table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue
        if line.strip() == "---":
            out.append("<hr>"); i += 1; continue
        if line.startswith("> "):
            out.append(f"<blockquote><p>{inline(line[2:])}</p></blockquote>"); i += 1; continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.\s+", line))
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i])); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if line.strip():
            para = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(
                    r"^(#{1,4}\s|[-*]\s|\d+\.\s|>|\||```)", lines[i]):
                para.append(lines[i]); i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
            continue
        i += 1
    return "\n".join(out)


TEMPLATE = """<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{subtitle}">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <div class="brand">{brand}</div>
    <nav class="lang-switch" aria-label="Language">
      <a href="../pt/"{a_pt}>Português</a>
      <a href="../en/"{a_en}>English</a>
      <a href="../es/"{a_es}>Español</a>
    </nav>
  </div>
</header>
<section class="hero">
  <div class="hero-inner">
    <h1>{title}</h1>
    <p class="subtitle">{subtitle}</p>
    <div class="open-note"><p>{open_note}</p></div>
  </div>
</section>
<main>
{body}
</main>
<footer><div class="footer-inner"><span>{footer}</span><span>AGPLv3</span></div></footer>
</body>
</html>
"""


def build():
    for key, cfg in LANGS.items():
        paper = (ROOT / cfg["paper"]).read_text(encoding="utf-8")
        manifesto = (ROOT / cfg["manifesto"]).read_text(encoding="utf-8")
        # Drop the paper's own H1 block (the hero carries the title) and the
        # trailing "Part II" pointer section, then append the full manifesto.
        paper_body = paper.split("\n", 6)[-1] if paper.startswith("# ") else paper
        marker = "\n---\n\n# Part"
        if marker in paper_body:
            paper_body = paper_body.split(marker)[0]
        marker_pt = "\n---\n\n# Parte"
        if marker_pt in paper_body:
            paper_body = paper_body.split(marker_pt)[0]
        body = f"<p><strong>{cfg['paper_label']}</strong></p>\n" + calculator_section(key) + "\n" + md_to_html(paper_body)
        body += "\n<hr>\n" + md_to_html(manifesto)
        page = TEMPLATE.format(
            html_lang=cfg["html_lang"], brand=cfg["brand"], title=cfg["title"], subtitle=cfg["subtitle"],
            open_note=cfg["open_note"], body=body, footer=cfg["footer"],
            a_pt=' class="active"' if key == "pt" else "",
            a_en=' class="active"' if key == "en" else "",
            a_es=' class="active"' if key == "es" else "",
        )
        dest = ROOT / cfg["folder"] / "index.html"
        dest.write_text(page, encoding="utf-8")
        print(f"built {dest.relative_to(ROOT)} ({len(page)} bytes)")
    root_index = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>CADÚNICO NO PRAZO</title>
<meta http-equiv="refresh" content="0; url=pt/">
<link rel="canonical" href="pt/">
</head>
<body>
<p><a href="pt/">Português</a> &middot; <a href="en/">English</a> &middot; <a href="es/">Español</a></p>
</body>
</html>
"""
    (ROOT / "index.html").write_text(root_index, encoding="utf-8")
    print("built index.html (redirect to pt/)")


if __name__ == "__main__":
    build()
