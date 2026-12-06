# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 743353c3be94075db122441eb61bc1c6d7c92591
- Reused lab files, tests and examples: reused the files calculaor.py, 
test_calculator.py and check.sh, run.sh
- Feature branch and PR: coursework, https://github.com/freya-chapman/calculator/pull/6 
- Self-review: pending step 4

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: test_batch_calculator.py/test_process_calculation()
- Expected result and actual failure: I expected the pass  
- Before/fix commits:  hash after fail: 64bdc58d190c57f40d89eda42d058ab39d339e24 hash after pass: 67bd20b437800e8a3148d4e69b5b0d3642dd97df
- Failing/passing local runs:  I ran "git push -u origin courswork" to push my file to main
- Failing/passing CI runs: Failed url: https://github.com/freya-chapman/calculator/actions/runs/46907176569/job/143552439500?pr=6 
passing ural: https://github.com/freya-chapman/calculator/actions/runs/47528933630/job/145701592293
- CI diagnosis: [event, runner, job, failed step and useful log message]
- Cause and implementation fix: I change the batch_calculator so the it can run

## 3. Repeatable checks and local hook

- Common check script: [~h-drive/calculator/check.sh and bash check.sh and .github/workflows/ci.yml]
- Prerequisites and hook installation: #!/bin/sh ./check.sh
- Blocked commit attempt: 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, git commit -m "Test fail pre-commit hook" and working-tree state]
- Permitted commit after the fix: 183764c3a9d36e0bc2c4ff37407eee9c4f4a8a00 and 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
- Hook limitations and independent CI checks: a developer can bypass using git commit --no-verify, someone can disable or delete hooks on thier own computer
hooks aren't automatically copied when someone clones a repository

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: podman build -t batch-calculator -f Dockerfile . image tag: batch-calculator
hash: 278757b325a08f22806299e0989305d8a0d41c68b4b7c1196af8c3661f3444de4
- Input/output transfer: [/normal.cvs normal.expected.csv
- Mixed-run interpretation: podman run --rm -v "$PWD:/app" batch-calculator python batch_runner.py data/mixed.csv mixed.expected.csv
successful run
- Python version and Docker environment: Python version: 3.12.3
                                        Podman 4.93
f90e18444225bed35bd3fc3335ba5e4e9d24ad41

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
