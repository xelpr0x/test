# test

[![CI](https://github.com/xelpr0x/test/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/xelpr0x/test/actions/workflows/ci.yml)

A compact, production-ready Hello World Python project.

## Run locally

```bash
python main.py
```

Expected output:

```text
Hello xelpr0x from Codex
```

## Run tests

```bash
python -m pip install -r requirements.txt
pytest
```

## Pull request workflow

1. Create a feature branch from `main`.
2. Run the app and test suite locally.
3. Push your branch and open a PR to `main`.
4. Ensure CI passes before merge.
