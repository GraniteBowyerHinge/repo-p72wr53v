# repo-p72wr53v

A Python utility library with comprehensive test coverage.

## Modules

| Module | Description |
|--------|-------------|
| `src/utils/string_utils.py` | String manipulation (reverse, palindrome, case conversion, truncate) |
| `src/utils/math_utils.py` | Math operations (factorial, fibonacci, primes, statistics) |
| `src/utils/data_structures.py` | Data structures (Stack, Queue, LinkedList) |
| `src/utils/validators.py` | Input validation (email, URL, IPv4, password, phone) |
| `src/utils/file_utils.py` | File I/O helpers (read/write text/JSON, list files) |

## Setup

```bash
pip install -e ".[dev]"
```

## Running Tests

```bash
python -m pytest
```

## Coverage Report

```bash
python -m pytest --cov=src --cov-report=term-missing
```

Current coverage: **100%** (all statements and branches).
