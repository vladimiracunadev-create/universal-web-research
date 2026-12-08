from universal_web_research.core.urltools import normalize_url


def test_normalize_url_removes_tracking() -> None:
    value = normalize_url("https://Example.com/page?utm_source=x&a=1#section")
    assert value == "https://example.com/page?a=1"
