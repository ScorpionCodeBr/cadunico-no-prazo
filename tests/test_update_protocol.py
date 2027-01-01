"""E4: the rule-table update protocol exists in the three languages
and keeps the invariants that make a future update safe."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROTOCOLS = [
    ROOT / "docs" / "update-protocol.pt-BR.md",
    ROOT / "docs" / "update-protocol.md",
    ROOT / "docs" / "update-protocol.es.md",
]

# Tokens that must survive translation: the single source of the
# table, the stamp, the site builder and the changelog.
COMMON_TOKENS = [
    "rules.py",
    "RULES_AS_OF",
    "tools/build_site.py",
    "CHANGELOG.md",
    "docs/ROADMAP.md",
    "AVE26",
    "SOURCE_IN2",
]


def test_protocol_exists_in_three_languages():
    for path in PROTOCOLS:
        assert path.is_file(), f"missing protocol: {path.name}"
        assert path.read_text(encoding="utf-8").strip(), path.name


def test_protocol_keeps_single_source_and_stamps():
    for path in PROTOCOLS:
        text = path.read_text(encoding="utf-8")
        for token in COMMON_TOKENS:
            assert token in text, f"{path.name} lost {token}"


def test_protocol_records_the_check_log():
    for path in PROTOCOLS:
        text = path.read_text(encoding="utf-8")
        # The August/2026 edition is the one currently encoded, and
        # the log must record that it was the edition found.
        assert any(e in text for e in ("Agosto/2026", "August/2026"))


def test_protocol_is_linked_from_readmes_and_design():
    pairs = [
        ("README.pt-BR.md", "update-protocol.pt-BR.md"),
        ("README.md", "update-protocol.md"),
        ("README.es.md", "update-protocol.es.md"),
        ("docs/design.pt-BR.md", "update-protocol.pt-BR.md"),
        ("docs/design.md", "update-protocol.md"),
        ("docs/design.es.md", "update-protocol.es.md"),
    ]
    for source, target in pairs:
        text = (ROOT / source).read_text(encoding="utf-8")
        assert target in text, f"{source} does not link {target}"
