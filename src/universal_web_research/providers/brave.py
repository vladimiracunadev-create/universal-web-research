import httpx

from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider


class BraveProvider(SearchProvider):
    name = "brave"

    def __init__(self, api_key: str, timeout: float = 12.0) -> None:
        self.api_key = api_key
        self.timeout = timeout

    async def search(self, query: SearchQuery) -> list[SearchResult]:
        headers = {"X-Subscription-Token": self.api_key, "Accept": "application/json"}
        params: dict[str, str | int] = {"q": query.text, "count": min(query.max_results, 20)}
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(
                "https://api.search.brave.com/res/v1/web/search",
                headers=headers,
                params=params,
            )
            response.raise_for_status()
            data = response.json()

        output: list[SearchResult] = []
        for item in data.get("web", {}).get("results", []):
            output.append(
                SearchResult(
                    title=item.get("title", ""),
                    url=item["url"],
                    snippet=item.get("description", ""),
                    provider=self.name,
                )
            )
        return output
