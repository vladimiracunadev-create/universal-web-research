from io import BytesIO

import trafilatura
from pypdf import PdfReader

from universal_web_research.models import ExtractedDocument, FetchedDocument, SearchResult


class UniversalExtractor:
    def extract(self, fetched: FetchedDocument, source: SearchResult) -> ExtractedDocument:
        content_type = fetched.content_type

        if "pdf" in content_type or str(fetched.url).lower().endswith(".pdf"):
            text = self._pdf(fetched.body)
        elif "html" in content_type:
            text = self._html(fetched.body)
        else:
            text = fetched.body.decode("utf-8", errors="replace")

        return ExtractedDocument(
            title=source.title,
            url=fetched.url,
            text=text.strip(),
            provider=source.provider,
            published_at=source.published_at,
        )

    @staticmethod
    def _html(body: bytes) -> str:
        raw = body.decode("utf-8", errors="replace")
        return trafilatura.extract(raw, include_links=False, include_images=False) or ""

    @staticmethod
    def _pdf(body: bytes) -> str:
        reader = PdfReader(BytesIO(body))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
