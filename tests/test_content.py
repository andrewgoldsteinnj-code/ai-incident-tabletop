"""Content checks for the tabletop pack: required files, plain writing, working links."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and ".pytest_cache" not in p.parts]

REQUIRED = [
    "README.md",
    "scenarios/01-poisoned-document/facilitator-guide.md",
    "scenarios/02-memory-leak/facilitator-guide.md",
    "scenarios/03-poisoned-wiki/facilitator-guide.md",
    "scenarios/04-payment-agent/facilitator-guide.md",
    "scenarios/05-servicing-assistant/facilitator-guide.md",
    "scenarios/06-scam-call/facilitator-guide.md",
    "runbooks/ai-agent-incident-runbook.md",
    "templates/after-action-report.md",
]


def test_required_files_exist():
    missing = [f for f in REQUIRED if not (ROOT / f).is_file()]
    assert not missing, f"missing: {missing}"


def test_no_em_dashes():
    bad = [str(p.relative_to(ROOT)) for p in DOCS if "—" in p.read_text(encoding="utf-8")]
    assert not bad, f"em dashes in: {bad}"


def test_relative_links_resolve():
    broken = []
    for p in DOCS:
        for target in re.findall(r"\]\(([^)#\s]+)\)", p.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("mailto:"):
                continue
            if not (p.parent / target).exists():
                broken.append(f"{p.relative_to(ROOT)} -> {target}")
    assert not broken, f"broken links: {broken}"


def test_each_scenario_has_injects_and_mapping():
    for guide in (ROOT / "scenarios").glob("*/facilitator-guide.md"):
        text = guide.read_text(encoding="utf-8")
        assert "## Injects" in text, guide
        assert "## Framework mapping" in text, guide
        assert "fictional" in text.lower(), guide


def test_readme_names_reviewer_and_limits():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Built with Claude Code, reviewed by Andrew Goldstein" in text
    assert "## Known limits" in text


def test_scenarios_use_example_domains_only():
    pattern = re.compile(r"\b[\w.-]+\.(com|co|net|org|io)\b")
    bad = []
    for guide in (ROOT / "scenarios").glob("*/facilitator-guide.md"):
        text = guide.read_text(encoding="utf-8")
        text = text.replace("genai.owasp.org", "").replace("csrc.nist.gov", "")
        bad += [f"{guide.parent.name}: {m.group(0)}" for m in pattern.finditer(text)]
    assert not bad, f"use .example domains: {bad}"


def test_each_scenario_has_a_short_player_handout_without_injects():
    for guide in (ROOT / "scenarios").glob("*/facilitator-guide.md"):
        handout = guide.parent / "player-handout.md"
        assert handout.is_file(), f"missing handout for {guide.parent.name}"
        text = handout.read_text(encoding="utf-8")
        assert len(text.split()) <= 400, f"{handout} is longer than one page"
        assert "## Injects" not in text and "Facilitator note" not in text
        injects = guide.read_text(encoding="utf-8").split("## Injects", 1)[1]
        # no body line of any inject may appear in the handout
        bodies = [
            line.strip()
            for line in injects.splitlines()
            if len(line.strip()) > 60 and not line.startswith(("#", "-", "Questions"))
        ]
        leaked = [b[:50] for b in bodies if b in text]
        assert not leaked, f"{handout} repeats inject text: {leaked}"
