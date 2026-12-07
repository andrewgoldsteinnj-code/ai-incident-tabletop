# AI Incident Tabletop Pack: rules for Claude Code

Read DECISIONS.md before starting work. Log finished work in PROGRESS.md.

## Rules
- Build fresh. No material, scenarios or client details from any company or college. Companies, people and systems in scenarios are fictional.
- No secrets ever. Never commit keys, tokens or .env files.
- Plain writing: no em dashes, no filler. `tests/test_content.py` checks the em dash rule.
- Domains and email addresses in scenarios use the reserved `.example` top-level domain, never a real one.
- Framework IDs (NIST, OWASP, MITRE ATLAS) are checked against the source before they go in. If not checked, say so in the file.
- The README says it was built with Claude Code and reviewed by Andrew Goldstein, and lists known limits.
- Andrew reviews and merges every change. Ask before adding any dependency or anything that costs money.
- Small and done beats big. New ideas go in NEXT.md.

## Workflow
- Work on a feature branch and open a draft PR. Never push to main.
- One scenario or one issue per session.
- Tests must pass before finishing (a Stop hook runs `pytest -q`).
- Dev tools: `pip install -r requirements-dev.txt`.
- Before every push or PR, run `scripts/check.sh` (tests, secret scan, dependency scan, Semgrep, the same checks CI runs) and paste its summary block into the PR description. GitHub Actions may be unavailable, so don't rely on it. `scripts/check.sh --install-hook` runs it on every push.
