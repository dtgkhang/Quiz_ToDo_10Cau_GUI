#!/usr/bin/env bash
set -euo pipefail

# Build a macOS app (not .exe). Run on macOS.
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
python3 -m PyInstaller --name QuizPyQt \
  --onefile --noconsole \
  --add-data "quiz_ui.ui:." \
  main.py

echo "Build done. See dist/QuizPyQt"
