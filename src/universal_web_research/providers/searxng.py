import httpx

from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider


class SearxngProvider(SearchProvider):
    """Your own SearXNG instance. It must have the ``json`` format enabled."""

    name = "searxng"
    expand = False

    def __init__(self, base_url: str, timeout: float = 12.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def search(self, query: SearchQuery) -> list[SearchResult]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(
                f"{self.base_url}/search", params={"q": query.text, "format": "json"}
            )
            response.raise_for_status()
            data = response.json()

        return [
            SearchResult(
                title=item.get("title") or item["url"],
                url=item["url"],
                snippet=item.get("content") or "",
                provider=self.name,
            )
            for item in data.get("results", [])
            if str(item.get("url", "")).startswith(("http://", "https://"))
        ][: query.max_results]
