from urllib.parse import urlsplit, urlunsplit
from urllib.robotparser import RobotFileParser

import httpx

from universal_web_research.fetch.safety import validate_public_http_url


class RobotsPolicy:
    def __init__(self) -> None:
        self._cache: dict[str, RobotFileParser | None] = {}

    async def allowed(self, client: httpx.AsyncClient, url: str, user_agent: str) -> bool:
        parts = urlsplit(url)
        origin = urlunsplit((parts.scheme, parts.netloc, "", "", ""))

        if origin not in self._cache:
            robots_url = f"{origin}/robots.txt"
            validate_public_http_url(robots_url)
            parser: RobotFileParser | None = None
            try:
                response = await client.get(robots_url)
                if response.status_code == 200 and len(response.content) <= 512_000:
                    parser = RobotFileParser()
                    parser.set_url(robots_url)
                    parser.parse(response.text.splitlines())
            except httpx.HTTPError:
                parser = None
            self._cache[origin] = parser

        parser = self._cache[origin]
        return True if parser is None else parser.can_fetch(user_agent, url)
