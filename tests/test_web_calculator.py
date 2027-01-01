"""Tests for the static in-browser calculator (E2).

The site is rebuilt in a temp copy; the JS logic in
assets/calculator.js is exercised with Node against the rule data
embedded in the generated pages, and its outcomes are compared with
the Python calculator for the same inputs.
"""

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

NODE_SCRIPT = r"""
const fs = require("fs");
const page = fs.readFileSync(process.argv[1 + 1], "utf8");
const m = page.match(/<script id="cad-data" type="application\/json">([\s\S]*?)<\/script>/);
if (!m) { console.error("no cad-data block"); process.exit(3); }
const DATA = JSON.parse(m[1]);
const { computeDeadline, buildChecklistWeb } = require(process.argv[3]);
const cases = [
  { year: 2024, month: 1, beneficiary: true, process: "revisao" },
  { year: 2023, month: 11, beneficiary: true, process: "revisao" },
  { year: 2025, month: 1, beneficiary: true, process: "revisao" },
  { year: 2025, month: 2, beneficiary: true, process: "revisao" },
  { year: 2023, month: 12, beneficiary: false, process: "revisao" },
  { year: 2022, month: 1, beneficiary: false, process: "revisao" },
  { year: 2024, month: 6, beneficiary: false, process: "revisao" },
  { year: 2024, month: 3, beneficiary: true, process: "averiguacao" }
];
const out = cases.map(c => computeDeadline(c, DATA, "pt"));
const chk = buildChecklistWeb({ children: 2, elderly: 0, singleParent: false,
  singlePerson: false, legalGuardian: false, disability: false,
  informalWork: true, indigenousOrQuilombola: false, streetSituation: false }, "pt");
const chkSingle = buildChecklistWeb({ children: 0, elderly: 0, singleParent: false,
  singlePerson: true, legalGuardian: false, disability: false,
  informalWork: false, indigenousOrQuilombola: false, streetSituation: false }, "pt");
console.log(JSON.stringify({ results: out, chk, chkSingle, sourceDocs: DATA.sourceDocs }));
"""


def _build_site(tmp_path):
    work = tmp_path / "repo"
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(
        ".git", "__pycache__", ".pytest_cache"))
    subprocess.run(["python3", "tools/build_site.py"], cwd=work,
                   check=True, capture_output=True, text=True)
    return work


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    return _build_site(tmp_path_factory.mktemp("site"))


@pytest.mark.parametrize("lang", ["pt", "en", "es"])
def test_page_has_static_calculator(built, lang):
    page = (built / lang / "index.html").read_text(encoding="utf-8")
    assert 'id="calc-form"' in page and 'id="docs-form"' in page
    assert 'id="cad-data"' in page
    assert "../assets/calculator.js" in page
    assert "2026-12-31" in page  # rules-as-of stamp


def test_embedded_data_matches_python_rules(built):
    from cadunico_prazo.rules import REV26_COHORTS, RULES_AS_OF
    page = (built / "pt" / "index.html").read_text(encoding="utf-8")
    data = json.loads(re.search(
        r'<script id="cad-data" type="application/json">(.*?)</script>',
        page, re.S).group(1))
    assert data["rulesAsOf"] == RULES_AS_OF
    assert len(data["cohorts"]) == len(REV26_COHORTS) == 15
    by_publico = {c["publico"]: c for c in data["cohorts"]}
    for c in REV26_COHORTS:
        d = by_publico[c.publico]
        assert d["block"] == c.block_deadline
        assert d["cancel"] == c.cancel_deadline
        assert d["blockMayChange"] == c.block_may_change
        assert d["cancelMayChange"] == c.cancel_may_change


@pytest.mark.skipif(shutil.which("node") is None, reason="node not available")
def test_js_logic_matches_python(built):
    from cadunico_prazo.calculator import calculate
    from cadunico_prazo.checklist import build_checklist
    script = built / "run_web_test.js"
    script.write_text(NODE_SCRIPT, encoding="utf-8")
    proc = subprocess.run(
        ["node", str(script), str(built / "pt" / "index.html"),
         str(built / "assets" / "calculator.js")],
        capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    cases = [
        (2024, 1, True, "revisao"), (2023, 11, True, "revisao"),
        (2025, 1, True, "revisao"), (2025, 2, True, "revisao"),
        (2023, 12, False, "revisao"), (2022, 1, False, "revisao"),
        (2024, 6, False, "revisao"), (2024, 3, True, "averiguacao"),
    ]
    for js_result, (y, m, ben, proc_name) in zip(payload["results"], cases):
        py = calculate(y, m, beneficiary=ben, process=proc_name)
        assert js_result["status"] == py.status
        assert js_result["publico"] == py.publico
        assert js_result["summary"] == py.summary
        assert [s["when"] for s in js_result["steps"]] == [s.when for s in py.steps]
        assert [s["title"] for s in js_result["steps"]] == [s.title for s in py.steps]
        assert js_result["warnings"] == py.warnings
    # Averiguação: no steps, no invented date (checked above via equality).
    assert payload["results"][-1]["steps"] == []
    py_chk = build_checklist(children=2, informal_work=True)
    assert payload["chk"]["mandatory"] == py_chk.mandatory
    assert payload["chk"]["helpful"] == py_chk.helpful
    assert payload["chk"]["notes"] == py_chk.notes
    assert payload["sourceDocs"] == py_chk.source
    py_single = build_checklist(single_person=True)
    assert payload["chkSingle"]["mandatory"] == py_single.mandatory
    assert payload["chkSingle"]["notes"] == py_single.notes
