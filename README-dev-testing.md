# Dev Testing Guide

This document outlines local development setup and basic testing practices.

## Prerequisites
- Python 3.10+
- pip (package manager)

## Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # if present
```

## Running Locally
```bash
python add_two_numbers.py --a 2 --b 3
```

## Quick Checks
- Lint: `ruff .` or `flake8 .` (if configured)
- Format: `black .` (if configured)

## Basic Test Strategy
- Unit tests for pure functions (e.g., add(a, b))
- Input validation: reject non-numeric values
- CLI behavior: correct exit codes and messages

## Environment Notes
- Use `.env` for local overrides (do not commit secrets)
- Prefer config via YAML/JSON for repeatability
