# Build a standalone LingStation: a staged folder that runs by launching LingStation.exe, and an installer for Program Files.
#
#   powershell -File tools\make_installer.ps1                    # stage + installer (everything below must already exist)
#   powershell -File tools\make_installer.ps1 -SkipBuild         # reuse dist\windows\ling-station.exe
#   powershell -File tools\make_installer.ps1 -NoInstaller       # only the staged folder  dist\LingStation-win64\
#
# What it does
#   1. builds the launcher exe with the in-process AI engine and a static C runtime (no DLLs, no Visual C++ redistributable):
#        LING_APP_INTERP=ling  LING_APP_FEATURES=llm  RUSTFLAGS=-C target-feature=+crt-static  ling build . --platform win --out dist
#   2. stages the program, its resources and the models (Qwen3 GGUFs + tokenizer from assets\models, the Whisper small CTranslate2 weights
#      from the Hugging Face cache) in dist\LingStation-win64\
#   3. packs that with Inno Setup (tools\LingStation.iss) into dist\installer\LingStation-Setup-<version>.exe (+ .bin slices)
#
# No Python, no server and no network are needed at run time: Qwen runs on candle, speech to text on the in-process Whisper.
# ffmpeg is NOT bundled (the full build is GPL); MP4 karaoke export and WavPack import use it when it is on PATH.
param(
    [switch]$SkipBuild,
    [switch]$NoInstaller,
    # default: a ling checkout next to this repo
    [string]$Ling = (Join-Path $PSScriptRoot "..\..\ling\target\release\ling.exe"),
    [string]$Whisper = "small",
    # write a package manifest into the staged folder under this name (for `lingfu publish` from there: lingfu install <name>)
    [string]$PackageName = "",
    [string]$PackageVersion = ""
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$ver = "2030.1.0"
if ((Get-Content Ling.toml -Raw) -match 'version\s*=\s*"([^"]+)"') { $ver = $Matches[1] }
$stage = Join-Path $root "dist\LingStation-win64"
$exe = Join-Path $root "dist\windows\ling-station.exe"

if (-not $SkipBuild) {
    $env:LING_APP_INTERP = "ling"
    $env:LING_APP_FEATURES = "llm"
    $env:RUSTFLAGS = "-C target-feature=+crt-static"
    & $Ling build . --platform win --out dist
    if ($LASTEXITCODE -ne 0) { throw "ling build failed" }
}
if (-not (Test-Path $exe)) { throw "missing $exe (run without -SkipBuild)" }

if (Test-Path $stage) { Remove-Item -Recurse -Force $stage }
New-Item -ItemType Directory -Force $stage | Out-Null
Copy-Item $exe "$stage\LingStation.exe"
Copy-Item -Recurse ling "$stage\ling"
Copy-Item -Recurse instruments "$stage\instruments"
if (Test-Path scripts) { Copy-Item -Recurse scripts "$stage\scripts" }
if (Test-Path library) { Copy-Item -Recurse library "$stage\library" }
foreach ($f in "Ling.toml", "README.md") { Copy-Item $f "$stage\$f" }
Copy-Item "tools\LICENSE.txt" "$stage\LICENSE.txt"
if ($PackageName -ne "") {
    $t = Get-Content Ling.toml -Raw
    $t = [regex]::Replace($t, '(?m)^name\s*=\s*"[^"]*"', "name = `"$PackageName`"", 1)
    if ($PackageVersion -ne "") { $t = [regex]::Replace($t, '(?m)^version\s*=\s*"[^"]*"', "version = `"$PackageVersion`"", 1) }
    [System.IO.File]::WriteAllText("$stage\Ling.toml", $t, (New-Object System.Text.UTF8Encoding($false)))
}
New-Item -ItemType Directory -Force "$stage\assets" | Out-Null
foreach ($f in "font.ttf", "icon.png", "startup.wav") { Copy-Item "assets\$f" "$stage\assets\$f" }
foreach ($d in "fonts", "soundfonts", "templates") { Copy-Item -Recurse "assets\$d" "$stage\assets\$d" }
foreach ($d in "projects", "cache", "renders") { New-Item -ItemType Directory -Force "$stage\$d" | Out-Null }

# models: the Qwen GGUFs the AI helper looks for, and the Whisper weights next to them
New-Item -ItemType Directory -Force "$stage\assets\models" | Out-Null
foreach ($m in "tokenizer.json", "Qwen3-1.7B-Q8_0.gguf", "Qwen3-0.6B-Q8_0.gguf", "Qwen3-4B-Q4_K_M.gguf") {
    $src = "assets\models\$m"
    if (-not (Test-Path $src)) { throw "missing model file $src" }
    Copy-Item $src "$stage\assets\models\$m"
}
$hf = Join-Path $env:USERPROFILE ".cache\huggingface\hub\models--Systran--faster-whisper-$Whisper\snapshots"
$snap = Get-ChildItem $hf -Directory | Select-Object -First 1
if (-not $snap) { throw "no faster-whisper-$Whisper in the Hugging Face cache ($hf)" }
$wd = "$stage\models\whisper\$Whisper"
New-Item -ItemType Directory -Force $wd | Out-Null
foreach ($f in "model.bin", "config.json", "tokenizer.json", "vocabulary.txt") {
    $p = Join-Path $snap.FullName $f
    if (Test-Path $p) { Copy-Item -Path (Resolve-Path $p).Path -Destination "$wd\$f" }
}
$mb = [math]::Round((Get-ChildItem -Recurse $stage | Measure-Object Length -Sum).Sum / 1MB)
Write-Host "staged $stage ($mb MB)"
if ($NoInstaller) { return }

$iscc = "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
if (-not (Test-Path $iscc)) { throw "Inno Setup 6 not found ($iscc)" }
$out = Join-Path $root "dist\installer"
New-Item -ItemType Directory -Force $out | Out-Null
Get-ChildItem $out -Filter "LingStation-Setup-*" | Remove-Item -Force
$icoArgs = @()
$ico = Join-Path $root "dist\icon.ico"
python -c "from PIL import Image; im=Image.open(r'assets/icon.png').convert('RGBA'); im.save(r'dist/icon.ico', sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)])" 2>$null
if (Test-Path $ico) { $icoArgs = @("/DIcon=$ico") }
& $iscc "/DStage=$stage" "/DVersion=$ver" "/DOut=$out" "/DWithModels" @icoArgs "tools\LingStation.iss"
if ($LASTEXITCODE -ne 0) { throw "ISCC failed" }
Get-ChildItem $out | ForEach-Object { Write-Host ("{0}  {1} MB" -f $_.Name, [math]::Round($_.Length / 1MB)) }
