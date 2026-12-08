from urllib.parse import urljoin

import httpx

from universal_web_research.fetch.robots import RobotsPolicy
from universal_web_research.fetch.safety import validate_public_http_url
from universal_web_research.models import FetchedDocument

REDIRECT_CODES = {301, 302, 303, 307, 308}


class SafeFetcher:
    def __init__(
        self,
        user_agent: str,
        timeout: float,
        max_bytes: int,
        respect_robots: bool = True,
        max_redirects: int = 5,
    ) -> None:
        self.user_agent = user_agent
        self.timeout = timeout
        self.max_bytes = max_bytes
        self.respect_robots = respect_robots
        self.max_redirects = max_redirects
        self.robots = RobotsPolicy()

    async def fetch(self, url: str) -> FetchedDocument:
        headers = {"User-Agent": self.user_agent}

        async with httpx.AsyncClient(
            timeout=self.timeout,
            follow_redirects=False,
            headers=headers,
        ) as client:
            current_url = url

            for _ in range(self.max_redirects + 1):
                validate_public_http_url(current_url)

                if self.respect_robots:
                    allowed = await self.robots.allowed(client, current_url, self.user_agent)
                    if not allowed:
                        raise PermissionError("robots.txt does not allow fetching this URL.")

                async with client.stream("GET", current_url) as response:
                    if response.status_code in REDIRECT_CODES:
                        location = response.headers.get("location")
                        if not location:
                            response.raise_for_status()
                        current_url = urljoin(current_url, location)
                        continue

                    response.raise_for_status()
                    chunks: list[bytes] = []
                    total = 0

                    async for chunk in response.aiter_bytes():
                        total += len(chunk)
                        if total > self.max_bytes:
                            raise ValueError("Document exceeds configured byte limit.")
                        chunks.append(chunk)

                    return FetchedDocument(
                        url=str(response.url),  # type: ignore[arg-type]
                        content_type=response.headers.get("content-type", "").lower(),
                        body=b"".join(chunks),
                        status_code=response.status_code,
                    )

            raise ValueError("Maximum redirect count exceeded.")
