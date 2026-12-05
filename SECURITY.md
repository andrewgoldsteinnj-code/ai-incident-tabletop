# Security

This repo holds documents and a small test suite. Nothing here runs an attack or touches a real system.

## Reporting a problem
Please don't open a public issue for a security problem. Once the repo is public, use GitHub's "Report a vulnerability" button on the Security tab.

## What CI blocks
- A secret in any commit (gitleaks, full history).
- A failed content or repo hygiene check (pytest).

## Adding a dependency
Ask Andrew first (CLAUDE.md). Then check that the package exists on PyPI under this exact name, is maintained, has an OSI-approved license that fits an MIT repo, and is pinned in `requirements-dev.txt`.
