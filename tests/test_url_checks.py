import pytest

from tests.url_checks import X_HOSTS, matches_https_host


@pytest.mark.parametrize(
    "url, expected",
    [
        ("https://x.com/saucelabs", True),
        ("https://WWW.Twitter.com/saucelabs", True),
        ("https://example.org/?next=x.com", False),
        ("https://example.org/x.com", False),
        ("https://x.com.example.org/", False),
        ("https://notx.com/", False),
        ("https://x.com@example.org/", False),
        ("http://x.com/", False),
        ("https://x.com:444/", False),
        ("https://[invalid", False),
    ],
)
def test_social_destination(url, expected):
    assert matches_https_host(url, X_HOSTS) is expected
