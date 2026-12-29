import { SteamChartsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SteamChartsClient({ apiKey });

  const top = await client.top({ page: 1 });
  console.log("top", top);
  const search = await client.search({ q: "portal" });
  console.log("search", search);
