"""Typed SteamCharts client for the Crawlora hosted API."""

from .platform import SteamChartsClient, AsyncSteamChartsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SteamChartsClient
AsyncClient = AsyncSteamChartsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'SteamCharts'
PLATFORM = 'steamcharts'
CONTRACT_REVISION = 'sha256:7ea6fd2238b9d3e645a3a67ca9dcb8242ab0d440c5d0536875ce65b74b9367f6'

__all__ = [
    "SteamChartsClient", "AsyncSteamChartsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
