# Progress

## 2026-12-05: v0.1 draft
- Scenario 1 (poisoned supplier document): facilitator guide, five timed injects, what good looks like, framework mapping.
- Runbook for a suspected AI agent compromise.
- After-action report template.
- Repo template, CI (pytest and gitleaks) and content checks.

## 2026-12-05: scenario 2
- Scenario 2 (the assistant that remembered too much): a vendor's default-on memory feature leaks employee leave, pay and performance data through a shared index; one employee probes on purpose. Five injects, mapping to LLM02, LLM08 and AML.T0057, and a link to the vendor questionnaire.
- Runbook: export memory before turning it off; delete only after legal agrees.

## 2026-12-05: scenarios 3 and 4
- Scenario 3 (the wiki page that changed the answers): RAG poisoning through an editable wiki leads to credential phishing and an account compromise. Maps to AML.T0070 and LLM08.
- Scenario 4 (the agent that paid the wrong account): an over-permissioned accounts payable agent acts on a lookalike vendor email. Excessive agency with no prompt injection. Links to vendor questionnaire T1 to T4 and L1.

## 2026-12-06: shared AppSec pipeline (D4)
- CI's gitleaks job replaced by one call to appsec-pipeline at 48f21b9, which adds OSV-Scanner, Semgrep and an SBOM. A hygiene test checks the pinned call.
- Dry run of the pipeline on this branch with the real pinned tools (local stand-in for the runner): gitleaks no leaks, OSV no findings, Semgrep 0 findings. Not yet run on GitHub: Actions is blocked by an account billing message.

## 2026-12-07: local check
- Added `scripts/check.sh` (copied from appsec-pipeline PR #3) and `.appsec-check.env`: tests, gitleaks, OSV-Scanner and Semgrep run on the developer machine with the same pins and gates as CI. CI is unchanged. Ran it here: all stages PASS (Semgrep through a sandbox-only docker wrapper for the egress proxy CA, not in the repo).

## 2026-12-07: player handouts
- One-page `player-handout.md` per scenario: company background, roles, ground rules and four standing questions. No injects. A test checks each is one page and repeats no inject text.

## 2026-12-07: ready to publish
- README tidied for a public audience (shorter checks section, stale deploy notes removed). Full history scanned with gitleaks before making the repo public: no leaks.

## 2026-12-15: scenario 5, the assistant that promised relief
- Added `scenarios/05-servicing-assistant/` (facilitator guide and player handout), README rows, a required-file check and DECISIONS D5. Nothing run with a team. Nothing merged.

## 2026-12-29: scenario 6, the call from the CFO
- Added `scenarios/06-scam-call/` (facilitator guide and player handout), README row and limit, a required-file check and DECISIONS D6. Nothing run with a team. Nothing merged.

## 2026-12-29: solo tabletop demo
- Added `demo/` (page, script, styles, generated `scenarios.js`, hand-written `options.json`), `scripts/build_demo_data.py` and `tests/test_demo.py`. Scenarios 4 and 6. Checked in headless Chromium at 390 px wide: no console errors, no outside requests, no sideways scroll. Not hosted. Scenario 6 (PR 4) is merged.

## 2026-12-29: demo footer wording
- Removed "reviewed by Andrew Goldstein" from the demo page footer until Andrew has read the demo options. The README line stays, as the repo rules and a test require it.

## 2026-12-29: ATLAS ID update
- Scenario 2 and the README cited AML.T0057, which ATLAS release 2026.10 moved to AML.T0085.002. Checked against the 2026.12 data file and changelog, and updated. Older entries above keep the old ID as history. Found by another project thread.
