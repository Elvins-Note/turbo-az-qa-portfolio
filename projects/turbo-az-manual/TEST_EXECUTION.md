# Turbo.az — Test Execution Report

**Project:** Independent QA portfolio exercise  
**Application under test:** https://turbo.az/  
**Testing type:** Manual, read-only public website checks  
**Report status:** Completed

> This is an independent portfolio exercise. It is not an official Turbo.az audit and does not imply employment, endorsement, or authorization by Turbo.az. Only publicly accessible pages are considered. No accounts are created, no listings are submitted or edited, and no sellers are contacted.

## 1. Test objective

The objective is to demonstrate a structured manual testing approach by checking selected public website functions, navigation, visible controls, negative input handling, and basic responsive behaviour.

## 2. Test scope

- Public homepage availability and rendering
- Main navigation
- Search area and visible filters
- Public vehicle listing pages
- Browser navigation
- Basic responsive layout
- Empty-search behaviour, where safely available
- Negative price validation and no-results handling using public search controls

## 3. Test environment

| Item | Value |
|---|---|
| Application | https://turbo.az/ |
| Browser | To be recorded during execution |
| Browser version | To be recorded during execution |
| Operating system | To be recorded during execution |
| Viewport | To be recorded during execution |
| Execution date | 2026-12-02 |

## 4. Test cases and execution status

**Status definitions**
- **Not Run:** The test has not yet been executed.
- **Passed:** The observed result matches the expected result.
- **Failed:** The observed result does not match the expected result and is reproducible.
- **Blocked:** The test could not be completed because of an environment or access issue.
- **Not Applicable:** The scenario is not available in the current public interface.

| Test ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-001 | Open the homepage | Homepage loads without a browser error and the main content is visible. | User-confirmed: the homepage opened successfully. No additional observations reported. | Passed |
| TC-002 | Use a main navigation link | The selected link opens the relevant page or section. | User-confirmed: the selected main navigation link opened the corresponding page successfully. No additional observations reported. | Passed |
| TC-003 | Inspect the search area | Search controls are visible and understandable. | User-confirmed: the search area and its visible controls were clear and accessible. No additional observations reported. | Passed |
| TC-004 | Select a visible filter | The selected value is displayed in the relevant control. | User-confirmed: a vehicle make filter was selected successfully and the selected value appeared in the corresponding field. No additional observations reported. | Passed |
| TC-005 | Open a public vehicle listing | The listing page displays the available vehicle information. | User-confirmed: a public vehicle listing opened successfully. No additional observations reported. | Passed |
| TC-006 | Use browser Back from a listing | The browser returns to the previous results or page. | User-confirmed: browser Back returned to the previous page successfully. No additional observations reported. | Passed |
| TC-007 | Check responsive layout | Main content and controls remain usable at the tested viewport sizes. | User-confirmed: the website layout remained usable in the tested mobile viewport. No additional observations reported. | Passed |
| TC-008 | Submit search with no criteria, if available | The page handles an empty search clearly and does not show a confusing error. | User-confirmed: submitting the search without selecting any criteria was handled successfully. No additional observations reported. | Passed |
| TC-009 | Enter a minimum price greater than the maximum price | The interface prevents or clearly handles the invalid price range; it must not silently present it as a valid range. | User-confirmed: the invalid minimum/maximum price range was handled as expected. No additional observations reported. | Passed |
| TC-010 | Enter non-numeric text in a price field, if accepted by the control | Invalid input is rejected or clearly validated; the page does not crash. | User-confirmed: non-numeric price input was handled as expected. No additional observations reported. | Passed |
| TC-011 | Apply a filter combination that returns no listings | A clear no-results state is displayed, without a broken page or misleading results. | User-confirmed: the no-results filter combination was handled as expected. No additional observations reported. | Passed |
| TC-012 | Clear or reset selected search filters, if the control is available | Selected filter values are cleared and the search form returns to its default state. | User-confirmed: selected search filters were cleared as expected. No additional observations reported. | Passed |

## 5. Defect reporting

A defect will be reported only after it has been observed and can be reproduced. Each report should include:
- A concise title
- Browser, operating system, and viewport
- Preconditions
- Reproducible steps
- Expected result
- Actual result
- Severity and priority
- Screenshot or other genuine evidence

No verified defects were identified during these 12 user-confirmed test cases.

## 6. Execution summary

| Metric | Count |
|---|---:|
| Total planned test cases | 12 |
| Passed | 12 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
| Verified defects | 0 |

All 12 planned test cases have been executed and recorded based on user-confirmed observations.

## 7. Limitations

This report covers a limited set of public, read-only checks. It does not represent full functional coverage, security testing, performance/load testing, accessibility certification, or an official product audit.
