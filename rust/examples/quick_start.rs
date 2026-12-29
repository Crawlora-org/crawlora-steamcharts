use crawlora_steamcharts::{Client, ModelSteamchartsTopResponseDoc, SteamchartsTopParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .steamcharts
        .top(SteamchartsTopParams {
            page: Some(1),
            ..Default::default()
        })
        .await?;
    let data: ModelSteamchartsTopResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
