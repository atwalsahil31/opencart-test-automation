# Test plan: OpenCart storefront (automated UI suite)

## Scope
Customer-facing storefront of OpenCart 4.0.2.3 with the default theme and demo catalogue.

| In scope | Out of scope |
|---|---|
| Home page, navigation menu | Admin panel |
| Product search | Payment gateways and real orders |
| Product page, add to cart | Shipping-rate calculation |
| Category browsing, sorting, currency switch | Order placement after checkout entry |
| Product comparison, wish list | |
| Cart: list, update quantity, remove | Performance and load testing |
| Account: register, login, logout, validation | Security testing |

## Approach
- **Tool stack:** Python, Selenium WebDriver 4, pytest, pytest-html.
- **Design:** Page Object Model. Each page class in `pages/` owns its locators and actions, and tests in `tests/` only describe behaviour.
- **Independence:** every test opens a new browser session and generates its own customer data, so tests can run in any order.
- **Waits:** explicit waits only (no fixed sleeps), so tests don't break on AJAX updates in the cart and alerts.
- **Evidence:** an HTML report on every run, plus a screenshot of the page at the moment of any failure.

## Environment
GitHub Actions on `ubuntu-latest`: MySQL 8.0 service, PHP 8.2 built-in server, a fresh OpenCart install with demo data, headless Chrome.
Locally: any OpenCart 4.0.x storefront, passed with `--base-url`.

## Entry / exit criteria
- **Entry:** the storefront home page responds and shows the store name.
- **Exit:** all test cases in [test-cases.md](test-cases.md) pass on the CI run for the commit.

## Risks
- Selectors are tied to the default OpenCart 4.0 theme. A custom theme needs page-object updates.
- Tests depend on the demo catalogue (MacBook, iPhone).
