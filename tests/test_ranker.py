from universal_web_research.models import ExtractedDocument
from universal_web_research.ranking.ranker import Ranker


def test_ranker_prefers_relevant_document() -> None:
    docs = [
        ExtractedDocument(
            title="Docker alternatives",
            url="https://example.com/docker",
            text="docker podman containers alternatives",
        ),
        ExtractedDocument(
            title="Cooking",
            url="https://example.org/food",
            text="pasta tomato sauce",
        ),
    ]
    ranked = Ranker().rank("docker alternatives", docs)
    assert "docker" in ranked[0].title.lower()
