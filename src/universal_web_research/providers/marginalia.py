import httpx

from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider


class MarginaliaProvider(SearchProvider):
    """Independent index of the text-oriented web (https://marginalia.nu).

    The shared ``public`` key is heavily rate limited; HTTP 429 is expected at times.
    """

    name = "marginalia"
    expand = False

    def __init__(self, base_url: str, api_key: str, user_agent: str, timeout: float = 12.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.user_agent = user_agent
        self.timeout = timeout

    async def search(self, query: SearchQuery) -> list[SearchResult]:
        headers = {"API-Key": self.api_key, "User-Agent": self.user_agent}
        params: dict[str, str | int] = {"query": query.text, "count": query.max_results}
        async with httpx.AsyncClient(timeout=self.timeout, headers=headers) as client:
            response = await client.get(f"{self.base_url}/search", params=params)
            response.raise_for_status()
            data = response.json()

        return [
            SearchResult(
                title=item.get("title") or item["url"],
                url=item["url"],
                snippet=item.get("description") or "",
                provider=self.name,
            )
            for item in data.get("results", [])
        ]
