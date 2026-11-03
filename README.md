# Password Cracking Strategies

An educational, Python-first **offline SHA-1 password recovery and search-strategy benchmarking** project for UMKC CS 426 Network Security (Fall 2026).

## Goals
- Compare numeric, dictionary, multiword, and word-plus-digit candidate strategies.
- Evaluate search order, pruning, throughput, and recovery coverage.
- Build reproducible tests, structured experiment logs, and a clear technical report.

## Scope and ethics
This repository is for an instructor-authorized offline password recovery exercise using provided hashes or synthetic test data. Do not use it against accounts, systems, or credential sets without permission. Project-specific hashes, dictionary files, and recovered passwords are intentionally **not committed**, even while the repository is private; deleting sensitive data later would not erase it from Git history.

## Getting started
Requires Python 3.11+; no third-party runtime dependencies.

```bash
python -m pip install -e '.[dev]'
python -m pytest
python -m password_strategy_lab --help
```

Copy instructor files into `data/` locally (not tracked). Use the small synthetic datasets in `examples/` for initial tests.

## Architecture
Python coordinates input validation, strategy generators, SHA-1 comparisons (`hashlib`), timing, and results. Optional multiprocessing or C++ acceleration will be considered **only if measurements justify it**. Each strategy yields candidate strings; the shared engine owns verification and reporting.

## Collaboration
- `feature/core` — Victor: infrastructure, integration, tests, report coordination
- `feature/numeric` — Peter: numeric and dictionary-plus-digits approaches
- `feature/dictionary` — Cerilo: dictionary and multiword approaches

Use pull requests into `main`; document benchmark methods and results. Assignments are proposed until confirmed by all collaborators.

**Course deadline:** December 2, 2026. Internal baseline milestone: November 6, 2026.

## Portfolio publication
Before changing visibility to public, verify all tracked history, artifacts, branches, issues, and discussions contain only publishable or synthetic data, and obtain agreement from all contributors. Use a clean public-history repository if necessary.
