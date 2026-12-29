import os

from crawlora_steamcharts import SteamChartsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SteamChartsClient(api_key=api_key) as client:
    top = client.top(page=1)
    print('top', top)
    search = client.search(q='portal')
    print('search', search)
