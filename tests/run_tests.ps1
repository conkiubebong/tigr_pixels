param([string]$Python='python')
Set-Location (Split-Path -Parent $PSScriptRoot)
$fail=0
foreach($t in 'pixels_test','rgba_test','area_test','crop_test','composite_test','filters_test'){ daomai run --path . "tests/$t.tg" | Out-Host; if($LASTEXITCODE -ne 0){Write-Host "FAILED $t";$fail++} }
New-Item -ItemType Directory -Force work | Out-Null
foreach($p in @(@('transform','check_transforms'),@('over','check_over'))){
  daomai build --path . "tests/$($p[0])_driver.tg" -o "work/$($p[0])_driver.exe" | Out-Host
  & $Python "tests/$($p[1]).py" "work/$($p[0])_driver.exe" | Out-Host
  if($LASTEXITCODE -ne 0){Write-Host "FAILED $($p[1])";$fail++}
}
if($fail){exit 1}; Write-Host "ALL OK"
