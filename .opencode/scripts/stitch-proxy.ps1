$ErrorActionPreference = "Stop"

$projectId = "mimetic-perigee-447100-e7"
$stitchConfig = Join-Path $env:USERPROFILE ".stitch-mcp\config"
$gcloud = Join-Path $env:USERPROFILE ".stitch-mcp\google-cloud-sdk\bin\gcloud.cmd"

if (-not (Test-Path -LiteralPath $gcloud)) {
  throw "Stitch bundled gcloud was not found at $gcloud. Run: npx @_davideast/stitch-mcp init"
}

if (-not (Test-Path -LiteralPath $stitchConfig)) {
  throw "Stitch MCP config directory was not found at $stitchConfig. Run: npx @_davideast/stitch-mcp init"
}

$env:CLOUDSDK_CONFIG = $stitchConfig
$env:GOOGLE_CLOUD_PROJECT = $projectId
$env:STITCH_PROJECT_ID = $projectId
$env:NO_COLOR = "1"
$env:CI = "1"

# Stitch API currently rejects API-key auth for this MCP surface. The SDK
# prefers STITCH_API_KEY over STITCH_ACCESS_TOKEN when both exist, so remove
# any inherited API key before generating and exporting the OAuth token.
Remove-Item Env:STITCH_API_KEY -ErrorAction SilentlyContinue

$token = & $gcloud auth application-default print-access-token
if (-not $token) {
  throw "Could not generate Stitch OAuth access token. Run: npx @_davideast/stitch-mcp doctor --verbose"
}

$env:STITCH_ACCESS_TOKEN = $token.Trim()

& npx.cmd -y @_davideast/stitch-mcp@latest proxy
