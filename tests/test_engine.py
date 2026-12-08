from universal_web_research.core.aggregate import SearchAggregator
from universal_web_research.extract.extractor import UniversalExtractor
from universal_web_research.fetch.fetcher import SafeFetcher
from universal_web_research.models import FetchedDocument, ResearchRequest, SearchResult
from universal_web_research.providers.mock import MockProvider
from universal_web_research.research.engine import ResearchEngine


class BrokenFetcher(SafeFetcher):
    async def fetch(self, url: str) -> FetchedDocument:
        raise PermissionError("blocked")


async def test_failed_download_keeps_snippet_labelled_as_such() -> None:
    result = SearchResult(
        title="Docker", url="https://a.test/", snippet="docker text", provider="mock"
    )
    engine = ResearchEngine(
        SearchAggregator([MockProvider([result])]),
        BrokenFetcher(user_agent="t", timeout=1, max_bytes=1000),
        UniversalExtractor(),
    )
    response = await engine.research(ResearchRequest(query="docker", depth="quick"))
    assert [s.evidence for s in response.sources] == ["snippet"]
    assert response.warnings == ["Fetch failed (PermissionError): https://a.test/"]
