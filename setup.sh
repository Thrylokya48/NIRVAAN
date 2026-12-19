#!/usr/bin/env bash
set -euo pipefail

if [ -f ".deps-installed" ]; then
  echo "Dependencies already installed, skipping."
else
  echo "Installing Python dependencies..."
  python3 -m pip install --no-cache-dir -r requirements.txt
  touch .deps-installed
fi

mkdir -p data/raw data/processed data/external db output/figures output/reports notebooks scripts tests

echo "Setup complete."
