# Turbo.az — Test Execution Report

**Project:** Independent QA portfolio exercise  
**Application under test:** https://turbo.az/  
**Testing type:** Manual, read-only public website checks  
**Report status:** In progress

> This is an independent portfolio exercise. It is not an official Turbo.az audit and does not imply employment, endorsement, or authorization by Turbo.az. Only publicly accessible pages are considered. No accounts are created, no listings are submitted or edited, and no sellers are contacted.

## 1. Test objective

The objective is to demonstrate a structured manual testing approach by checking selected public website functions, navigation, visible controls, and basic responsive behaviour.

## 2. Test scope

- Public homepage availability and rendering
- Main navigation
- Search area and visible filters
- Public vehicle listing pages
- Browser navigation
- Basic responsive layout
- Empty-search behaviour, where safely available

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
| TC-005 | Open a public vehicle listing | The listing page displays the available vehicle information. | Not recorded yet. | Not Run |
| TC-006 | Use browser Back from a listing | The browser returns to the previous results or page. | Not recorded yet. | Not Run |
| TC-007 | Check responsive layout | Main content and controls remain usable at the tested viewport sizes. | Not recorded yet. | Not Run |
| TC-008 | Check empty-search behaviour, if available | The page handles an empty search clearly and does not show a confusing error. | Not recorded yet. | Not Run |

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

No verified defects are recorded in this report at this time.

## 6. Execution summary

| Metric | Count |
|---|---:|
| Total planned test cases | 8 |
| Passed | 4 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 4 |
| Verified defects | 0 |

Counts will be updated after each test is executed. A test will not be marked as Passed or Failed without an observed result.

## 7. Limitations

This report covers a limited set of public, read-only checks. It does not represent full functional coverage, security testing, performance/load testing, accessibility certification, or an official product audit.
