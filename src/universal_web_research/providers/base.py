from abc import ABC, abstractmethod

from universal_web_research.models import SearchQuery, SearchResult


class SearchProvider(ABC):
    name: str
    # False for community-run services: they only receive the user's original query,
    # never the planner's variants, to keep the load on them small.
    expand: bool = True

    @abstractmethod
    async def search(self, query: SearchQuery) -> list[SearchResult]:
        raise NotImplementedError
