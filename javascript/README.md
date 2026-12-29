# @crawlora-org/steamcharts — SteamCharts API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted SteamCharts API.
It exposes 5 API endpoints for game search, player counts and history, rankings, and trending games through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-homepage). It does not run a browser or scrape SteamCharts locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by SteamCharts or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-pricing)

## Install

```sh
npm install @crawlora-org/steamcharts
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SteamChartsClient } from "@crawlora-org/steamcharts";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SteamChartsClient({ apiKey });
const result1 = await client.top({ page: 1 });
console.log(result1);
const result2 = await client.search({ q: "portal" });
console.log(result2);
```

The client also exports `Client` as an alias for `SteamChartsClient`. Operation
methods are available directly in camelCase and through the `steamcharts`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported SteamCharts API endpoints

This package exposes each route below as a direct method and through the `steamcharts` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/steamcharts/app/{appid}` | `steamcharts-app` | Get a Steam game's monthly player stats |
| `GET` | `/steamcharts/app/{appid}/history` | `steamcharts-app-history` | Get a Steam game's player count history |
| `GET` | `/steamcharts/search` | `steamcharts-search` | Search Steam games with player trends |
| `GET` | `/steamcharts/top` | `steamcharts-top` | List Steam games by current players |
| `GET` | `/steamcharts/trending` | `steamcharts-trending` | Get trending Steam games and peak records |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
