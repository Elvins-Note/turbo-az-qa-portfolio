# Turbo.az — Selenium + Python Automation

**Stack:** Python 3.10+, Selenium 4, pytest  
**Pattern:** Page Object Model-style base page  
**Scope:** Safe, read-only public-page smoke checks

This is an independent portfolio exercise, not an official Turbo.az test suite. It does not log in, create accounts, post listings, contact sellers, submit forms, or change data.

## Setup

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run tests

From this directory:

```bash
pytest -v
```

Default target: `https://turbo.az/`. To use another permitted target, set `BASE_URL`. Set `HEADLESS=true` for headless mode. Selenium Manager resolves the browser driver automatically in typical Selenium 4 setups; compatible Chrome/Chromium is required.

## Project structure

```text
conftest.py
pages/
  base_page.py
tests/
  test_homepage.py
pytest.ini
requirements.txt
```

## Automated checks currently defined

The test module currently contains five checks:

1. Homepage opens on the configured host.
2. The homepage has a non-empty document title.
3. The homepage body becomes visible.
4. The homepage body contains visible text.
5. The homepage contains links with destinations.

These are basic smoke checks. They do not validate search, filters, listing details, or business rules. The tests intentionally avoid guessed CSS selectors; inspect the current UI and add verified stable locators before automating interactive features.

## Continuous integration

GitHub Actions is configured in [selenium-tests.yml](../../.github/workflows/selenium-tests.yml). It runs pytest on pushes affecting this project and supports manual execution through the Actions tab.

An earlier CI run recorded **2 passed** before the test module was expanded to five checks. The current five-test suite needs a fresh workflow run before a five-test CI result can be claimed. See [TEST_EXECUTION.md](TEST_EXECUTION.md) for the status.

A passing smoke test confirms only the checks listed above in that run. It does not prove that all website features work. Website markup, redirects, and access rules may change. No performance, security, or load testing is included.
