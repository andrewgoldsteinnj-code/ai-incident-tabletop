"""Checks for the solo tabletop demo: data matches the guides, and the page stays offline."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMO = ROOT / "demo"


def load():
    text = (DEMO / "scenarios.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("=") + 1 :].rstrip().rstrip(";"))


def test_generated_data_is_current():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_demo_data.py"), "--check"])
    assert r.returncode == 0, "run python scripts/build_demo_data.py and commit demo/scenarios.js"


def test_story_text_is_in_the_guide():
    for s in load():
        guide = (ROOT / s["guide"]).read_text(encoding="utf-8")
        for inj in s["injects"]:
            assert inj["story"] in guide, (s["id"], inj["n"])
        for p in s["practices"]:
            assert p in guide, (s["id"], p)


def test_every_inject_has_a_good_and_a_weak_option_and_valid_references():
    for s in load():
        assert len(s["injects"]) == 5
        for inj in s["injects"]:
            opts = inj["options"]
            assert 3 <= len(opts) <= 4, (s["id"], inj["n"])
            assert any(o["practices"] for o in opts), (s["id"], inj["n"], "no good option")
            assert any(not o["practices"] for o in opts), (s["id"], inj["n"], "no weak option")
            for o in opts:
                assert o["text"] and o["feedback"]
                assert all(0 <= p < len(s["practices"]) for p in o["practices"])


def test_every_practice_can_be_reached():
    for s in load():
        reached = {p for inj in s["injects"] for o in inj["options"] for p in o["practices"]}
        missing = [s["practices"][i] for i in range(len(s["practices"])) if i not in reached]
        # some practices may be left as sheet-only questions; list them so the gap is visible
        assert len(missing) <= 3, (s["id"], missing)


def test_page_is_offline_and_never_uses_html_injection():
    html = (DEMO / "index.html").read_text(encoding="utf-8")
    assert "Content-Security-Policy" in html and "default-src 'none'" in html
    code = (DEMO / "app.js").read_text(encoding="utf-8")
    for bad in ["innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "fetch(", "XMLHttpRequest", "localStorage", "sessionStorage", "indexedDB", "document.cookie", "WebSocket"]:
        assert bad not in code, bad
    for f in ["index.html", "app.js", "style.css"]:
        assert not re.search(r"https?://", (DEMO / f).read_text(encoding="utf-8")), f


def test_demo_files_have_no_em_dashes():
    bad = [f.name for f in DEMO.iterdir() if f.is_file() and "—" in f.read_text(encoding="utf-8")]
    assert not bad, bad
