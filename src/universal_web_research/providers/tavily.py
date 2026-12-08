import httpx

from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider


class TavilyProvider(SearchProvider):
    name = "tavily"

    def __init__(self, api_key: str, timeout: float = 12.0) -> None:
        self.api_key = api_key
        self.timeout = timeout

    async def search(self, query: SearchQuery) -> list[SearchResult]:
        payload = {
            "api_key": self.api_key,
            "query": query.text,
            "max_results": query.max_results,
            "search_depth": "basic",
            "include_answer": False,
        }
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post("https://api.tavily.com/search", json=payload)
            response.raise_for_status()
            data = response.json()

        return [
            SearchResult(
                title=item.get("title", ""),
                url=item["url"],
                snippet=item.get("content", ""),
                provider=self.name,
            )
            for item in data.get("results", [])
        ]
