param(
    [string]$PythonExe = "python"
)

$ErrorActionPreference = "Stop"

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$specFile = Join-Path $projectRoot "WhisperXIndonesia.spec"

if (-not (Test-Path $specFile)) {
    throw "File spec tidak ditemukan: $specFile"
}

& $PythonExe -m PyInstaller --noconfirm --clean $specFile
