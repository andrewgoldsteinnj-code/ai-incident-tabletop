# Decisions

## D1: tabletop pack is the first GRC portfolio piece (Dec 5, chosen by Andrew)
Picked over the vendor AI risk questionnaire and the Azure governance workbench. It builds on three tabletops Andrew ran at CCM using NIST SP 800-61, fits incident response roles, and costs nothing to run. Scenario 1 mirrors the Agent Identity Lab attack so the two pieces point at each other.

## D2: secure repo template carried over from the Agent Identity Lab (lab D13)
CODEOWNERS on `.github/`, `tests/` and `.claude/`; Actions pinned to commit SHAs; read-only workflow token; Dependabot for pip and Actions; gitleaks as a pinned, checksum-verified binary. No OSV job: the only dependency is pytest, a dev tool. Add OSV if a runtime dependency ever appears. `tests/test_repo_hygiene.py` checks the pins, the token and CODEOWNERS.

## D3: main was seeded with one empty commit (Dec 5)
A pull request needs a base branch, and the GitHub API write path isn't available from the session, so Claude pushed one empty "Initial commit" to main. All real content arrives through the draft PR. Branch rules on main wait until the repo goes public (same limit as lab D15).

## D4: scans come from the shared appsec-pipeline workflow (Dec 6, asked for by Andrew)
The `secret-scan` job is replaced by one `appsec` job that calls `andrewgoldsteinnj-code/appsec-pipeline/.github/workflows/appsec.yml`, pinned to commit 48f21b9 (its v0.1 merge). gitleaks works as before. New here: OSV-Scanner on `requirements-dev.txt` (blocks on high or critical findings with a fix), Semgrep with `p/python p/security-audit` (blocks on ERROR, HIGH, CRITICAL or a failed scan) and a CycloneDX SBOM as a build artifact. Needs appsec-pipeline's Actions access set to "Accessible from repositories owned by the user". Limit: a public repo can't call a private repo's workflow, so appsec-pipeline must go public no later than this repo.

## D5: scenario 5 is a servicing assistant, with its own fictional company (Dec 15, chosen by Andrew)
The owner chose a fifth scenario over waiting for the citizen-agent-review-kit repo, which this session could not read. It uses Larkspur Home Servicing, the fictional servicer in the ai-eval-harness hardship letter suite, so the two pieces can be shown side by side. No attacker: the failure is an AI drafting tool allowed to send, with nobody measuring what it said. It states no mortgage servicing rule as fact; Legal is asked in the room. OWASP LLM09:2025 is listed as not checked at the source. Not yet run with a real team.

## D6: scenario 6 is a scam call to a team that uses an agent, with no real case cited (Dec 29, asked for by Andrew)
It came from the Dec 21 payment-risk brainstorm and the plan's list of dropped ideas. It reuses Brightwater from scenarios 1 to 4 and differs from scenario 4 on purpose: there the agent over-trusted an email, here a person is deceived by a call and the agent and the second approver carry the lie forward. The voice is "imitated", never called a deepfake as fact, because the team cannot prove it. The 2024 Hong Kong deepfake payout is not cited, since the figure came from memory and was not checked at the source. No servicing, banking or legal rule is stated. Not yet run with a real team.

## D7: the solo demo is generated from the guides and covers two scenarios (Dec 29, from the plan, demo 9)
A static page, no framework, no network, nothing stored, with the same kind of CSP as agent-blast-radius. Story text and the good-practice list are copied from the facilitator guides by `scripts/build_demo_data.py`, so the page cannot drift, and a test rebuilds it. Only the answer options and their feedback are written by hand (`demo/options.json`). Scenarios 4 and 6 first, because they pair. The other four need options written and a read-through. The facilitator-only note on the first inject of scenario 6 is left out of the solo version because it is an instruction to a group.
