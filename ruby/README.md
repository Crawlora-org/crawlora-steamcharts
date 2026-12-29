# Crawlora SteamCharts API client for Ruby (`crawlora-steamcharts`)

This Ruby gem calls Crawlora's hosted SteamCharts API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering game search, player counts and history, rankings, and trending games; it does not call or scrape SteamCharts directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-pricing)

## Install

```ruby
gem "crawlora-steamcharts"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/steamcharts"

client = Crawlora::Steamcharts::Client.new
result = client.request("steamcharts-top", JSON.parse("{\"page\": 1}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Steamcharts::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported SteamCharts API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/steamcharts/app/{appid}` | `steamcharts-app` | Get a Steam game's monthly player stats |
| `GET` | `/steamcharts/app/{appid}/history` | `steamcharts-app-history` | Get a Steam game's player count history |
| `GET` | `/steamcharts/search` | `steamcharts-search` | Search Steam games with player trends |
| `GET` | `/steamcharts/top` | `steamcharts-top` | List Steam games by current players |
| `GET` | `/steamcharts/trending` | `steamcharts-trending` | Get trending Steam games and peak records |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-steamcharts) for account setup, the API operation reference, and release history.
