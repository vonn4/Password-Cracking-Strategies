# Password Cracking Strategies

Python-first **offline SHA-1 password recovery and search-strategy benchmarking** developed for UMKC CS426 Network Security (Fall 2026).

**Project team:** Victor Olatunji, Peter Okeke, Cerilo Yousif  
**Current implementation machine/operator:** Victor Olatunji  
**Course deadline:** December 2, 2026 (verify the exact Canvas cutoff time).

> Authorized educational exercise only. Use only instructor-supplied or synthetic offline test hashes.

## Start on Windows with VS Code

1. Install Git, Python 3.10+ and Visual Studio Code with the Python extension.
2. In VS Code, open **Terminal → New Terminal** (PowerShell).
3. Run:

```powershell
git clone https://github.com/vonn4/Password-Cracking-Strategies.git
cd Password-Cracking-Strategies
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
python -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy dictionary
```

If PowerShell prevents activation, skip that step and run `.\.venv\Scripts\python.exe` instead of `python`. Choose the .venv interpreter in VS Code via **Python: Select Interpreter**.

## Instructor input files

Copy `passwords.txt` and `dictionary.txt` into the local `data` folder. Both files are excluded from Git history.

```powershell
python -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy all --max-candidates 100000 --max-digits 4 --max-suffix-digits 2 --verify-control --output results/baseline.json
```

This command runs bounded experiments and records aggregate statistics; it does **not** guarantee recovery of all 20 passwords. To display candidate plaintext locally for report validation, add `--show-matches`, but do not commit or publish that output.

### Strategy selectors

| Selector | Function |
|---|---|
| `dictionary` | One dictionary word |
| `numeric` | Numeric-only, lengths 3 to `--max-digits` (maximum 10) |
| `mixed` | Dictionary word followed by 1 to `--max-suffix-digits` digits (maximum 5) |
| `two-word` | Concatenate two dictionary words |
| `three-word` | Concatenate three dictionary words |
| `all` | Run the five strategies in sequence, skipping hashes already recovered |

Set `--max-candidates` carefully. It is a **per-strategy** limit. Large searches can take significant time or memory. Start small, benchmark, and expand selectively.

## Project structure

- `src/password_strategy_lab/loaders.py`: parse SHA-1 targets and dictionary
- `src/password_strategy_lab/engine.py`: SHA-1 checking and metrics
- `src/password_strategy_lab/strategies/`: independent, lazy candidate generators
- `src/password_strategy_lab/__main__.py`: command-line experiment runner
- `tests/`: automated unit tests
- `examples/`: synthetic test inputs
- `docs/ONE_DEVICE_CHECKLIST.md`: VS Code setup, run plan, and submission checklist
- `results/`: local experiment summaries, ignored by Git

**Repository visibility: public.** Do not include instructor-provided hashes, recovered plaintexts, or restricted report-sharing links in this repository.

The implementation is Python-only. No C++ compilation or external password-cracking software is required.

## Verified recovery results (December 2, 2026)

The team recovered **16 of 20 unique SHA-1 passwords (80%)** in the authorized course dataset. Recovered user IDs: **1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 17, 18, 19**; unresolved: **7, 12, 16, 20**. These counts combine separately executed experiments and deduplicate overlapping matches. User 1 was both verified as a known control (`123456`) and discovered by numeric enumeration.

| Completed search | Candidates hashed | Seconds | Recovered IDs |
|---|---:|---:|---|
| Dictionary, single-word | 5,578 | 0.00979 | 6, 10, 13 |
| Numeric, 3–9 digits | 1,111,111,000 | 2,725.55238 | 1, 2, 3, 5, 8 |
| Word + 1–5 digits | 619,671,580 | 1,306.38424 | 4, 9, 11, 17, 18 |
| Two-word concatenations | 30,591,423 | 54.00689 | 6, 14, 15, 19 |

Further *bounded* search attempts included 300 million original-order three-word candidates (0 hits); a curated 343 million short-word triples (0 hits); 53.9 million curated two-word-plus-digit candidates (0 hits); and a time-bounded distributed ten-digit numeric sample of 1,716,055,441 candidates (0 hits). These subsets were **not exhaustive** of the full three-word, multiword-plus-digit, or ten-digit spaces. Full experiment methods and limitations are documented in the final instructor-only report.

Input `data/` and local result `results/` folders remain Git-ignored. Do not commit instructor-provided hashes, dictionary, local sensitive plaintext matches, or test logs.

## Submission and portfolio

Use the final instructor-only CS426 project report (16/20, 80%) with measured results, strategy explanations, limitations, and verification evidence. Include the code in the Canvas submission. List all three team members in the report, but describe actual contributions truthfully. The current implementation and experiments are being performed by Victor on one computer.

Do not track instructor-provided inputs, recovered plaintext, or logs containing them. Before making any portfolio version public, thoroughly audit repository **history**, branches, issues, and workflow artifacts. Prefer a fresh public repository with a clean commit history, synthetic data, and the technical retrospective.
