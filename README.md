# Software Supply Chain Security - Rekor Monitor

[![CI](https://github.com/chell22m/supply-chain-security-a1/actions/workflows/ci.yml/badge.svg)](https://github.com/chell22m/supply-chain-security-a1/actions/workflows/ci.yml)

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/chell22m/supply-chain-security-a1/badge)](https://scorecard.dev/viewer/?uri=github.com/chell22m/supply-chain-security-a1)

[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18192/badge)](https://www.bestpractices.dev/projects/18192)

A Python-based utility built to monitor and verify software supply chain artifacts using a Rekor log / transparency ledger framework.

## Usage

```bash
usage: rekor-verify [-h] [-d] [-c] [--inclusion INCLUSION] [--artifact ARTIFACT] [--consistency] [--tree-id TREE_ID] [--tree-size TREE_SIZE] [--root-hash ROOT_HASH]
```

#### Examples:

To sign an artifact using cosign.

```
cosign sign-blob artifact.md --bundle artifact.bundle
```

To verify that your log index is present in Rekor.

```
rekor-verify --inclusion \<logIndex> --artifact artifact.md
```

To fetch and store the latest checkpoint.

```
rekor-verify -c
```

To verify the consistency of the log between two stages.

```
rekor-verify --consistency --tree-id <> --tree-size <> --root-hash <>
```

## Installation

Ensure you have Python 3.11+ installed alongside Poetry:

```bash
python --version
poetry --version
```

Clone the repository, navigate to the directory, and setup a virtual environment:

```bash
git clone https://github.com/chell22m/supply-chain-security-a1
cd supply-chain-security-a1
python3 -m venv .venv
source .venv/bin/activate
pip install requests cryptography
```

or with poetry:

```bash
git clone https://github.com/chell22m/supply-chain-security-a1
cd supply-chain-security-a1
poetry install
```

## Development

Linting, typing, and security policies are enforced across the codebase using the following tools: ruff, mypy, and bandit.

```bash
# format
poetry run ruff format --check

# linter
poetry run ruff check src tests

# mypy
poetry run mypy src tests

# bandit
poetry run bandit -c pyproject.toml -r src
```

[Contribution guidelines for this project](CONTRIBUTING.md)
