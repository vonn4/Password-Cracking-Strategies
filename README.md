# Password Cracking Strategies

A Python-first **offline password recovery and strategy benchmarking** project for UMKC CS 426 Network Security (Fall 2026).

The project compares numeric, dictionary, word-plus-digit, and multiword candidate generation against authorized SHA-1 test hashes. It emphasizes search-space analysis, reproducible experiments, software testing, and performance engineering.

> **Authorized research only.** Run this software only against hashes supplied for a permitted exercise or synthetic fixtures.

## Setup

Python 3.10+ required. No third-party runtime dependencies.

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
python -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy dictionary
```

For class experiments, place instructor-provided data in your local `data/` folder. **Do not commit course hashes, the course dictionary, recovered plaintext, or experiment exports.** Removing them before publishing would not remove them from Git history.

## Design

- `src/password_strategy_lab/loaders.py`: validated input parsing
- `src/password_strategy_lab/engine.py`: digest comparisons, bounded execution, and metrics
- `src/password_strategy_lab/strategies/`: independent candidate generators
- `tests/`: unit tests
- `examples/`: synthetic demonstration fixtures
- `docs/`: experiment records and team coordination

Strategies generate candidate strings; the shared engine computes SHA-1 and matches remaining targets. C++ is optional and will be considered only after measuring bottlenecks.

## Contributors and proposed workstreams

- **Victor Olatunji** — core architecture, CLI, integration, tests, and report coordination (`feature/core`)
- **Peter Okeke** — numeric and word-plus-digit strategies (`feature/numeric`)
- **Cerilo Yousif** — dictionary and multiword strategies (`feature/dictionary`)

Contributors should confirm assignments. Submit changes by pull request.

**Course submission deadline:** December 2, 2026. **Internal first milestone:** November 6, 2026.

## Portfolio readiness

Keep the class repository private until all collaborators agree on publication and every Git object, branch, issue, artifact, and screenshot has been reviewed for private data. Prefer a new clean-history public repository featuring synthetic inputs, benchmarks, tests, and a technical retrospective.
