# Crawlora SteamCharts API client for PHP (`crawlora/steamcharts`)

This PHP package calls Crawlora's hosted SteamCharts API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering game search, player counts and history, rankings, and trending games. It does not call or scrape SteamCharts directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-pricing)

## Install

```sh
composer require crawlora/steamcharts
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Steamcharts\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("steamcharts-top", ['page' => 1]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported SteamCharts API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/steamcharts/app/{appid}` | `steamcharts-app` | Get a Steam game's monthly player stats |
| `GET` | `/steamcharts/app/{appid}/history` | `steamcharts-app-history` | Get a Steam game's player count history |
| `GET` | `/steamcharts/search` | `steamcharts-search` | Search Steam games with player trends |
| `GET` | `/steamcharts/top` | `steamcharts-top` | List Steam games by current players |
| `GET` | `/steamcharts/trending` | `steamcharts-trending` | Get trending Steam games and peak records |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-steamcharts). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/docs/usage.md).
