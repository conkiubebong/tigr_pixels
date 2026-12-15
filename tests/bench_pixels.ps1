# Builds and runs tests/bench_pixels.tg natively and prints the Python reference next to it.
#   powershell -NoProfile -File tests\bench_pixels.ps1 [-Python <python.exe>]
param([string]$Daomai = 'daomai', [string]$Python = 'python')
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
New-Item -ItemType Directory -Force work | Out-Null
& $Daomai build --path . tests/bench_pixels.tg --release -o work/bench_pixels.exe | Out-Host
& .\work\bench_pixels.exe | Select-Object -Last 12
& $Python tests\bench_ref.py
