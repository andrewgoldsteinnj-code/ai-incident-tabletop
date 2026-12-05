# Decisions

## D1: tabletop pack is the first GRC portfolio piece (Dec 5, chosen by Andrew)
Picked over the vendor AI risk questionnaire and the Azure governance workbench. It builds on three tabletops Andrew ran at CCM using NIST SP 800-61, fits incident response roles, and costs nothing to run. Scenario 1 mirrors the Agent Identity Lab attack so the two pieces point at each other.

## D2: secure repo template carried over from the Agent Identity Lab (lab D13)
CODEOWNERS on `.github/`, `tests/` and `.claude/`; Actions pinned to commit SHAs; read-only workflow token; Dependabot for pip and Actions; gitleaks as a pinned, checksum-verified binary. No OSV job: the only dependency is pytest, a dev tool. Add OSV if a runtime dependency ever appears. `tests/test_repo_hygiene.py` checks the pins, the token and CODEOWNERS.

## D3: main was seeded with one empty commit (Dec 5)
A pull request needs a base branch, and the GitHub API write path isn't available from the session, so Claude pushed one empty "Initial commit" to main. All real content arrives through the draft PR. Branch rules on main wait until the repo goes public (same limit as lab D15).
