from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from universal_web_research import __version__
from universal_web_research.config import settings
from universal_web_research.core.aggregate import SearchAggregator
from universal_web_research.extract.extractor import UniversalExtractor
from universal_web_research.fetch.fetcher import SafeFetcher
from universal_web_research.help import HelpRequest, HelpResponse, answer
from universal_web_research.models import (
    ResearchRequest,
    ResearchResponse,
    SearchRequest,
    SearchResponse,
)
from universal_web_research.providers.factory import build_providers
from universal_web_research.research.engine import ResearchEngine
from universal_web_research.storage.cache import SQLiteCache

INDEX_HTML = Path(__file__).resolve().parent.parent / "web" / "index.html"

app = FastAPI(
    title="Universal Web Research",
    version=__version__,
    description="Generic provider-agnostic web research API.",
)


def build_engine() -> ResearchEngine:
    providers = build_providers(settings)
    return ResearchEngine(
        aggregator=SearchAggregator(
            providers,
            cache=SQLiteCache(settings.cache_path),
            cache_ttl_seconds=settings.cache_ttl_seconds,
        ),
        fetcher=SafeFetcher(
            user_agent=settings.user_agent,
            timeout=settings.request_timeout_seconds,
            max_bytes=settings.max_document_bytes,
            respect_robots=settings.respect_robots,
        ),
        extractor=UniversalExtractor(),
    )


@app.get("/", include_in_schema=False)
async def index() -> FileResponse:
    return FileResponse(INDEX_HTML)


@app.post("/v1/search", response_model=SearchResponse)
async def search(request: SearchRequest) -> SearchResponse:
    return await build_engine().search(request)


@app.post("/v1/help", response_model=HelpResponse)
async def help_chat(request: HelpRequest) -> HelpResponse:
    return answer(request.question)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/research", response_model=ResearchResponse)
async def research(request: ResearchRequest) -> ResearchResponse:
    return await build_engine().research(request)
