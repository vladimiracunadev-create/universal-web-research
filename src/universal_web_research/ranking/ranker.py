import math
import re
from collections import Counter
from datetime import UTC, datetime
from urllib.parse import urlsplit

from universal_web_research.models import ExtractedDocument

STOPWORDS = frozenset(
    [
        "the",
        "and",
        "for",
        "with",
        "what",
        "which",
        "how",
        "are",
        "from",
        "que",
        "los",
        "las",
        "del",
        "una",
        "uno",
        "por",
        "con",
        "para",
        "como",
        "cual",
        "cuál",
        "qué",
        "cómo",
        "son",
        "sobre",
        "existen",
    ]
)


def _tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-zA-ZÀ-ÿ0-9_-]{3,}", text.lower())) - STOPWORDS


class Ranker:
    def rank(self, query: str, docs: list[ExtractedDocument]) -> list[ExtractedDocument]:
        query_tokens = _tokens(query)
        hosts = Counter(urlsplit(str(doc.url)).hostname for doc in docs)

        for doc in docs:
            haystack = _tokens(f"{doc.title} {doc.text[:4000]}")
            overlap = len(query_tokens & haystack)
            relevance = min(1.0, overlap / max(1, len(query_tokens)))

            freshness = 0.6
            if doc.published_at:
                days = max(0, (datetime.now(UTC) - doc.published_at.astimezone(UTC)).days)
                freshness = max(0.2, math.exp(-days / 365))

            host = (urlsplit(str(doc.url)).hostname or "").lower()
            authority = 0.65
            if host.endswith(".gov") or ".gov." in host or host.endswith(".edu"):
                authority = 0.95
            elif host.startswith("docs.") or "developer." in host:
                authority = 0.85

            diversity = 1.0 / max(1, hosts[host])
            doc.score = round(
                relevance * 0.50 + freshness * 0.20 + authority * 0.20 + diversity * 0.10,
                4,
            )

        return sorted(docs, key=lambda item: item.score, reverse=True)
