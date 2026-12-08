import asyncio
from datetime import UTC, datetime

from universal_web_research.core.aggregate import SearchAggregator
from universal_web_research.core.urltools import normalize_url
from universal_web_research.extract.extractor import UniversalExtractor
from universal_web_research.fetch.fetcher import SafeFetcher
from universal_web_research.models import (
    ExtractedDocument,
    ResearchDepth,
    ResearchRequest,
    ResearchResponse,
    SearchQuery,
    SearchRequest,
    SearchResponse,
    SearchResult,
    SourceView,
)
from universal_web_research.ranking.ranker import Ranker
from universal_web_research.research.planner import QueryPlanner
from universal_web_research.research.synthesizer import ExtractiveSynthesizer
from universal_web_research.verification.verifier import EvidenceVerifier

ITERATIONS = {
    ResearchDepth.QUICK: 1,
    ResearchDepth.NORMAL: 2,
    ResearchDepth.DEEP: 3,
    ResearchDepth.EXHAUSTIVE: 5,
}
FETCH_CONCURRENCY = 6


def _from_snippet(result: SearchResult) -> ExtractedDocument:
    return ExtractedDocument(
        title=result.title,
        url=result.url,
        text=result.snippet,
        provider=result.provider,
        published_at=result.published_at,
        evidence="snippet",
    )


def _view(doc: ExtractedDocument) -> SourceView:
    return SourceView(
        title=doc.title,
        url=doc.url,
        score=doc.score,
        snippet=" ".join(doc.text.split())[:240],
        provider=doc.provider,
        evidence=doc.evidence,
    )


class ResearchEngine:
    def __init__(
        self,
        aggregator: SearchAggregator,
        fetcher: SafeFetcher,
        extractor: UniversalExtractor,
        planner: QueryPlanner | None = None,
        ranker: Ranker | None = None,
        verifier: EvidenceVerifier | None = None,
        synthesizer: ExtractiveSynthesizer | None = None,
    ) -> None:
        self.aggregator = aggregator
        self.fetcher = fetcher
        self.extractor = extractor
        self.planner = planner or QueryPlanner()
        self.ranker = ranker or Ranker()
        self.verifier = verifier or EvidenceVerifier()
        self.synthesizer = synthesizer or ExtractiveSynthesizer()

    async def search(self, request: SearchRequest) -> SearchResponse:
        """Plain search: ranked provider results, no page downloads."""
        results, warnings = await self.aggregator.search(
            SearchQuery(text=request.query, max_results=request.max_results)
        )
        ranked = self.ranker.rank(request.query, [_from_snippet(r) for r in results])
        return SearchResponse(
            query=request.query,
            providers=[p.name for p in self.aggregator.providers],
            results=[_view(doc) for doc in ranked[: request.max_results]],
            warnings=warnings,
        )

    async def research(self, request: ResearchRequest) -> ResearchResponse:
        docs: dict[str, ExtractedDocument] = {}
        seen: set[str] = set()
        warnings: list[str] = []
        executed: list[str] = []
        completed_iterations = 0
        limiter = asyncio.Semaphore(FETCH_CONCURRENCY)
        original = " ".join(request.query.split()).lower()

        for iteration in range(ITERATIONS[request.depth]):
            planned = [
                q
                for q in self.planner.plan(request.query, request.depth, iteration)
                if q not in executed
            ]
            # Without a provider that accepts variants, repeating them changes nothing.
            if not any(p.expand for p in self.aggregator.providers):
                planned = [q for q in planned if q.lower() == original]
            if not planned:
                break
            completed_iterations += 1

            for query_text in planned:
                executed.append(query_text)
                results, provider_warnings = await self.aggregator.search(
                    SearchQuery(text=query_text, max_results=request.max_results),
                    expanded=query_text.lower() != original,
                )
                warnings.extend(provider_warnings)

                new = [r for r in results if normalize_url(str(r.url)) not in seen]
                new = new[: request.max_results]
                seen.update(normalize_url(str(r.url)) for r in new)

                fetched = await asyncio.gather(
                    *(self._fetch_extract(item, limiter) for item in new),
                    return_exceptions=True,
                )
                for result, value in zip(new, fetched, strict=True):
                    if isinstance(value, BaseException):
                        warnings.append(f"Fetch failed ({type(value).__name__}): {result.url}")
                    elif value.text:
                        docs[normalize_url(str(value.url))] = value
                        continue
                    # Keep the lead, labelled as weaker evidence.
                    if result.snippet:
                        docs[normalize_url(str(result.url))] = _from_snippet(result)

            ranked = self.ranker.rank(request.query, list(docs.values()))
            if self.verifier.coverage(ranked) >= 0.85:
                break

        selected = self.ranker.rank(request.query, list(docs.values()))[: request.max_results]

        return ResearchResponse(
            query=request.query,
            answer=self.synthesizer.synthesize(request.query, selected),
            sources=[_view(doc) for doc in selected],
            iterations=completed_iterations,
            queries_executed=executed,
            searched_at=datetime.now(UTC),
            warnings=list(dict.fromkeys(warnings)),
        )

    async def _fetch_extract(
        self, result: SearchResult, limiter: asyncio.Semaphore
    ) -> ExtractedDocument:
        async with limiter:
            fetched = await self.fetcher.fetch(str(result.url))
        return self.extractor.extract(fetched, result)
