# Turbo.az — Manual QA Portfolio Exercise

**Project type:** Independent manual testing practice  
**Application:** [https://turbo.az/](https://turbo.az/)  
**Execution details:** See the [Test Execution Report](TEST_EXECUTION.md).

> This is an independent portfolio exercise. It is not an official Turbo.az audit and does not imply employment, endorsement, or authorization by Turbo.az.

## Project Objective

The purpose of this project is to demonstrate a structured manual testing approach: identifying test scenarios, defining expected results, documenting observations, and reporting reproducible defects.

## Scope of Testing

The planned checks focus on publicly accessible website functionality:

- Homepage availability and page rendering
- Main navigation
- Search area and visible filter controls
- Public vehicle listing navigation and details
- Browser Back navigation
- Basic responsive layout
- Empty-search behaviour
- Negative validation and no-results scenarios using public search controls

## Out of Scope

The following activities are intentionally excluded:

- Login and registration
- Creating, editing, or submitting vehicle listings
- Messaging or contacting sellers
- Payments or other transactions
- Load or stress testing
- Security scanning or penetration testing
- Scraping or bulk data collection

## Sample Test Cases

| ID | Test scenario | Expected result | Test type |
|---|---|---|---|
| TC-001 | Open the homepage | The homepage loads without a browser error and the main content is visible. | Smoke |
| TC-002 | Use a main navigation link | The selected link opens the relevant page or section. | Functional |
| TC-003 | Inspect the search area | Search controls are visible and understandable. | UI |
| TC-004 | Select a visible filter | The selected value is displayed in the relevant control. | Functional |
| TC-005 | Open a public vehicle listing | The listing page displays the available vehicle information. | Functional |
| TC-006 | Use browser Back from a listing | The browser returns to the previous results or page. | Navigation |
| TC-007 | Check responsive layout | Main content and controls remain usable at the tested viewport sizes. | Responsive |
| TC-008 | Submit search with no criteria, if available | The page handles an empty search clearly and does not show a confusing error. | Negative |
| TC-009 | Enter a minimum price greater than the maximum price | The interface prevents or clearly handles the invalid price range; it must not silently present it as a valid range. | Negative |
| TC-010 | Enter non-numeric text in a price field, if accepted by the control | Invalid input is rejected or clearly validated; the page does not crash. | Negative |
| TC-011 | Apply a combination of filters that returns no listings | A clear no-results state is displayed, without a broken page or misleading results. | Negative |
| TC-012 | Clear or reset selected search filters, if the control is available | Selected filter values are cleared and the search form returns to its default state. | Negative |

Detailed steps, actual results, and execution statuses are tracked in the [Test Execution Report](TEST_EXECUTION.md). Tests remain **Not Run** until they have actually been executed and their outcomes recorded.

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

See [TEST_EXECUTION.md](TEST_EXECUTION.md) for the test execution log and current status summary.
