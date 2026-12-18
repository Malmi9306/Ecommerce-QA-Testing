# Ecommerce-QA-Testing

Manual QA testing of the practice website [automationexercise.com](https://www.automationexercise.com): test plan, test cases, bug reports and screenshots.

## Summary

| Metric | Result |
|---|---|
| Test cases executed | 26 |
| Passed | 20 |
| Failed | 6 |
| Bugs found | 12 |
| Bugs by severity | 1 Critical, 4 High, 4 Medium, 3 Low |

**Environment:** Microsoft Edge 159.0.4402.55, Windows 11 (26H2)

## Areas tested
Signup, Login, Product search, Cart, Checkout and Payment, using valid, invalid and boundary data (negative testing).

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

## Repository contents

| File | Description |
|---|---|
| [`Test_Plan.md`](Test_Plan.md) | Scope, approach, environment, severity levels |
| [`Ecommerce_QA_Testing.xlsx`](Ecommerce_QA_Testing.xlsx) | Summary, Test Cases and Bug Reports sheets |
| [`screenshots/`](screenshots/screenshots) | Evidence for the bugs and test cases |

## Roadmap
- [ ] More test cases (search, cart, signup)
- [ ] API testing with Postman
- [ ] UI automation with Selenium and Python

## Author
Hasini Malmi | [LinkedIn](https://www.linkedin.com/in/hasini-malmi/) | [Medium](https://medium.com/@malash9711)

> All data used in testing is fake. The website is a public practice site.
