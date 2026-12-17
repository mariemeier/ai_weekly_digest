# Purpose: Build HTML for the current ISO week when edition.json already exists.
# Request: automation plan — complement to cloud agent (build-only).

$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent

$cal = [System.Globalization.CultureInfo]::InvariantCulture.Calendar
$rule = [System.Globalization.CalendarWeekRule]::FirstFourDayWeek
$week = $cal.GetWeekOfYear((Get-Date), $rule, [DayOfWeek]::Monday)
$year = (Get-Date).Year
$editionId = "{0}-W{1:D2}" -f $year, $week

Set-Location $root
python "build\validate_edition.py" $editionId
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python "build\build_edition.py" $editionId
exit $LASTEXITCODE