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

# Keep OAuth as the only auth mode. The Stitch MCP API currently rejects API-key
# auth for this surface and the SDK prefers STITCH_API_KEY when it is present.
Remove-Item Env:STITCH_API_KEY -ErrorAction SilentlyContinue

$token = & $gcloud auth application-default print-access-token
if (-not $token) {
  throw "Could not generate Stitch OAuth access token. Run: npx @_davideast/stitch-mcp doctor --verbose"
}

$env:STITCH_ACCESS_TOKEN = $token.Trim()

$doctorOutput = & cmd.exe /d /s /c "npx.cmd -y @_davideast/stitch-mcp@latest doctor --verbose 2>&1"
$doctorOutput | ForEach-Object { Write-Output $_ }

if (($doctorOutput -join "`n") -notmatch "All checks passed") {
  throw "Stitch doctor did not report success. Review the output above."
}
