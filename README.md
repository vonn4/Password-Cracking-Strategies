# Password Cracking Strategies

Python-first **offline SHA-1 password recovery and strategy benchmarking** for UMKC CS 426 Network Security (Fall 2026). Built as an educational exercise with instructor-provided or synthetic hashes. Work only with authorized materials.

**Course deadline: Wednesday, December 2, 2026.** **Team implementation sprint: Tuesday, December 1, 2026.** The exact Canvas submission time has not been verified.

## Start here — all three teammates
**[December 1 Sprint Plan and exact commands](docs/TEAM_PLAN.md)** · [GitHub Issues](../../issues) · [Shared Google Doc](https://docs.google.com/document/d/1iOem-sWrVUP7DagyFfkhNxSMylsDKHlMnNuPYfwPGx4/edit)

### Windows / PowerShell quick start
Requires Python 3.10+ and Git.
```powershell
git clone https://github.com/vonn4/Password-Cracking-Strategies.git
cd Password-Cracking-Strategies
py -m pip install -e .
py -m unittest discover -s tests -v
py -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy dictionary
```
For macOS/Linux use `python3` in place of `py`. Teammates must first accept invitations to this **private** repository.

### Course runs (files supplied locally)
Copy `passwords.txt` and `dictionary.txt` into the untracked `data/` directory:
```powershell
py -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy dictionary --verify-control
py -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy numeric --max-digits 4 --max-candidates 100000
```
`--verify-control` checks User 1 against `123456`. The CLI currently supports `dictionary` and `numeric`; other strategy selectors are part of the December 1 integration. The numeric run is **bounded**, not an exhaustive search of ten-digit passwords.

### Architecture and ownership
- **Victor:** `engine.py`, `loaders.py`, `__main__.py`, integration, experimental results, and final report; branch `feature/core`
- **Peter:** `strategies/numeric.py` and `strategies/mixed.py`, associated tests and benchmarks; branch `feature/numeric`
- **Cerilo:** `strategies/dictionary.py` (single/multiword), associated tests and benchmarks; branch `feature/dictionary`

Each generator lazily yields candidates; the core owns SHA-1 hashing, digest matching, and timing. **Python only unless profiling proves an accelerator necessary.**

### Confidentiality and portfolio
`data/*` and `results/*` are ignored by Git. Do **not** commit instructor hashes, course dictionaries, recovered passwords, or plaintext logs, even while private: they remain in history after deletion. Do not post sensitive experimental results to issues. A future public portfolio version should use synthetic datasets and a clean history, with all team members' agreement.

### Contributing
Work in the existing feature branch, run `py -m unittest discover -s tests -v`, push and open a pull request into `main`. Victor reviews integration. Record measured claims in the [shared Google Doc](https://docs.google.com/document/d/1iOem-sWrVUP7DagyFfkhNxSMylsDKHlMnNuPYfwPGx4/edit). The final report includes all three names; one person submits it and the code on Canvas.
