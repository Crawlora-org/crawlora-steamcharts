# SteamCharts API endpoint reference and client usage

This reference lists all 5 public SteamCharts API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/steamcharts`, `crawlora-steamcharts`, and `crawlora-steamcharts` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape SteamCharts locally; Crawlora is independent from and not endorsed by SteamCharts or its owners.

The package tracks the public API contract revision `sha256:7ea6fd2238b9d3e645a3a67ca9dcb8242ab0d440c5d0536875ce65b74b9367f6` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `steamcharts`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `app` | `app` | `steamcharts.app` | `GET /steamcharts/app/{appid}` | `appid` (path, required) | Get a Steam game's monthly player stats |
| `appHistory` | `app_history` | `steamcharts.app_history` | `GET /steamcharts/app/{appid}/history` | `appid` (path, required) | Get a Steam game's player count history |
| `search` | `search` | `steamcharts.search` | `GET /steamcharts/search` | `q` (query, required) | Search Steam games with player trends |
| `top` | `top` | `steamcharts.top` | `GET /steamcharts/top` | `page` (query, optional) | List Steam games by current players |
| `trending` | `trending` | `steamcharts.trending` | `GET /steamcharts/trending` | — | Get trending Steam games and peak records |

## Client forms

- JavaScript: import `SteamChartsClient` (also exported as `Client`) from `@crawlora-org/steamcharts`; use `new SteamChartsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SteamChartsClient` (also exported as `Client`) from `crawlora_steamcharts`; use `with SteamChartsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSteamChartsClient`, used with `async with` and `await`.
- Rust: add `crawlora-steamcharts` with Cargo; import `Client` and the generated operation parameter struct, then call `client.steamcharts.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
