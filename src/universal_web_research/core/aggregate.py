import asyncio
from itertools import chain, zip_longest

import httpx

from universal_web_research.core.urltools import normalize_url
from universal_web_research.models import SearchQuery, SearchResult
from universal_web_research.providers.base import SearchProvider
from universal_web_research.storage.cache import SQLiteCache


class SearchAggregator:
    def __init__(
        self,
        providers: list[SearchProvider],
        cache: SQLiteCache | None = None,
        cache_ttl_seconds: int = 3600,
    ) -> None:
        self.providers = providers
        self.cache = cache
        self.cache_ttl_seconds = cache_ttl_seconds

    async def search(
        self, query: SearchQuery, *, expanded: bool = False
    ) -> tuple[list[SearchResult], list[str]]:
        """Query every provider. ``expanded`` marks a planner variant of the question."""
        if not self.providers:
            return [], ["No search providers are configured."]

        providers = [p for p in self.providers if p.expand or not expanded]
        responses = await asyncio.gather(
            *(self._cached(p, query) for p in providers), return_exceptions=True
        )

        batches: list[list[SearchResult]] = []
        warnings: list[str] = []
        for provider, response in zip(providers, responses, strict=True):
            if isinstance(response, BaseException):
                detail = type(response).__name__
                if isinstance(response, httpx.HTTPStatusError):
                    detail = f"HTTP {response.response.status_code}"
                warnings.append(f"Provider {provider.name} failed: {detail}")
                continue
            batches.append(response)

        # Interleave so that no single provider takes every top position.
        merged: dict[str, SearchResult] = {}
        for result in chain.from_iterable(zip_longest(*batches)):
            if result is not None:
                merged.setdefault(normalize_url(str(result.url)), result)

        return list(merged.values()), warnings

    async def _cached(self, provider: SearchProvider, query: SearchQuery) -> list[SearchResult]:
        if self.cache is None:
            return await provider.search(query)

        key = f"{provider.name}:{query.max_results}:{query.text}"
        if hit := self.cache.get(key, self.cache_ttl_seconds):
            return [SearchResult.model_validate(item) for item in hit["results"]]

        results = await provider.search(query)
        if results:
            self.cache.set(key, {"results": [r.model_dump(mode="json") for r in results]})
        return results
