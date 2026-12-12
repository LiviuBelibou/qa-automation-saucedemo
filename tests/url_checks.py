from urllib.parse import urlsplit


X_HOSTS = ("x.com", "www.x.com", "twitter.com", "www.twitter.com")
FACEBOOK_HOSTS = ("facebook.com", "www.facebook.com")
LINKEDIN_HOSTS = ("linkedin.com", "www.linkedin.com")


def matches_https_host(url: str, hosts: tuple[str, ...]) -> bool:
    """Match the entire HTTPS authority, excluding credentials and custom ports."""
    try:
        parts = urlsplit(url)
    except ValueError:
        return False
    return parts.scheme == "https" and parts.netloc.lower() in hosts
