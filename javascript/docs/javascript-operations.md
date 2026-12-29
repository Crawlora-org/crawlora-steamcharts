# Crawlora SteamCharts JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| steamcharts | `steamcharts.app` | `steamcharts-app` | `GET /steamcharts/app/{appid}` | `appid` (path string required) | `ApiKeyAuth` | `SteamchartsAppResponse` |  |
| steamcharts | `steamcharts.appHistory` | `steamcharts-app-history` | `GET /steamcharts/app/{appid}/history` | `appid` (path string required) | `ApiKeyAuth` | `SteamchartsAppHistoryResponse` |  |
| steamcharts | `steamcharts.search` | `steamcharts-search` | `GET /steamcharts/search` | `q` (query string required) | `ApiKeyAuth` | `SteamchartsSearchResponse` |  |
| steamcharts | `steamcharts.top` | `steamcharts-top` | `GET /steamcharts/top` | `page` (query number) | `ApiKeyAuth` | `SteamchartsTopResponse` |  |
| steamcharts | `steamcharts.trending` | `steamcharts-trending` | `GET /steamcharts/trending` | none | `ApiKeyAuth` | `SteamchartsTrendingResponse` |  |
