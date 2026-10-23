# Assemble a portable LingStation folder next to the exe that `ling build . --platform win` made (dist\windows\ling-station.exe).
#   $env:LING_APP_FEATURES = "llm"; $env:LING_APP_INTERP = "ling"
#   ling build . --platform win --out dist
#   powershell -File tools\make_portable.ps1            -> dist\LingStation\  (and dist\LingStation.zip)
# The Qwen models in assets\models are NOT copied (1+ GB): put a Qwen3-*.gguf and tokenizer.json in LingStation\assets\models, or point Settings > AI at one.
param([string]$Out = "dist\LingStation", [switch]$WithModels)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$exe = "dist\windows\ling-station.exe"
if (-not (Test-Path $exe)) { throw "build the exe first: ling build . --platform win --out dist" }
if (Test-Path $Out) { Remove-Item -Recurse -Force $Out }
New-Item -ItemType Directory -Force $Out | Out-Null
Copy-Item $exe "$Out\LingStation.exe"
Copy-Item -Recurse ling "$Out\ling"
New-Item -ItemType Directory -Force "$Out\assets" | Out-Null
foreach ($f in "font.ttf", "icon.png", "startup.wav") { if (Test-Path "assets\$f") { Copy-Item "assets\$f" "$Out\assets\$f" } }
foreach ($d in "soundfonts", "templates") { if (Test-Path "assets\$d") { Copy-Item -Recurse "assets\$d" "$Out\assets\$d" } }
if ($WithModels -and (Test-Path "assets\models")) { Copy-Item -Recurse "assets\models" "$Out\assets\models" } else { New-Item -ItemType Directory -Force "$Out\assets\models" | Out-Null }
Copy-Item -Recurse instruments "$Out\instruments"
if (Test-Path library) { Copy-Item -Recurse library "$Out\library" }
foreach ($f in "Ling.toml", "README.md") { Copy-Item $f "$Out\$f" }
if (Test-Path "$Out.zip") { Remove-Item -Force "$Out.zip" }
Compress-Archive -Path $Out -DestinationPath "$Out.zip"
$mb = [math]::Round((Get-ChildItem -Recurse $Out | Measure-Object Length -Sum).Sum / 1MB)
Write-Host "portable folder: $Out ($mb MB), zip: $Out.zip"
