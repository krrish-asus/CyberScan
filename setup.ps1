# setup.ps1 - create venv and install requirements (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
if (Test-Path requirements.txt) {
    pip install -r requirements.txt
} else {
    Write-Host "No requirements.txt found"
}
Write-Host "Setup complete. Activate with: .\.venv\Scripts\Activate.ps1"
