from universal_web_research.models import ResearchDepth
from universal_web_research.research.planner import QueryPlanner


def test_quick_plan_is_small() -> None:
    result = QueryPlanner().plan("Docker alternatives", ResearchDepth.QUICK)
    assert result == ["Docker alternatives"]


def test_deep_plan_expands_query() -> None:
    result = QueryPlanner().plan("Docker alternatives", ResearchDepth.DEEP)
    assert len(result) == 5
    assert "Docker alternatives official source" in result
