# Purpose: Smoke-test validate + build for a known edition (2026-W51) or current week if JSON exists.
# Request: automation plan test-run todo.

$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

$editionId = "2026-W51"
$jsonPath = "editions\$editionId\data\edition.json"
if (-not (Test-Path $jsonPath)) {
    $cal = [System.Globalization.CultureInfo]::InvariantCulture.Calendar
    $rule = [System.Globalization.CalendarWeekRule]::FirstFourDayWeek
    $week = $cal.GetWeekOfYear((Get-Date), $rule, [DayOfWeek]::Monday)
    $editionId = "{0}-W{1:D2}" -f (Get-Date).Year, $week
    $jsonPath = "editions\$editionId\data\edition.json"
}

if (-not (Test-Path $jsonPath)) {
    Write-Error "No edition.json for test at $jsonPath. Generate a digest first."
}

Write-Output "Testing pipeline for $editionId"
python "build\validate_edition.py" $editionId
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python "build\build_edition.py" $editionId
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
if (-not (Test-Path "editions\$editionId\index.html")) {
    Write-Error "Build did not produce editions\$editionId\index.html"
}
Write-Output "OK: pipeline test passed for $editionId"