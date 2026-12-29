import { SteamChartsClient } from "../src/index.js";

const client = new SteamChartsClient({ apiKey: "test-key" });
void client.app({"appid": "sample"});
void client.request("steamcharts-app", {"appid": "sample"});
const streamResponse: Promise<Response> = client.request("steamcharts-app", {"appid": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("steamcharts-app", {"appid": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.app({"appid": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("steamcharts-app", {"appid": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("steamcharts-app", {"appid": "sample"}, { responseType: "text" });
void rawText;


void client.top();
void client.request("steamcharts-top");
// @ts-expect-error The selected operation requires its documented params.
void client.app();
