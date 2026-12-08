from typing import Any

import httpx

from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider


def _plain(value: Any) -> str:
    """Mwmbl returns text as a list of {value, is_bold} segments."""
    if isinstance(value, str):
        return value
    return "".join(str(part.get("value", "")) for part in value or [])


class MwmblProvider(SearchProvider):
    """Independent, non-profit index (https://mwmbl.org). No API key."""

    name = "mwmbl"
    expand = False

    def __init__(self, base_url: str, user_agent: str, timeout: float = 12.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.user_agent = user_agent
        self.timeout = timeout

    async def search(self, query: SearchQuery) -> list[SearchResult]:
        async with httpx.AsyncClient(
            timeout=self.timeout, headers={"User-Agent": self.user_agent}
        ) as client:
            response = await client.get(f"{self.base_url}/api/v1/search/", params={"s": query.text})
            response.raise_for_status()
            data = response.json()

        return [
            SearchResult(
                title=_plain(item.get("title")),
                url=item["url"],
                snippet=_plain(item.get("extract")),
                provider=self.name,
            )
            for item in data
            if str(item.get("url", "")).startswith(("http://", "https://"))
        ][: query.max_results]
