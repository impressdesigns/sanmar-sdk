# AGENTS.md

Operational guidance for AI agents working in this SDK. Setup, pull request and release steps: [CONTRIBUTING.md](CONTRIBUTING.md).

## Project Overview

`idi-sanmar-sdk` is a typed Python client for the SanMar API: SanMar's own web services, its PromoStandards web services, and the data and order files on its SFTP server.

- **Stack:** Python 3.14 or newer, [uv](https://docs.astral.sh/uv/), Pydantic, zeep (SOAP, over requests), paramiko (SFTP); Sphinx with furo and sphinx-autoapi for the docs.
- **Distribution:** `idi-sanmar-sdk`, importable as `sanmar_sdk`, published to PyPI when a GitHub release is published.
- **Docs:** https://impressdesigns.github.io/sanmar-sdk/, built from `docs/` and published by `docs.yaml` from `main`.

## Development & Verification Commands

```bash
# Sync every dependency group (dev, tests, docs)
uv sync --all-groups

# Run linters (prek, ruff format + ruff check --fix, mypy --strict, ty) -- rewrites files
uv run nox -s lints

# Run the test suite
uv run nox -s tests

# Build the docs into site/, warning on every unresolved cross-reference
uv run nox -s docs

# Non-mutating equivalents of what CI runs
uv run prek run --all-files
uv run ruff format --check .
uv run ruff check .
uv run mypy --strict src/ tests/
uv run ty check .
uv run python -m coverage run -m pytest -v
```

## Critical Invariants

- **The SDK knows SanMar and nothing else.** No caller's business rules, names, IDs or defaults; anything a caller chooses is a parameter.
- **Strict in, typed out.** Requests take typed arguments or validated Pydantic models; responses come back as Pydantic models, never raw dictionaries.
- **SanMar's real behavior is the reference.** A model follows what the API actually sends, and a test records that payload.
- **HTTP goes through zeep.** zeep brings requests, and `_soap.py` re-raises zeep and requests errors as the SDK's own exceptions; no other HTTP client is added.
- **The unit suite never reaches SanMar.** It replays `tests/wsdl/` and canned responses; `tests/live/` runs only with `SANMAR_LIVE=1`.
- **A change someone using the package would notice bumps `version` in `pyproject.toml` and adds a curated entry to `docs/changelog.rst`** in the same pull request. An entry (`:feature:`, `:bug:` or `:support:`, from the `releases` Sphinx extension) tells that person what changed and what they need to do, never a commit title; a breaking change says **Breaking:**. The pull request that bumps the version adds its `- :release:` line above the entries it ships, so the changelog is ready before the release is published.
- **`paramiko` stays below 5.** 5.0 removed the `ssh-rsa` host key algorithm, and SanMar's SFTP server offers nothing newer. A Dependabot pull request for paramiko 5 is a real failure, not a pin to loosen.
- **`tests/wsdl/` is SanMar's documents byte for byte.** Never format or edit it by hand; re-record it with `scripts/snapshot_wsdls.py`. Where SanMar's guides contradict themselves, the WSDLs and file headers win, and `sources.py` records the case.
- **Colors are SanMar's catalog colors** (`catalog_color`, SanMar's `SANMAR_MAINFRAME_COLOR`), never the display names.
- **The live suite only reads.** Nothing in `tests/live/` places an order or calls a service that changes SanMar-side state.
- **This repository is public.** Nothing private goes in it: no customer, employee or account names, no internal hostnames, no links into private repositories, and only made-up credentials and IDs in tests and docs.

## Where Things Live

```
src/sanmar_sdk/
├── client.py           # SanMar: the entry point for both web service families
├── standard/           # SanMar's own web services, one module per service
├── promostandards/     # PromoStandards services, one module per service
├── ftp/                # SanMarFTP and the streaming file readers
├── _soap.py            # zeep setup shared by both families
├── _snapshots.py       # Loads the recorded WSDLs for tests
└── sources.py          # Where the SDK departs from SanMar's guides, and why
tests/                  # Unit tests replay tests/wsdl/; tests/live/ calls SanMar (opt-in)
tests/wsdl/             # SanMar's WSDLs exactly as served (excluded from prek)
scripts/snapshot_wsdls.py  # Re-records tests/wsdl/ from SanMar
docs/                   # Sphinx guides and changelog.rst; autoapi builds the module index
noxfile.py              # lints, tests, docs, clean
pyproject.toml          # Package, dependency groups, ruff/mypy/ty/coverage/pytest settings
.github/workflows/      # ci.yaml, docs.yaml (GitHub Pages), python-publish-pypi.yaml
```

## Canonical References

- SanMar's integration guides, by revision: the Sources table in [README.md](README.md)
- Where the SDK departs from them: https://impressdesigns.github.io/sanmar-sdk/sources/
- This SDK's documentation: https://impressdesigns.github.io/sanmar-sdk/
