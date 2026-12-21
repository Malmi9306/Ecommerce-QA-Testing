# Ecommerce-QA-Testing

QA testing of the practice website [automationexercise.com](https://www.automationexercise.com): manual testing, API testing with Postman, and basic UI automation with Selenium and Python.

📝 **Read the article:** [How I tested this project](https://medium.com/@malash9711/i-tested-an-e-commerce-website-as-a-qa-beginner-heres-what-i-found-9d51184656c5)

## Summary

| Type | Executed | Passed | Failed |
|---|---|---|---|
| Manual test cases | 26 | 20 | 6 |
| API tests (Postman) | 7 | 3 | 4 |
| Automated UI tests (Selenium) | 3 | 3 | 0 |

**Bugs found:** 14 (1 Critical, 4 High, 4 Medium, 5 Low)

**Environment:** Microsoft Edge 159.0.4402.55, Windows 11 (26H2), Postman v11.61.2, Python 3.14 with Selenium 4.55

## Areas tested
- **Manual:** Signup, Login, Product search, Cart, Checkout and Payment, Contact us, using valid, invalid and boundary data (negative testing).
- **API:** products list, brands list and verify login endpoints (valid data, invalid data, missing data and unsupported methods).
- **Automation:** login (wrong and valid credentials) and product search.

## Key findings

| Bug ID | Module | Issue | Severity |
|---|---|---|---|
| BUG-007 | Checkout | Checkout accepts a negative total amount (Rs. -2500) and the order is placed | Critical |
| BUG-006 | Cart | Cart accepts a negative quantity (-5) | High |
| BUG-008 to BUG-010 | Payment | Order placed with a 5-digit card number, 2-digit CVC and an invalid expiry date | High |
| BUG-001, 003, 004 | Signup | Mobile Number and Zipcode have no validation | Medium |
| BUG-011 | Cart | Quantity 0 can be typed and added (total Rs. 0); the limit exists only on the arrows | Medium |
| BUG-002 | Signup | State and City accept numbers only | Low |
| BUG-005 | Search | No message shown when a search returns no results | Low |
| BUG-012 | Contact us | Form is submitted successfully with only an email | Low |
| BUG-014 | API | API returns HTTP 200 for error cases; the real code (405, 404, 400) is only inside the response body. Affects API-002, 005, 006, 007 | Low |
| BUG-013 | API | `GET /api/productsList` returns JSON with `Content-Type: text/html` | Low |

## API testing (Postman)

Seven requests were tested against the endpoints in the site's API list. For each endpoint the status code, response body and message were compared with the documentation.

| ID | Request | Result |
|---|---|---|
| API-001 | GET `/api/productsList` | Pass |
| API-002 | POST `/api/productsList` (unsupported method) | Fail (BUG-014) |
| API-003 | GET `/api/brandsList` | Pass |
| API-004 | POST `/api/verifyLogin` with valid details | Pass |
| API-005 | POST `/api/verifyLogin` with invalid details | Fail (BUG-014) |
| API-006 | POST `/api/verifyLogin` without email | Fail (BUG-014) |
| API-007 | DELETE `/api/verifyLogin` (unsupported method) | Fail (BUG-014) |

## UI automation (Selenium with Python)

| ID | Script | Checks |
|---|---|---|
| AUTO-001 | [`test_login.py`](selenium/test_login.py) | A wrong password shows "Your email or password is incorrect!" |
| AUTO-002 | [`test_login_valid.py`](selenium/test_login_valid.py) | A valid login shows "Logged in as ..." |
| AUTO-003 | [`test_search.py`](selenium/test_search.py) | Searching "top" shows the "Searched Products" heading |

Notes:
- The login test uses a fake test account created on the practice site.
- Known limitation: the search test checks the result heading only. It does not yet verify the product results.

Run a test with: `pip install selenium` then `python test_login.py`

## Repository contents

| File | Description |
|---|---|
| [`Test_Plan.md`](Test_Plan.md) | Scope, approach, environment, severity levels |
| [`Ecommerce_QA_Testing.xlsx`](Ecommerce_QA_Testing.xlsx) | Summary, Test Cases, API Tests, Automated Tests and Bug Reports sheets |
| [`selenium/`](selenium) | Selenium test scripts (Python) |
| [`postman/`](postman) | Postman collection exported as JSON |
| [`screenshots/`](screenshots/screenshots) | Evidence for bugs, API tests and the Selenium run |

## Roadmap
- [x] Manual test cases (26)
- [x] API testing with Postman (7 tests)
- [x] UI automation with Selenium and Python (3 tests)
- [ ] Improve the search test to verify the product results
- [ ] More API and automated test cases

## Author
Hasini Malmi | [LinkedIn](https://www.linkedin.com/in/hasini-malmi/) | [Medium](https://medium.com/@malash9711)

> All data used in testing is fake. The website is a public practice site.
