# December 1, 2026 — Parallel Completion Sprint

**Class:** CS426 Network Security · **Submission deadline:** Wednesday, December 2, 2026 (time of day not confirmed).  
**Repository:** https://github.com/vonn4/Password-Cracking-Strategies  
**Shared report:** https://docs.google.com/document/d/1iOem-sWrVUP7DagyFfkhNxSMylsDKHlMnNuPYfwPGx4/edit

## Sprint goal
Within a focused ~3-hour collaborative session, have a tested, integrated Python-only password-recovery project, measured strategy results, a polished report, and a submission ZIP. Search coverage is dependent on runtime: **do not claim complete recovery of all 20 passwords unless verified**. Leave December 2 as the final upload buffer.

## Required before the start
1. Victor invites Peter and Cerilo to the **private** repository using their actual GitHub handles. Each accepts the invite. GitHub: **Settings → Collaborators and teams → Add people**.
2. All three install Python 3.10+ and Git, clone the repo, and run baseline tests:
   ```powershell
   git clone https://github.com/vonn4/Password-Cracking-Strategies.git
   cd Password-Cracking-Strategies
   py -m pip install -e .
   py -m unittest discover -s tests -v
   py -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy dictionary
   ```
   On macOS/Linux replace `py` with `python3`.
3. Copy course `passwords.txt` and `dictionary.txt` **locally** to `data/`. Do not commit private class inputs or recovered passwords. The `.gitignore` excludes `data/*` and `results/*`.
4. Each person starts with `git fetch origin`, checks out their existing branch, and updates it from `main` before coding:
   - Victor: `git switch feature/core`
   - Peter: `git switch feature/numeric`
   - Cerilo: `git switch feature/dictionary`
   For an existing branch without a local copy, use `git switch --track origin/feature/numeric` (substitute the correct branch).

## Non-overlapping responsibilities

| Member | Files owned tomorrow | Delivery |
|---|---|---|
| Victor | `__main__.py`, `engine.py`, `loaders.py`, integration tests, docs/report | Hook new generators into the CLI, verify User 1 = `123456`, collect consolidated results, validate and merge PRs |
| Peter | `strategies/numeric.py`, `strategies/mixed.py`, `tests/test_numeric_mixed.py` | Numeric-only 3–10 digits (bounded/prioritized), 1–5 digit suffixes, lazy iterator tests and benchmark notes |
| Cerilo | `strategies/dictionary.py`, `tests/test_dictionary.py` | Single/two-word enumeration; bounded/prioritized three-word enumeration; pruning tests and benchmark notes |

**Contract:** generators yield candidate `str` values; no generator hashes or writes files. Candidates must be ASCII lowercase letters/digits only and total length 3–20. The shared `run_experiment(targets, candidates, strategy=..., max_candidates=...)` does hashing, deduplication, matching, and timing. Avoid modifying teammates' files. Changes to the shared interface go through Victor.

## Sprint timetable — December 1 (relative to your chosen start time)

| Time | All hands | Victor | Peter | Cerilo |
|---|---|---|---|---|
| 0:00–0:15 | Clone, run tests, confirm branches and inputs; agree parameters | Verify User 1 locally | Confirm numeric test expectations | Confirm multiword test expectations |
| 0:15–1:15 | Parallel coding | CLI integration, result output/metrics, tests | Numeric and word+digits | Dictionary and 2/3-word generation |
| 1:15–1:35 | First PR/checkpoint | Review and merge the smaller complete PR first | Push PR, tests and examples | Push PR, tests and examples |
| 1:35–2:15 | Integration and finite-length benchmarks | Run combined experiment with explicit bounds | Repair integration issues, document measurements | Repair integration issues, document measurements |
| 2:15–2:45 | Write report concurrently | Architecture, aggregate results and conclusions | Numeric methods/results | Dictionary methods/results |
| 2:45–3:15 | Final integration, ZIP, screenshot/checklist | Package and submission verification | Independent reproduction | Independent report/code review |

**If an attack would take hours or days:** estimate remaining candidates ÷ observed candidates/sec; choose a documented runtime budget and prioritize plausible candidates. Do not let an exhaustive 10-digit or three-word sweep block submission.

## Exact initial local commands
```powershell
py -m pip install -e .
py -m unittest discover -s tests -v
py -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy dictionary
py -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy dictionary --verify-control
py -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy numeric --max-digits 4 --max-candidates 100000
```
The existing CLI initially offers **dictionary and numeric only**; Victor adds `mixed`, `two-word`, and `three-word` selectors when Peter's and Cerilo's modules are ready. **Do not try those selectors before the integration PR lands.** `--show-matches` prints recovered plaintext locally: never paste that output into a public issue or commit.

## Git handoff
```powershell
git status
git add src tests docs
git commit -m "feat: implement assigned strategy"
git push -u origin feature/numeric
```
Substitute the correct branch and include only files actually changed. Open a PR **into `main`**, link the corresponding issue, run tests, and request review. After merge, each teammate runs `git switch main; git pull --ff-only` before final reproduction.

## Report evidence required
- Problem, constraints and instructor-provided input format
- SHA-1 verification and strategy rationale
- Number of hashes recovered (verified), candidates tested, elapsed time, throughput, search bounds
- Comparisons between strategies, infeasible spaces and honest limitations
- Hardware/Python version, exact code commit, reproduction steps, team contributions
- Report names: **Victor Olatunji, Peter Okeke, Cerilo Yousif**
- One team member submits **report + code** in Canvas; confirmation/screenshot of submission

## Final go/no-go checklist (end of December 1)
- [ ] Team access and individual branches confirmed
- [ ] User 1 control SHA-1 verified with `123456`
- [ ] New module tests + all pre-existing tests pass on `main`
- [ ] Every completed strategy accessible in one runner or clearly documented run command
- [ ] Controlled runs record reproducible results (do not claim unmeasured successes)
- [ ] Shared report complete and proofread by all three
- [ ] Code, README, report and needed submission inputs packaged according to professor requirements
- [ ] Private data excluded from public portfolio history; no unintended secrets in commit/CI logs
- [ ] Canvas upload checked no later than **December 2**; exact cutoff time needs Canvas verification

**Portfolio follow-up (after grading):** create a clean synthetic-data public showcase with benchmark charts, a clear architecture explanation, and honest results; do not expose class-provided hashes/passwords or collaborators' private work without consent.
