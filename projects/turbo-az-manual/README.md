# Turbo.az — Manual QA Portfolio Exercise

**Independent learning exercise — not an official audit.**

## Scope
- Public homepage availability and rendering
- Search area and visible filter controls
- Public vehicle listing navigation and details
- Responsive layout observations

## Out of scope
Login, registration, posting/editing listings, messaging sellers, payments, load testing, security scanning, scraping or bulk collection.

## Sample test cases

| ID | Scenario | Steps | Expected result | Type |
|---|---|---|---|---|
| TC-001 | Homepage opens | Open public homepage | Page renders without browser error | Smoke |
| TC-002 | Main navigation | Select a visible navigation link | Corresponding page/section opens | Functional |
| TC-003 | Search area | Inspect search area | Search controls are visible and labelled | UI |
| TC-004 | Filter selection | Select a filter value without submitting a listing | Selected value is reflected in the control | Functional |
| TC-005 | Listing details | Open a public vehicle listing | Listing page displays vehicle information | Functional |
| TC-006 | Browser back | Open a listing, then use Back | Previous page is restored | Navigation |
| TC-007 | Responsive layout | Inspect desktop and mobile viewports | Main content remains usable | Responsive |
| TC-008 | Empty search | Use empty search if supported | Empty state is handled clearly | Negative |

## Bug report template
- **Title:** [Page/feature] concise description
- **Environment:** Browser/version, OS, viewport
- **Preconditions:** Required page/state
- **Steps:** Numbered reproducible steps
- **Expected:** ...
- **Actual:** ...
- **Severity/Priority:** Assess from impact
- **Evidence:** Genuine screenshot/recording
- **Status:** New / Open / Fixed / Retest

## Illustrative examples — not verified defects

### BR-001 — Filter selection is not retained
Steps: select a filter, open a listing, return to results.
Expected: selected filter remains if the product design promises state retention.
Actual: record only if observed.

### BR-002 — Listing image does not load
Steps: open a public listing and observe the image area.
Expected: image loads or a clear fallback appears.
Actual: record only if observed.

Never present illustrative examples as real bugs. Replace them with genuine observations and evidence before reporting.
