# Contributing

Python 3.14 or newer and [uv](https://docs.astral.sh/uv/). The commands for setup and every check are in [AGENTS.md](AGENTS.md).

## Talking to SanMar

The unit tests replay recorded WSDLs and never reach SanMar. Two tasks do, from a network that can reach ports 8080 (web services) and 2200 (SFTP):

- **The live suite** (`tests/live/`, read-only) runs with `SANMAR_LIVE=1 uv run pytest tests/live`. Tests that need an account also need `SANMAR_CUSTOMER_NUMBER`, `SANMAR_USERNAME` and `SANMAR_PASSWORD`, and `SANMAR_ENVIRONMENT` picks `production` (the default) or `edev`; the SFTP tests need `SANMAR_FTP_PASSWORD` and, unless the host key is in known_hosts, `SANMAR_SFTP_HOST_KEY`.
- **Re-recording the WSDLs** after SanMar changes a service: `uv run python scripts/snapshot_wsdls.py`, then commit `tests/wsdl/`. It needs no credentials; `--ftp` also records the SFTP file layout and needs the FTP variables above.

## Pull requests

- Title a pull request as a Conventional Commit, `<type>(<scope>): <summary>`; a squash merge makes it the commit title.
- A change that depends on the shape or limits of SanMar's API links SanMar's documentation in the description, quoting the lines it relies on.
- A pull request written with an AI tool carries a `Co-Authored-By:` trailer naming the tool.

## Releasing

A maintainer publishes a GitHub release for the version in `pyproject.toml`, whose release line is already in `docs/changelog.rst`. `python-publish-pypi.yaml` builds the package and uploads it to PyPI through trusted publishing, so no token is stored. The docs publish from `main` on their own.
