# SWYNEX – Build CI Tests

## Objective
Implement automated linting and testing using GitHub Actions to validate sample build records.

## Tools Used
- Python 3.12
- Pytest
- Ruff
- GitHub Actions

## Repository Structure
- `data/` – Synthetic CSV and JSON input files.
- `src/` – Validation logic.
- `tests/` – Automated validation tests.
- `reports/` – Validation results.
- `.github/workflows/` – CI workflow configuration.

## Validation Rules
- Required fields: run_id, stage, status, duration_seconds, version.
- Required fields must not be empty.
- run_id values must be unique.
- duration_seconds must be a positive number.

## Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| T01 | Normal input | Valid record accepted |
| T02 | Missing or empty input | Missing field detected |
| T03 | Constraint violation | Negative duration rejected |

## Setup and Execution

Install dependencies:

`pip install -r requirements.txt`

Run lint:

`ruff check src tests`

Run tests:

`python -m pytest -v`

## CI Workflow
GitHub Actions automatically runs linting and tests on every push and pull request to the main branch.

## Assumptions and Limitations
- All input data is synthetic.
- Duration is expected to be positive.
- Stage and status values are not restricted to predefined values.
- Tests run in GitHub-hosted Ubuntu environments.
- This project is intended for practice and does not connect to production systems.

## Result
Linting and automated tests completed successfully in GitHub Actions.
