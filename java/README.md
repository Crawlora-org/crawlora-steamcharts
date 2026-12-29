# Crawlora SteamCharts API client for Java

The official Java client for Crawlora's hosted SteamCharts API. It exposes 5 endpoints covering game search, player counts and history, rankings, and trending games. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-steamcharts</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-console) to get an API key.

```java
import net.crawlora.steamcharts.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.top(Map.ofEntries(Map.entry("page", 1)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported SteamCharts API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/steamcharts/app/{appid}` | `steamcharts-app` | Get a Steam game's monthly player stats |
| `GET` | `/steamcharts/app/{appid}/history` | `steamcharts-app-history` | Get a Steam game's player count history |
| `GET` | `/steamcharts/search` | `steamcharts-search` | Search Steam games with player trends |
| `GET` | `/steamcharts/top` | `steamcharts-top` | List Steam games by current players |
| `GET` | `/steamcharts/trending` | `steamcharts-trending` | Get trending Steam games and peak records |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-steamcharts)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-java-api-docs)
