# CS426 final project — one-device completion guide

**Team members:** Victor Olatunji, Peter Okeke, Cerilo Yousif  
**Current implementer/operator:** Victor Olatunji, on one Windows laptop.  
**Deadline:** December 2, 2026; verify exact Canvas cutoff.  
**Repo:** https://github.com/vonn4/Password-Cracking-Strategies  
**Final report:** instructor-only Google Doc (not linked from this public repository)
**Verified final recovery:** 16/20 (80%); unresolved IDs 7, 12, 16, 20.

**This repository is public. Keep the instructor-only report and recovered plaintexts out of GitHub.**

This remains a team project. A single device is used for rapid implementation and experiments. Do not claim code, testing, or writing was done by another member unless that member actually contributed.

## Step 1 — Open the project in VS Code

Open Terminal → New Terminal (PowerShell) in VS Code.

```powershell
git --version
py --version
git clone https://github.com/vonn4/Password-Cracking-Strategies.git
cd Password-Cracking-Strategies
code .
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

If the repository is already cloned, open its folder, run `git pull --ff-only origin main`, and continue with the virtual-environment commands. If `code .` fails, use VS Code File → Open Folder. If `py` fails, try `python` and install Python if needed.

## Step 2 — Synthetic baseline

```powershell
.\.venv\Scripts\python.exe -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy all --max-candidates 10000
```

Check that the program prints JSON and finishes normally. Synthetic results are not the coursework recovery total.

## Step 3 — Local instructor inputs

Copy the professor-provided `passwords.txt` and `dictionary.txt` into `data\`. They are deliberately Git-ignored.

```powershell
Get-ChildItem data
git status --short
```

## Step 4 — SHA-1 control and real bounded run

```powershell
.\.venv\Scripts\python.exe -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy dictionary --verify-control --output results/dictionary.json

.\.venv\Scripts\python.exe -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy all --max-candidates 200000 --max-digits 4 --max-suffix-digits 2 --verify-control --output results/baseline.json
```

A verified User 1 control does not automatically count as recovered by a generator. Record the distinct user IDs actually recovered. The combined all-strategy command avoids recounting recovered targets within its own run.

## Step 5 — Targeted expansions, only when runtime permits

```powershell
.\.venv\Scripts\python.exe -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy two-word --max-candidates 1000000 --output results/two-word.json
.\.venv\Scripts\python.exe -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy mixed --max-candidates 1000000 --max-suffix-digits 3 --output results/mixed.json
```

These separate runs may overlap previously recovered IDs. Deduplicate results before reporting an overall recovery count. Never assume a bounded search is exhaustive. Avoid full ten-digit and three-word sweeps without checking feasibility.

## Recorded final experiments

Verified unique recovery: **16/20**. Expanded numeric search up to 9 digits recovered IDs 1, 2, 3, 5, 8; the word-plus-five-digit search recovered IDs 4, 9, 11, 17, 18; single dictionary recovered IDs 6, 10, 13; two-word search recovered IDs 6, 14, 15, 19. Deduplicate User 6. Several capped three-word, two-word-plus-digit, and ten-digit sample searches produced no additional recovery; do not label these exhaustive. Experiment metrics and limitations are in the final report. The results are **documented measurements** from the user's Windows laptop, not synthetic demonstrations.

## Step 6 — Report and Canvas

Use the final instructor-only Google Doc. Include all three members on the title page, note that implementation and experimental execution occurred on Victor's device, and record actual contributions accurately. Include problem statement, instructor constraints, implementation, attack ordering, hash validation, experiment settings, measured results, comparison, limitations, and conclusion.

Save/export the report in the required format, package required code and inputs according to the professor's instructions, verify the final archive, and submit to Canvas before the exact deadline.

## Completion checks

- [ ] Cloned, installed, and tested on the Windows laptop
- [ ] Course files placed locally and SHA-1 User 1 control verified
- [ ] Five strategies finish their bounded experiments
- [ ] Measured recovered IDs, attempt counts, and timings recorded
- [ ] Three team names present; contributions accurately represented
- [ ] Code, results evidence, and final report packaged
- [ ] Canvas submission confirmed
- [ ] Course hashes and recovered plaintext not published or committed
