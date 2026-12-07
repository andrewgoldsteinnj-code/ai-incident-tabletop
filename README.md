# AI Incident Tabletop Pack (draft v0.1)

Tabletop exercises for incidents involving AI agents and LLM apps, with a runbook and an after-action template a security or GRC team can reuse.

Status: v0.1 draft. Built with Claude Code, reviewed by Andrew Goldstein.

## Why this exists
Most incident response plans were written before companies gave AI agents tools and data access. A prompt injection that makes an agent send data out does not look like malware, and the first person to notice is often a business user, not the SOC. This pack gives a team a 90 minute exercise to find the gaps before a real incident does.

## What's in the pack
| Path | What it is |
|---|---|
| scenarios/01-poisoned-document/ | Scenario 1: a poisoned supplier document makes an agent email customer data outside the company. Facilitator guide with timed injects and discussion questions, and a one-page player handout (`player-handout.md`) with no injects in it. |
| scenarios/02-memory-leak/ | Scenario 2: an HR assistant's new memory feature leaks employees' leave, pay and performance details, and one employee goes looking for more. |
| scenarios/03-poisoned-wiki/ | Scenario 3: someone edits the wiki pages an IT help assistant answers from, and employees follow a fake VPN link. |
| scenarios/04-payment-agent/ | Scenario 4: an accounts payable agent with too much permission changes a vendor's bank details and pays the wrong account. No prompt injection needed. |
| runbooks/ai-agent-incident-runbook.md | Runbook for a suspected agent compromise: triage, containment, evidence, recovery, lessons learned. |
| templates/after-action-report.md | After-action report template to fill in at the end of the exercise. |

## Frameworks used
- NIST SP 800-61 Rev. 3 (incident response, organized by CSF 2.0 functions)
- OWASP Top 10 for LLM Applications 2025 (LLM01, LLM02, LLM04, LLM06, LLM08)
- MITRE ATLAS (AML.T0051.001 indirect prompt injection, AML.T0057 LLM data leakage, AML.T0070 RAG poisoning)

## Ground rules
- The company, people and systems are fictional. No client or employer details.
- All scenarios use the same fictional company. The technical side of scenario 1 matches the Agent Identity Lab demo (a poisoned document asks an agent to call a tool it shouldn't), so a facilitator can show the attack and the control.

## Check locally before you push

GitHub Actions can be unavailable, so run the checks on your own machine first. `scripts/check.sh` runs the tests, a gitleaks history scan, OSV-Scanner and Semgrep with the same pins and blocking rules as the shared pipeline ([appsec-pipeline](https://github.com/andrewgoldsteinnj-code/appsec-pipeline)), and prints a PASS or FAIL line per stage. Paste that summary into the PR description.

```
pip install -r requirements-dev.txt
scripts/check.sh                 # all stages
scripts/check.sh --install-hook  # run it on every git push (skip once with git push --no-verify)
```

It needs bash, git, curl, python3 and Docker (Semgrep runs in its pinned image). A missing Docker is a FAIL, and `--skip sast` is shown as SKIPPED. Settings are in `.appsec-check.env`. The CI workflow is unchanged. The script is a copy from appsec-pipeline and can fall behind its pins.

## Known limits
- Written by one practitioner and not yet run with a real team. The first run will change the timings.
- Framework IDs were checked on 2026-12-05 (sources listed at the end of each scenario). The OWASP numbers were confirmed through secondary guides, not the OWASP page itself.
