# python-bugfix-and-evals

Senior-level Python utilities showcasing:

- Defensive programming & validation
- Edge-case driven design
- Clear domain boundaries
- Finance-flavored correctness examples
- High-signal unit tests (pytest)

This mini-repo is designed to mirror real AI coding-evaluation tasks:
**detect issues, fix them, and explain why**.

## Highlights

- Rolling statistics with safe padding
- Return calculations with strict input validation
- Event window builder for event-study style analysis
- Data cleaning helpers with explicit contracts

## Quickstart

```bash
pip install -e .[dev]
pytest -q
```

## Why this is relevant for AI training

The focus is not only on writing code, but on:

- making assumptions explicit,
- validating inputs,
- handling edge cases safely,
- and proving correctness with tests.
