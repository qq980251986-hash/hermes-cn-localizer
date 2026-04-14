#!/bin/bash
# Hermes 命令汉化脚本
# 用法: ./localize.sh
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
HERMES_VENV="$HOME/.hermes/hermes-agent/venv/bin/python"

echo "=== Hermes CN Localizer ==="

if [ ! -f "$HERMES_VENV" ]; then
    echo "[error] Hermes venv not found"
    exit 1
fi

"$HERMES_VENV" "$SKILL_DIR/localize.py" "$@"

echo ""
echo "Restarting gateway..."
hermes gateway restart

echo ""
echo "Done."
