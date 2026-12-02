# Turbo.az — Selenium + Python Automation

**Stack:** Python 3.10+, Selenium 4, pytest  
**Pattern:** Page Object Model  
**Scope:** Safe, read-only public-page smoke checks

Independent portfolio exercise, not an official Turbo.az test suite. It does not log in, create accounts, post listings, contact sellers, submit forms, or change data.

## Setup

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
pytest -v
```

Default target: `https://turbo.az/`. Use another permitted target with `BASE_URL` if needed. Set `HEADLESS=true` for headless mode. Selenium Manager resolves the browser driver automatically in typical Selenium 4 setups; compatible Chrome/Chromium is required.

## Structure

```text
pages/base_page.py
tests/test_homepage.py
conftest.py
pytest.ini
requirements.txt
```

## Included checks
- Public homepage navigation
- Document ready state
- Final URL remains on configured host
- Non-empty document title

The tests intentionally avoid guessed CSS selectors. Inspect the current UI manually and add verified stable locators before automating search and filters.

## Latest automated execution

**Date:** 2026-12-02  
**Platform:** GitHub Actions — Ubuntu (Linux)  
**Python:** 3.12.16  
**pytest:** 8.4.2  
**Mode:** Headless

| Test | Result |
|---|---|
| `test_homepage_opens_on_configured_host` | Passed |
| `test_homepage_has_document_title` | Passed |

**Summary:** 2 passed, 0 failed, 16.63 seconds.

See the [detailed execution report](TEST_EXECUTION.md) and [GitHub Actions runs](https://github.com/Elvins-Note/turbo-az-qa-portfolio/actions).

A passing smoke test confirms only the checks listed above in this CI run; it does not prove all website features work. Website markup, redirects and access rules may change. No performance, security or load testing is included.
