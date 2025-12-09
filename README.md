# Python Bugfix & Evals: Financial Utilities

Production-grade Python utilities showcasing defensive programming, strict input validation,
edge-case handling, and high-signal unit tests.

## 🎯 Purpose

This repository mirrors real-world **AI Coding & Evaluation** tasks.
The focus is not just implementation, but also:

- **Explicit assumptions:** clearly documented function contracts.
- **Defensive design:** safe behavior for empty inputs and boundary windows.
- **Correctness:** proven via targeted `pytest` suites.
- **Maintainability:** clean module boundaries and readable code.

## 🛠 Features

### 1. Robust Rolling Statistics
- Rolling mean with predictable `None` padding until the window is full.
- O(n) implementation with constant-memory updates.
- Explicit validation for invalid window sizes.

### 2. Return Calculations
- Simple and log return utilities with strict positive-price checks.
- Clear failure modes through custom validation errors.

### 3. Event Window Builder
- Event-study style window construction with a strict vs. forgiving mode.
- Boundary-safe indexing to support clean downstream analysis.

## 🧪 Quality Standards

- **Testing:** unit tests with edge-case coverage using `pytest`.
- **Typing:** Python 3.10+ type hints across public functions.
- **Docs:** concise docstrings with explicit contracts.

## 🚀 Quickstart

```bash
pip install -e .[dev]
pytest -q
