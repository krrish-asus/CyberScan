#!/usr/bin/env bash
# setup.sh - create venv and install requirements (Linux/macOS)
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
if [ -f requirements.txt ]; then
  pip install -r requirements.txt
else
  echo "No requirements.txt found"
fi
echo "Setup complete. Activate with: source .venv/bin/activate"
