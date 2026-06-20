param(
    [string]$IsccPath = "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$distRoot = Join-Path $projectRoot "dist\WhisperXIndonesia"
$issFile = Join-Path $projectRoot "installer.iss"

if (-not (Test-Path $distRoot)) {
    throw "Folder dist tidak ditemukan: $distRoot"
}

if (-not (Test-Path $issFile)) {
    throw "File installer.iss tidak ditemukan: $issFile"
}

if (-not (Test-Path $IsccPath)) {
    throw "ISCC.exe tidak ditemukan. Install Inno Setup 6 dulu, atau kirim path-nya via -IsccPath."
}

& $IsccPath $issFile
