# OpenCart Test Automation

[![UI tests](https://github.com/atwalsahil31/opencart-test-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/atwalsahil31/opencart-test-automation/actions/workflows/tests.yml)

An automated UI test suite for the **OpenCart** e-commerce storefront, written in **Python + Selenium WebDriver + pytest** with the Page Object Model.

On every push, GitHub Actions installs a fresh OpenCart 4.0.2.3 store with demo data (PHP 8.2 + MySQL 8.0), then runs the suite in headless Chrome. The badge above shows the result of the latest run.

> **About this project:** I did manual testing of an OpenCart site as a Graduate Engineer Trainee (2021–22), writing test plans and test cases in Jira and Excel. Those artifacts belong to that engagement and aren't published here. This repository is a **new project (December 2026)** that automates the same kinds of storefront checks against a public OpenCart release.

## What is covered

26 test cases across the main customer journeys. Full table: [docs/test-cases.md](docs/test-cases.md). Scope and approach: [docs/test-plan.md](docs/test-plan.md).

| Area | Checks |
|---|---|
| Home | page loads, featured products, category menu |
| Search | header search, case-insensitivity, no-result message |
| Product & cart | product details, add to cart, quantity update, remove, empty cart |
| Account | register, privacy-policy and email validation, duplicate email, login/logout, wrong password |
| Catalog | category page, sort by price and by name, currency switch to Euro, product comparison |
| Wishlist & checkout | guest wishlist prompt, customer wishlist, checkout entry with guest/register options |

## Project layout

```
pages/        Page objects: locators + actions for each storefront page
tests/        pytest tests, one file per area (IDs match docs/test-cases.md)
conftest.py   Browser fixture, --base-url option, screenshot on failure
docs/         Test plan and test-case specification
.github/      CI: OpenCart install + Selenium run, HTML report as artifact
```

## Run locally

Requires Python 3.10+, Google Chrome and an OpenCart 4.0.x storefront with the demo data.

```bash
pip install -r requirements.txt
pytest --base-url http://localhost:8080/          # headless
pytest --base-url http://localhost:8080/ --headed # watch the browser
pytest -m cart                                    # one area only (smoke, search, cart, catalog, account, checkout)
```

An HTML report is written to `reports/report.html`, with screenshots of any failures in `reports/screenshots/`.

## License

MIT, see [LICENSE](LICENSE).

## Tech

Python · Selenium 4 · pytest · pytest-html · GitHub Actions · OpenCart 4 · PHP 8.2 · MySQL 8
