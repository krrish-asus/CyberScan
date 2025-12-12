# KScan (Wrapped) - Safe Run & GitHub Prep

**What I added:** `README.md`, `run_demo.py` (dry-run), `.gitignore`, `setup.sh`, `setup.ps1`.

> **IMPORTANT SAFETY NOTE:** This project includes network-scanning and keylogger-detection utilities. Running them can affect networks or systems and may be flagged by security tools. **Do not run on networks or machines you don't own or have explicit permission to test.** Consider using an isolated Windows VM snapshot or a disposable environment.

---

## Quick steps to safely run (Windows recommended)

### 1) Inspect code (recommended)
Look for suspicious operations before running:
- Functions like `os.system`, `subprocess.Popen`, `eval`, `exec`, direct socket creation, writing to system paths, access to `winreg`, or code that modifies autorun/startup.
- Files of concern: `keylogger_detector.py`, any `*.exe` bundled, scripts that import `pywin32`.

To quickly search (PowerShell):
```powershell
Select-String -Path .\* -Pattern "os.system","subprocess","eval","exec","winreg","CreateProcess" -SimpleMatch -List
```

### 2) Create an isolated environment
On Windows (PowerShell):
```powershell
cd path\to\KScan-main\KScan-main
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

On Linux/macOS (if scripts are compatible - note pywin32 is Windows-only):
```bash
cd /path/to/KScan-main/KScan-main
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### 3) Dry-run (safe)
I added `run_demo.py` which **does not** perform scans. It parses config files and prints the actions the real scripts would take.
Run:
```bash
python run_demo.py
```
Observe output and confirm paths, targets, and options are what you expect.

### 4) Run actual modules (only after review and in isolated env)
Example (Windows):
```powershell
# example: run host discovery - replace with real script name and args
python host_discovery.py --targets 192.168.1.0/24 --safe-mode
```
**Only run one module at a time.** Monitor network and system behavior.

---

## Preparing for GitHub

### .gitignore included handles:
- Virtual environment directories
- Python bytecode
- Common OS files

To push to GitHub:

1. Create a repository on GitHub (via web UI or `gh` CLI).
2. From inside the project root:
```bash
git init
git add .
git commit -m "Initial import of KScan project (safe-run wrappers & README)"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/<REPO-NAME>.git
git push -u origin main
```
If using `gh` CLI:
```bash
gh repo create <REPO-NAME> --public --source=. --remote=origin --push
```

---

## Files I added
- `README.md` (this file)
- `run_demo.py` (safe dry-run)
- `.gitignore`
- `setup.sh` (Linux/macOS helper)
- `setup.ps1` (Windows PowerShell helper)

---

## If you want me to:
- Create a nicer `README.md` with screenshots and usage examples (I can generate).
- Improve a specific script (e.g., add safe CLI parsing to `kscan.py`) — tell me which file and I will modify it.
- Prepare the exact `git` commands tailored to your GitHub username (provide username) and create a `LICENSE` file (MIT suggested).

I will NOT run any scanning or potentially harmful code for you. If you want to run it locally, follow the safety steps above.
