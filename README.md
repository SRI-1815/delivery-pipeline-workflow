# delivery-pipeline-workflow
DevOps Internship Task 01

## Task 2 - Build CI Tests

### What I did
- Added lint + test gates using GitHub Actions (`.github/workflows/ci.yml`)
- `validate.py` checks: header, run_id format (RUN-0001), stage, status, duration >= 0, version format, duplicate + missing values
- `test_validate.py` has 5 tests: normal PASS, empty FAIL, missing file FAIL, constraint violation FAIL, duplicate FAIL

### Assumptions / Decisions
- Stage allowed: processing, shipped, complete, received (from practice-data.csv)
- Status allowed: pending, open, closed
- duration_seconds must be integer >= 0, missing values are NOT silently replaced
- Version format: `Version 1` to `Version 9`

### Validation Evidence
- See `validation-template.csv` for Input / Expected / Observed / Verdict
- GitHub Actions: CI green tick, all 5 tests passed, `python validate.py practice-data.csv` -> PASS

### How to reproduce
