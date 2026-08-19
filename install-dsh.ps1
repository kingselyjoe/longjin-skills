$ErrorActionPreference = "Stop"

$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    $python = Get-Command python3 -ErrorAction SilentlyContinue
}
if (-not $python) {
    throw "Python 3.10 or newer is required."
}

& $python.Source "$PSScriptRoot\scripts\dsh_manager.py" install @args
exit $LASTEXITCODE
