import pytest

from tests.url_checks import X_HOSTS, matches_https_host

from playwright_pages.inventory_page import PlaywrightInventoryPage
from playwright_pages.login_page import PlaywrightLoginPage


pytestmark = [pytest.mark.playwright, pytest.mark.external]


def test_playwright_social_link(page, credentials):
    username, password = credentials

    login_page = PlaywrightLoginPage(page)
    login_page.login(username, password)

    inventory_page = PlaywrightInventoryPage(page)
    new_page = inventory_page.click_x_link()
    new_page.wait_for_url(
        lambda url: matches_https_host(url, X_HOSTS), wait_until="commit"
    )
    assert matches_https_host(new_page.url, X_HOSTS)
