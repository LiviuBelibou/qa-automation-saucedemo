import pytest

from tests.url_checks import FACEBOOK_HOSTS, LINKEDIN_HOSTS, X_HOSTS, matches_https_host

from selenium.webdriver.support.ui import WebDriverWait
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


pytestmark = [pytest.mark.selenium, pytest.mark.external]


def test_x_social_link(driver, credentials):
    username, password = credentials

    login_page = LoginPage(driver)
    login_page.login(username, password)

    inventory_page = InventoryPage(driver)

    original_window = driver.current_window_handle
    old_handles = driver.window_handles

    inventory_page.click_x_link()
    inventory_page.switch_to_new_tab(old_handles)
    WebDriverWait(driver, 10).until(
        lambda d: matches_https_host(d.current_url, X_HOSTS)
    )
    assert matches_https_host(driver.current_url, X_HOSTS)

    driver.close()
    driver.switch_to.window(original_window)


def test_facebook_social_link(driver, credentials):
    username, password = credentials

    login_page = LoginPage(driver)
    login_page.login(username, password)

    inventory_page = InventoryPage(driver)

    original_window = driver.current_window_handle
    old_handles = driver.window_handles

    inventory_page.click_facebook_link()
    inventory_page.switch_to_new_tab(old_handles)
    WebDriverWait(driver, 10).until(
        lambda d: matches_https_host(d.current_url, FACEBOOK_HOSTS)
    )
    assert matches_https_host(driver.current_url, FACEBOOK_HOSTS)

    driver.close()
    driver.switch_to.window(original_window)


def test_linkedin_social_link(driver, credentials):
    username, password = credentials

    login_page = LoginPage(driver)
    login_page.login(username, password)

    inventory_page = InventoryPage(driver)

    original_window = driver.current_window_handle
    old_handles = driver.window_handles

    inventory_page.click_linkedin_link()
    inventory_page.switch_to_new_tab(old_handles)
    WebDriverWait(driver, 10).until(
        lambda d: matches_https_host(d.current_url, LINKEDIN_HOSTS)
    )
    assert matches_https_host(driver.current_url, LINKEDIN_HOSTS)

    driver.close()
    driver.switch_to.window(original_window)
