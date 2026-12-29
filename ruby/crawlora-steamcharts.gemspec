require_relative "lib/crawlora/steamcharts/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-steamcharts"
  spec.version = Crawlora::Steamcharts::VERSION
  spec.summary = "SteamCharts API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted SteamCharts API. Access game search, player counts and history, rankings, and trending games. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steamcharts-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-steamcharts", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-steamcharts/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
