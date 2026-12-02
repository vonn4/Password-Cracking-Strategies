# Solo completion guide — CS426 Network Security

**Owner:** Victor Olatunji  
**Due:** Wednesday, December 2, 2026 (check Canvas for exact time)  
**Repo:** https://github.com/vonn4/Password-Cracking-Strategies  
**Report:** https://docs.google.com/document/d/1iOem-sWrVUP7DagyFfkhNxSMylsDKHlMnNuPYfwPGx4/edit

## 1. Clone in VS Code

Install **Git for Windows**, Python 3.10+ and VS Code's **Python** extension if needed. In VS Code open Terminal → New Terminal:

```powershell
git --version
py --version
git clone https://github.com/vonn4/Password-Cracking-Strategies.git
cd Password-Cracking-Strategies
code .
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
```

If `code .` is not recognized, choose **File → Open Folder** and select `Password-Cracking-Strategies`. If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in subsequent commands. If `py` is missing, try `python`.

## 2. Confirm synthetic test

```powershell
python -m password_strategy_lab --hashes examples/demo_hashes.txt --dictionary examples/demo_words.txt --strategy all --max-candidates 10000
```

Review target count, recovered IDs, per-strategy attempted candidates and elapsed seconds. Do not treat demo results as course results.

## 3. Add instructor inputs locally

Place the provided `passwords.txt` and `dictionary.txt` in `data`. Verify the files exist:

```powershell
Get-ChildItem data
git status --short
```

Neither input should appear as an untracked file in Git status because the `.gitignore` excludes `data/*`.

## 4. Verify the control and run baseline

```powershell
python -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy dictionary --verify-control --output results/dictionary.json
python -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy all --max-candidates 100000 --max-digits 4 --max-suffix-digits 2 --verify-control --output results/baseline.json
```

`--verify-control` confirms that User 1's supplied digest equals SHA1(`123456`); it does not automatically count that control as recovered by a generator. To examine recovered plaintext, use `--show-matches` **only on your local machine**.

## 5. Improve coverage within the remaining time

Start with the baseline. Next run chosen strategies with explicit limits, e.g.:

```powershell
python -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy two-word --max-candidates 1000000 --output results/two-word.json
python -m password_strategy_lab --hashes data/passwords.txt --dictionary data/dictionary.txt --strategy mixed --max-suffix-digits 3 --max-candidates 1000000 --output results/mixed.json
```

Record genuine runtime/throughput. Do **not** leave exhaustive 10-digit or three-word searches running without estimating feasibility. Note that separate commands do not share recovered-state information; aggregate unique matched user IDs when writing the report.

## 6. Final checks

- [ ] Python tests pass on your Windows laptop
- [ ] User 1 SHA-1 control verification passes
- [ ] Every enabled strategy runs without NotImplementedError
- [ ] Results and timings collected from actual course data
- [ ] Final report documents assumptions, strategy design, hardware, throughput and confirmed recovery count
- [ ] Report author/contributions corrected for solo work
- [ ] Submission ZIP contains required code and report, plus any inputs the instructor explicitly requires
- [ ] No course hashes or recovered plaintext committed to Git
- [ ] Canvas upload confirmed before December 2 cutoff

## 7. Save source code changes

```powershell
git status
git add README.md src tests docs
git commit -m "docs: document final solo workflow"
git push origin main
```

Only commit when there are actual source changes. GitHub already contains the starter implementation and new strategies.

**Important:** The report should distinguish tested strategies from exhaustive searches. A bounded run is not evidence that the entire password space was searched.
