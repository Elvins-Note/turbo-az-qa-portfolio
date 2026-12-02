# Turbo.az — Manual QA Portfolio Exercise

**Project type:** Independent manual testing practice  
**Application:** [https://turbo.az/](https://turbo.az/)  
**Execution details:** See the [Test Execution Report](TEST_EXECUTION.md).

> This is an independent portfolio exercise. It is not an official Turbo.az audit and does not imply employment, endorsement, or authorization by Turbo.az.

## Project Objective

The purpose of this project is to demonstrate a structured manual testing approach: identifying test scenarios, defining expected results, documenting observations, and reporting reproducible defects.

## Scope of Testing

The checks focused on publicly accessible website functionality:

- Homepage availability and page rendering
- Main navigation
- Search area and visible filter controls
- Public vehicle listing navigation and details
- Browser Back navigation
- Basic responsive layout
- Empty-search behaviour
- Negative validation and no-results scenarios using public search controls
- Clearing or resetting selected search filters

## Out of Scope

The following activities were intentionally excluded:

- Login and registration
- Creating, editing, or submitting vehicle listings
- Messaging or contacting sellers
- Payments or other transactions
- Load or stress testing
- Security scanning or penetration testing
- Scraping or bulk data collection

## Test Cases

| ID | Test scenario | Expected result | Test type | Execution status |
|---|---|---|---|---|
| TC-001 | Open the homepage | The homepage loads without a browser error and the main content is visible. | Smoke | Passed |
| TC-002 | Use a main navigation link | The selected link opens the relevant page or section. | Functional | Passed |
| TC-003 | Inspect the search area | Search controls are visible and understandable. | UI | Passed |
| TC-004 | Select a visible filter | The selected value is displayed in the relevant control. | Functional | Passed |
| TC-005 | Open a public vehicle listing | The listing page displays the available vehicle information. | Functional | Passed |
| TC-006 | Use browser Back from a listing | The browser returns to the previous results or page. | Navigation | Passed |
| TC-007 | Check responsive layout | Main content and controls remain usable at the tested viewport sizes. | Responsive | Passed |
| TC-008 | Submit search with no criteria, if available | The page handles an empty search clearly and does not show a confusing error. | Negative | Passed |
| TC-009 | Enter a minimum price greater than the maximum price | The interface prevents or clearly handles the invalid price range; it must not silently present it as a valid range. | Negative | Passed |
| TC-010 | Enter non-numeric text in a price field, if accepted by the control | Invalid input is rejected or clearly validated; the page does not crash. | Negative | Passed |
| TC-011 | Apply a combination of filters that returns no listings | A clear no-results state is displayed, without a broken page or misleading results. | Negative | Passed |
| TC-012 | Clear or reset selected search filters, if the control is available | Selected filter values are cleared and the search form returns to its default state. | Negative | Passed |

## Execution Summary

| Metric | Result |
|---|---:|
| Planned test cases | 12 |
| Passed | 12 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
| Verified defects | 0 |

All 12 planned test cases were executed. The statuses and user-confirmed observations are documented in the [Test Execution Report](TEST_EXECUTION.md).

## Bug Report Template

When a reproducible issue is observed, document it using the following structure:

- **Title:** A short description of the issue
- **Environment:** Browser and version, operating system, viewport
- **Preconditions:** Required page or state before testing
- **Steps to Reproduce:** Clear, numbered steps
- **Expected Result:** What should happen
- **Actual Result:** What happened during the test
- **Severity / Priority:** Based on user impact and urgency
- **Evidence:** Genuine screenshot or recording
- **Status:** New / Open / Fixed / Retest

## Illustrative Examples — Not Verified Defects

The examples below explain how a defect report might be structured. They are **not confirmed issues** and must not be treated as actual findings.

### BR-001 — Filter Selection Is Not Retained

- **Scenario:** Select a filter, open a listing, and return to the results page.
- **Expected result:** The selected filter remains applied if state retention is part of the intended design.
- **Actual result:** To be recorded only if this behaviour is observed.

### BR-002 — Listing Image Does Not Load

- **Scenario:** Open a public vehicle listing and inspect the image area.
- **Expected result:** The image loads, or a clear fallback is displayed.
- **Actual result:** To be recorded only if this behaviour is observed.

## Test Evidence and Reporting

Only personally observed results should be marked as Passed or Failed. Screenshots and other evidence should be added only after the corresponding test has been executed.

See [TEST_EXECUTION.md](TEST_EXECUTION.md) for the detailed execution log, user-confirmed actual results, and test environment information.
