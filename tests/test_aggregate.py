import pytest

from universal_web_research.core.aggregate import SearchAggregator
from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.mock import MockProvider


@pytest.mark.asyncio
async def test_aggregator_deduplicates_urls() -> None:
    results = [
        SearchResult(
            title="A",
            url="https://example.com/a?utm_source=test",
            provider="mock",
        ),
        SearchResult(
            title="A2",
            url="https://example.com/a",
            provider="mock",
        ),
    ]
    found, warnings = await SearchAggregator([MockProvider(results)]).search(
        SearchQuery(text="x", max_results=10)
    )
    assert len(found) == 1
    assert warnings == []
