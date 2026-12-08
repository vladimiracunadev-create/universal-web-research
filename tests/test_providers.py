from pathlib import Path

import httpx
import pytest

from universal_web_research.config import Settings
from universal_web_research.core.aggregate import SearchAggregator
from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.factory import build_providers
from universal_web_research.providers.marginalia import MarginaliaProvider
from universal_web_research.providers.mock import MockProvider
from universal_web_research.providers.mwmbl import MwmblProvider
from universal_web_research.providers.searxng import SearxngProvider
from universal_web_research.storage.cache import SQLiteCache


def _fake_http(monkeypatch: pytest.MonkeyPatch, payload: object) -> None:
    async def get(self: httpx.AsyncClient, url: str, **kwargs: object) -> httpx.Response:
        return httpx.Response(200, json=payload, request=httpx.Request("GET", url))

    monkeypatch.setattr(httpx.AsyncClient, "get", get)


async def test_mwmbl_joins_text_segments(monkeypatch: pytest.MonkeyPatch) -> None:
    title = [{"value": "async", "is_bold": True}, {"value": "io"}]
    _fake_http(monkeypatch, [{"url": "https://example.com/", "title": title, "extract": []}])
    found = await MwmblProvider("https://mwmbl.test", "t").search(SearchQuery(text="x"))
    assert found[0].title == "asyncio"
    assert found[0].provider == "mwmbl"


@pytest.mark.parametrize(
    "provider",
    [MarginaliaProvider("https://m.test", "public", "t"), SearxngProvider("http://s.test")],
)
async def test_json_providers_parse_results(
    monkeypatch: pytest.MonkeyPatch, provider: MarginaliaProvider | SearxngProvider
) -> None:
    row = {"url": "https://example.com/", "title": "T", "description": "d", "content": "d"}
    _fake_http(monkeypatch, {"results": [row]})
    found = await provider.search(SearchQuery(text="x"))
    assert (found[0].title, found[0].snippet) == ("T", "d")


def test_auto_providers_are_keyless_and_exclude_google() -> None:
    settings = Settings(
        _env_file=None,
        search_providers="auto",
        searxng_url=None,
        brave_api_key=None,
        tavily_api_key=None,
        serper_api_key="k",
    )
    assert [p.name for p in build_providers(settings)] == ["mwmbl", "marginalia"]


async def test_cache_avoids_second_call_and_variants_skip_community(tmp_path: Path) -> None:
    provider = MockProvider([SearchResult(title="A", url="https://a.test/", provider="mock")])
    aggregator = SearchAggregator([provider], cache=SQLiteCache(tmp_path / "c.sqlite3"))
    query = SearchQuery(text="x")
    first, _ = await aggregator.search(query)
    provider.results = []
    second, _ = await aggregator.search(query)
    assert first == second

    provider.expand = False
    assert await aggregator.search(query, expanded=True) == ([], [])
