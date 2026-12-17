# Purpose: Package a full edition for offline email attachment.
# Request: digest magazine v2 — all article and category pages.

param(
    [Parameter(Mandatory = $true)]
    [string] $EditionId
)

$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
$editionDir = Join-Path $root "editions\$EditionId"
if (-not (Test-Path $editionDir)) {
    throw "Edition folder not found: $editionDir"
}

$zipFile = Join-Path $editionDir "$EditionId.zip"
if (Test-Path $zipFile) { Remove-Item $zipFile -Force }

$stage = Join-Path $env:TEMP "ai-digest-$EditionId"
if (Test-Path $stage) { Remove-Item $stage -Recurse -Force }
New-Item -ItemType Directory -Path $stage | Out-Null

# Copy edition HTML tree
foreach ($rel in @("index.html", "articles")) {
    $src = Join-Path $editionDir $rel
    if (Test-Path $src) {
        Copy-Item $src (Join-Path $stage $rel) -Recurse -Force
    }
}

# Self-contained assets
$assetsDest = Join-Path $stage "assets"
New-Item -ItemType Directory -Path $assetsDest | Out-Null
Copy-Item (Join-Path $root "site\assets\*") $assetsDest -Force

function Rewrite-Html($file) {
    $html = Get-Content $file -Raw -Encoding UTF8
    $html = $html -replace '\.\./\.\./site/assets/', 'assets/'
    $html = $html -replace '\.\./\.\./\.\./site/assets/', 'assets/'
    Set-Content $file $html -Encoding UTF8
}

Get-ChildItem $stage -Recurse -Filter "*.html" | ForEach-Object { Rewrite-Html $_.FullName }

Compress-Archive -Path (Join-Path $stage "*") -DestinationPath $zipFile

$manifestPath = Join-Path $editionDir "manifest.json"
if (Test-Path $manifestPath) {
    $raw = Get-Content $manifestPath -Raw -Encoding UTF8
    $manifest = $raw | ConvertFrom-Json
    $manifest.zip_path = "editions/$EditionId/$EditionId.zip"
    $manifest | ConvertTo-Json -Depth 5 | Set-Content $manifestPath -Encoding UTF8
}

Write-Output "Created $zipFile"