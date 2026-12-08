import re

from universal_web_research.models import ResearchDepth


class QueryPlanner:
    def plan(self, query: str, depth: ResearchDepth, iteration: int = 0) -> list[str]:
        clean = re.sub(r"\s+", " ", query).strip()

        if depth == ResearchDepth.QUICK:
            count = 1
        elif depth == ResearchDepth.NORMAL:
            count = 3
        elif depth == ResearchDepth.DEEP:
            count = 5
        else:
            count = 7

        variants = [
            clean,
            f"{clean} latest",
            f"{clean} official source",
            f"{clean} analysis",
            f"{clean} comparison",
            f"{clean} documentation",
            f"{clean} evidence",
        ]

        if iteration > 0:
            variants = [f"{item} updated" for item in variants]

        deduped: list[str] = []
        for item in variants:
            if item.lower() not in {q.lower() for q in deduped}:
                deduped.append(item)
        return deduped[:count]
