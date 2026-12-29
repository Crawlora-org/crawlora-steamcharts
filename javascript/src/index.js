import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SteamChartsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-steamcharts-js/0.1.0" });
    this["app"] = (...args) => this.request("steamcharts-app", ...args);
    this["appHistory"] = (...args) => this.request("steamcharts-app-history", ...args);
    this["search"] = (...args) => this.request("steamcharts-search", ...args);
    this["top"] = (...args) => this.request("steamcharts-top", ...args);
    this["trending"] = (...args) => this.request("steamcharts-trending", ...args);
  }
}

export { SteamChartsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SteamChartsClient;
