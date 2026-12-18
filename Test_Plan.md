# Test Plan: Automation Exercise (E-commerce Website)

| | |
|---|---|
| **Project** | E-commerce QA Testing |
| **Application under test** | https://www.automationexercise.com |
| **Prepared by** | Hasini Malmi |
| **Version** | 1.0 |

## 1. Objective
Verify that the main customer flows of the website work correctly, and find defects in input validation and business rules. The site is a public practice website, so no real payments or real customer data are involved.

## 2. Scope

**In scope**
- Signup and Login
- Product search
- Cart (add, remove, quantity)
- Checkout and Payment

**Out of scope (for this round)**
- Performance and load testing
- Security testing
- Mobile and cross-browser testing
- Third-party advertisements shown on the site

**Planned for later rounds**
- API testing with Postman
- UI automation with Selenium and Python

## 3. Test Types
- **Functional testing:** each feature does what is expected.
- **Negative testing:** invalid data is rejected (wrong password, empty fields, invalid card details).
- **Boundary and validation testing:** unusual values (negative quantity, very short numbers).
- **Exploratory testing:** free exploration to find issues not covered by written test cases.

## 4. Test Approach
1. Explore the website and note the main flows.
2. Write test cases with steps, expected result and actual result.
3. Execute the test cases manually and record Pass or Fail.
4. Report every failure as a bug with steps, expected, actual, severity, priority and a screenshot.
5. Summarise results (test cases run, passed, failed, bugs by severity).

## 5. Test Environment
| Item | Value |
|---|---|
| Browser | Microsoft Edge 159.0.4402.55 |
| Operating system | Windows 11 (26H2) |
| Test data | Fake names, emails, addresses and card numbers only |

## 6. Tools
- Microsoft Excel: test cases, bug reports, summary
- Browser developer tools: inspecting pages when needed
- Postman and Selenium with Python: planned

## 7. Severity and Priority

| Severity | Meaning |
|---|---|
| Critical | Breaks core business logic or can cause financial loss |
| High | Major feature accepts clearly invalid data or fails |
| Medium | Validation missing, workaround exists |
| Low | Minor usability issue |

Priority (High / Medium / Low) shows how soon the bug should be fixed.

## 8. Entry and Exit Criteria
**Entry:** the website is reachable and a test account can be created.
**Exit:** all planned test cases are executed, every failure has a bug report, and a summary is prepared.

## 9. Deliverables
- Test Plan (this document)
- Test cases and bug reports (`Ecommerce_QA_Testing.xlsx`)
- Bug screenshots (`screenshots/`)

## 10. Risks and Assumptions
- The website is a shared practice site and may change or be unavailable.
- Advertisements may appear on pages; they are ignored during testing.
- Other users may create data on the same site.
