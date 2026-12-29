# SteamCharts clients for Crawlora

Official Crawlora client packages for the hosted SteamCharts API. Access 5 API endpoints covering game search, player counts and history, rankings, and trending games from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape SteamCharts locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by SteamCharts or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/steamcharts`](javascript/README.md)
- Python: [`crawlora-steamcharts`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-steamcharts`](go.mod)
- Ruby: [`crawlora-steamcharts`](ruby/README.md)
- Java: [`net.crawlora:crawlora-steamcharts:0.1.0`](java/README.md)
- PHP: [`crawlora/steamcharts`](php/README.md)
- Rust: [`crawlora-steamcharts`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public SteamCharts API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/steamcharts/app/{appid}` | `steamcharts-app` | Get a Steam game's monthly player stats |
| `GET` | `/steamcharts/app/{appid}/history` | `steamcharts-app-history` | Get a Steam game's player count history |
| `GET` | `/steamcharts/search` | `steamcharts-search` | Search Steam games with player trends |
| `GET` | `/steamcharts/top` | `steamcharts-top` | List Steam games by current players |
| `GET` | `/steamcharts/trending` | `steamcharts-trending` | Get trending Steam games and peak records |

## License

MIT. See [LICENSE](LICENSE).
