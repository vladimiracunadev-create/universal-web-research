from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider


class MockProvider(SearchProvider):
    name = "mock"

    def __init__(self, results: list[SearchResult] | None = None) -> None:
        self.results = results or []

    async def search(self, query: SearchQuery) -> list[SearchResult]:
        return self.results[: query.max_results]
