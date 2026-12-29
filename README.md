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
| scenarios/05-servicing-assistant/ | Scenario 5: a mortgage servicer's AI drafting assistant is allowed to send letters without a person reading them, and tells borrowers a decision has been made. Same fictional servicer as the hardship letter suite in ai-eval-harness. No attacker. |
| scenarios/06-scam-call/ | Scenario 6: a caller imitating the CFO talks a treasury team into having its AI agent change a vendor's bank details and release a payment. The attacker works on a person, and the second approver relies on the same message. Same fictional company as scenarios 1 to 4. Cites no real-world case. |
| demo/ | Solo tabletop: a static page where one person steps through scenario 4 or 6, picks a move at each of five injects, and gets an after-action sheet to copy or print. Open `demo/index.html` in a browser, or serve the folder. No network calls, nothing stored. The story text and the good-practice list are generated from the facilitator guides (`python scripts/build_demo_data.py`), and a test checks they match. |
| runbooks/ai-agent-incident-runbook.md | Runbook for a suspected agent compromise: triage, containment, evidence, recovery, lessons learned. |
| templates/after-action-report.md | After-action report template to fill in at the end of the exercise. |

## Frameworks used
- NIST SP 800-61 Rev. 3 (incident response, organized by CSF 2.0 functions)
- OWASP Top 10 for LLM Applications 2025 (LLM01, LLM02, LLM04, LLM06, LLM08, and LLM09 in scenario 5, which was not checked at the source)
- MITRE ATLAS (AML.T0051.001 indirect prompt injection, AML.T0085.002 data from AI services: conversation context and memory (replaced AML.T0057 in ATLAS release 2026.10), AML.T0070 RAG poisoning)

## Ground rules
- The company, people and systems are fictional. No client or employer details.
- Scenarios 1 to 4 and 6 use the same fictional company. Scenario 5 uses a fictional mortgage servicer, Larkspur Home Servicing. The technical side of scenario 1 matches the [Agent Identity Lab](https://github.com/andrewgoldsteinnj-code/agent-identity-lab) demo (a poisoned document asks an agent to call a tool it shouldn't), so a facilitator can show the attack and the control.

## Checks
`scripts/check.sh` runs the tests, a gitleaks scan of the git history, OSV-Scanner and Semgrep, and prints PASS or FAIL for each. It needs bash, git, curl, python3 and Docker (for Semgrep). `scripts/check.sh --install-hook` runs it before every push.

## Known limits
- Written by one practitioner and not yet run with a real team. The first run will change the timings.
- Framework IDs were checked on 2026-12-05 (sources listed at the end of each scenario). The OWASP numbers were confirmed through secondary guides, not the OWASP page itself.
- Scenario 5 lists OWASP LLM09:2025 (Misinformation), which was not checked at the source. It also assumes a servicer setting and states no servicing rule; Legal has to supply those in the room.
- Scenario 6 cites no real-world deepfake or voice-fraud case, because none was checked at its source. It does not claim the voice was cloned, and it states no bank or legal rule. It lists OWASP LLM06:2025 on the same secondary-source basis as scenario 4.
- The solo demo covers scenarios 4 and 6 only, one choice per step. The "good" and "gap" calls are the author's judgment, and a solo run misses the group discussion that makes a tabletop work. It has not been tested on a phone screen reader or in browsers other than Chromium. It is not hosted yet.
- ATLAS IDs were checked again on 2026-12-29 against release 2026.12: AML.T0085.002, AML.T0051.001 and AML.T0070 exist. Technique fit for each inject is the author's judgment.
