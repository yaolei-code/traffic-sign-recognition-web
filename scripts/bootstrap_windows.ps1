$ErrorActionPreference = "Stop"

Write-Host "Traffic Sign Recognition - Windows Bootstrap"
Write-Host "==========================================="

function Find-ProjectPython {
    $candidates = @("3.10", "3.11")

    foreach ($version in $candidates) {
        try {
            $output = & py "-$version" --version 2>&1
            if ($LASTEXITCODE -eq 0) {
                Write-Host "Found Python $version: $output"
                return @("py", "-$version")
            }
        }
        catch {
        }
    }

    try {
        $output = & python --version 2>&1
        if ($LASTEXITCODE -eq 0 -and $output -match "Python 3\.(10|11|12)") {
            Write-Host "Found compatible python on PATH: $output"
            return @("python")
        }
    }
    catch {
    }

    throw "Python 3.10 or newer was not found. Install Python 3.10/3.11 first, then rerun this script."
}

$pythonCommand = Find-ProjectPython

if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment .venv..."
    if ($pythonCommand.Length -gt 1) {
        & $pythonCommand[0] @($pythonCommand[1..($pythonCommand.Length - 1)]) -m venv .venv
    }
    else {
        & $pythonCommand[0] -m venv .venv
    }
}
else {
    Write-Host ".venv already exists."
}

$venvPython = ".\.venv\Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    throw "Virtual environment was not created correctly: $venvPython not found."
}

Write-Host "Upgrading pip..."
& $venvPython -m pip install --upgrade pip

Write-Host "Installing project dependencies..."
& $venvPython -m pip install -r requirements.txt

Write-Host "Checking environment..."
& $venvPython scripts\check_env.py

Write-Host ""
Write-Host "Bootstrap complete."
Write-Host "Next commands:"
Write-Host "  .\.venv\Scripts\Activate.ps1"
Write-Host "  streamlit run app.py"
