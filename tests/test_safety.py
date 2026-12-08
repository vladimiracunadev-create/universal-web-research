import pytest

from universal_web_research.fetch.safety import UnsafeUrlError, validate_public_http_url


@pytest.mark.parametrize(
    "url",
    [
        "http://127.0.0.1/",
        "http://localhost/",
        "ftp://example.com/file",
        "http://100.64.0.1/",
        "http://169.254.169.254/",
    ],
)
def test_private_or_unsupported_urls_are_blocked(url: str) -> None:
    with pytest.raises(UnsafeUrlError):
        validate_public_http_url(url)
