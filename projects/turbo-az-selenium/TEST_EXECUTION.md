# Selenium — Test Execution Notes

**Project:** Turbo.az Selenium + Python smoke checks  
**Framework:** pytest + Selenium WebDriver  
**CI workflow:** [Selenium Smoke Tests](../../.github/workflows/selenium-tests.yml)

## Current test suite

The current source file defines five smoke tests:

- Homepage opens on the configured host
- Homepage document title is not empty
- Homepage body is visible
- Homepage body contains visible text
- Homepage contains links with destinations

## Execution status

An earlier GitHub Actions run documented in the project README executed two tests and reported **2 passed, 0 failed**. The test module was subsequently expanded to five test functions.

**Current five-test suite status: pending fresh CI execution.**

Do not interpret the earlier two-test result as proof that the current five-test suite has passed. After the next successful workflow run, update this report with the actual run date, Python version, test count, pass/fail totals, and a link to the run.

## Run locally

From `projects/turbo-az-selenium`:

```bash
pip install -r requirements.txt
pytest -v
```

For a headless run:

```bash
HEADLESS=true pytest -v
```
