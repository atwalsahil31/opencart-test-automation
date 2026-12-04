import pytest

from pages.account_pages import AccountPage, LoginPage, RegisterPage


@pytest.mark.account
def test_tc13_register_new_customer(driver, base_url, new_customer):
    page = RegisterPage(driver, base_url).open()
    page.register(new_customer)
    assert "Your Account Has Been Created" in page.wait_for_success()


@pytest.mark.account
def test_tc14_register_requires_privacy_agreement(driver, base_url, new_customer):
    page = RegisterPage(driver, base_url).open()
    page.register(new_customer, agree=False)
    assert "Privacy Policy" in page.error_message()


@pytest.mark.account
def test_tc15_register_rejects_invalid_email(driver, base_url, new_customer):
    page = RegisterPage(driver, base_url).open()
    page.register({**new_customer, "email": "not-an-email"})
    # The e-mail input is type="email", so the browser blocks submission itself.
    assert page.email_validation_message() != ""
    assert "account/register" in driver.current_url


@pytest.mark.account
def test_tc16_register_rejects_duplicate_email(driver, base_url, new_customer):
    RegisterPage(driver, base_url).open().register(new_customer)
    RegisterPage(driver, base_url).wait_for_success()
    AccountPage(driver, base_url).logout()
    page = RegisterPage(driver, base_url).open()
    page.register(new_customer)
    assert "already registered" in page.error_message()


@pytest.mark.account
def test_tc17_login_logout_round_trip(driver, base_url, new_customer):
    RegisterPage(driver, base_url).open().register(new_customer)
    RegisterPage(driver, base_url).wait_for_success()
    assert "Account Logout" in AccountPage(driver, base_url).logout()

    LoginPage(driver, base_url).open().login(new_customer["email"], new_customer["password"])
    headings = AccountPage(driver, base_url).wait_until_loaded()
    assert "My Account" in headings


@pytest.mark.account
def test_tc18_login_with_wrong_password_is_rejected(driver, base_url):
    page = LoginPage(driver, base_url).open()
    page.login("nobody@example.com", "wrong-password")
    assert "No match for E-Mail Address and/or Password" in page.error_message()
