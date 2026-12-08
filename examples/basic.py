import asyncio

from universal_web_research.api.app import build_engine
from universal_web_research.models import ResearchRequest


async def main() -> None:
    response = await build_engine().research(
        ResearchRequest(
            query="What are current alternatives to Docker?",
            depth="normal",
            max_results=10,
        )
    )
    print(response.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
