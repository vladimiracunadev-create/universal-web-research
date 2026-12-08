from collections.abc import Callable

from universal_web_research.config import Settings
from universal_web_research.providers.base import SearchProvider
from universal_web_research.providers.brave import BraveProvider
from universal_web_research.providers.marginalia import MarginaliaProvider
from universal_web_research.providers.mwmbl import MwmblProvider
from universal_web_research.providers.searxng import SearxngProvider
from universal_web_research.providers.serper import SerperProvider
from universal_web_research.providers.tavily import TavilyProvider


def build_providers(settings: Settings) -> list[SearchProvider]:
    """Build the providers named in SEARCH_PROVIDERS, or pick them automatically.

    ``auto`` uses the two keyless independent indexes plus anything configured.
    Serper is never picked automatically: it returns Google results.
    """
    timeout = settings.request_timeout_seconds
    available: dict[str, Callable[[], SearchProvider]] = {
        "mwmbl": lambda: MwmblProvider(settings.mwmbl_url, settings.user_agent, timeout),
        "marginalia": lambda: MarginaliaProvider(
            settings.marginalia_url, settings.marginalia_api_key, settings.user_agent, timeout
        ),
    }
    if url := settings.searxng_url:
        available["searxng"] = lambda: SearxngProvider(url, timeout)
    if brave := settings.brave_api_key:
        available["brave"] = lambda: BraveProvider(brave, timeout)
    if tavily := settings.tavily_api_key:
        available["tavily"] = lambda: TavilyProvider(tavily, timeout)
    if serper := settings.serper_api_key:
        available["serper"] = lambda: SerperProvider(serper, timeout)

    wanted = [name.strip().lower() for name in settings.search_providers.split(",") if name.strip()]
    if wanted in ([], ["auto"]):
        wanted = [name for name in available if name != "serper"]

    return [available[name]() for name in wanted if name in available]
