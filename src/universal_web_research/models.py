from datetime import datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


class ResearchDepth(StrEnum):
    QUICK = "quick"
    NORMAL = "normal"
    DEEP = "deep"
    EXHAUSTIVE = "exhaustive"


class SearchQuery(BaseModel):
    text: str
    max_results: int = Field(default=10, ge=1, le=50)


class SearchResult(BaseModel):
    title: str
    url: HttpUrl
    snippet: str = ""
    provider: str
    published_at: datetime | None = None


class FetchedDocument(BaseModel):
    url: HttpUrl
    content_type: str
    body: bytes
    status_code: int


class ExtractedDocument(BaseModel):
    title: str
    url: HttpUrl
    text: str
    provider: str = ""
    published_at: datetime | None = None
    score: float = 0.0
    evidence: Literal["page", "snippet"] = "page"


class SourceView(BaseModel):
    title: str
    url: HttpUrl
    score: float
    snippet: str
    provider: str = ""
    evidence: Literal["page", "snippet"] = "page"


class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    max_results: int = Field(default=10, ge=1, le=50)


class SearchResponse(BaseModel):
    query: str
    providers: list[str]
    results: list[SourceView]
    warnings: list[str] = Field(default_factory=list)


class ResearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=2000)
    depth: ResearchDepth = ResearchDepth.NORMAL
    max_results: int = Field(default=12, ge=1, le=50)


class ResearchResponse(BaseModel):
    query: str
    answer: str
    sources: list[SourceView]
    iterations: int
    queries_executed: list[str]
    searched_at: datetime
    warnings: list[str] = Field(default_factory=list)
