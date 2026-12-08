from urllib.parse import urlsplit

from universal_web_research.models import ExtractedDocument


class EvidenceVerifier:
    def coverage(self, docs: list[ExtractedDocument]) -> float:
        if not docs:
            return 0.0
        hosts = {urlsplit(str(doc.url)).hostname for doc in docs}
        useful = [doc for doc in docs if len(doc.text) >= 200]
        diversity = min(1.0, len(hosts) / 4)
        volume = min(1.0, len(useful) / 6)
        score = diversity * 0.5 + volume * 0.5
        return round(score, 3)
