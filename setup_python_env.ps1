$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$bundledPython = "C:\Users\vicky\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
$mplConfigDir = Join-Path $repoRoot ".cache\matplotlib"

if (-not (Test-Path $bundledPython)) {
    throw "Bundled Python not found: $bundledPython"
}

if (-not (Test-Path (Join-Path $repoRoot ".venv"))) {
    & $bundledPython -m venv (Join-Path $repoRoot ".venv")
}

New-Item -ItemType Directory -Force -Path $mplConfigDir | Out-Null

& $venvPython -m pip install -r (Join-Path $repoRoot "requirements.txt")

Write-Host ""
Write-Host "Python environment is ready."
Write-Host "Use this environment with:"
Write-Host "  `$env:MPLCONFIGDIR='$mplConfigDir'"
Write-Host "  .\.venv\Scripts\python.exe <script>"
