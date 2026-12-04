import os
import uuid
from pathlib import Path

import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--base-url", default=os.getenv("OPENCART_URL", "http://localhost:8080/"),
                     help="Storefront URL of the OpenCart instance under test")
    parser.addoption("--headed", action="store_true", help="Show the browser window")


@pytest.fixture(scope="session")
def base_url(request):
    url = request.config.getoption("--base-url")
    return url if url.endswith("/") else url + "/"


@pytest.fixture
def driver(request):
    opts = webdriver.ChromeOptions()
    if not request.config.getoption("--headed"):
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1366,900")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    drv = webdriver.Chrome(options=opts)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture
def new_customer():
    """Unique customer data so registration tests never collide."""
    tag = uuid.uuid4().hex[:10]
    return {
        "firstname": "Test",
        "lastname": "Customer",
        "email": f"qa.{tag}@example.com",
        "password": f"Pw-{tag}",
    }


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot when a test fails, for the HTML report and CI artifacts."""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed and "driver" in item.fixturenames:
        drv = item.funcargs["driver"]
        out = Path("reports/screenshots")
        out.mkdir(parents=True, exist_ok=True)
        drv.save_screenshot(str(out / f"{item.name}.png"))
