#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
TARGET="${CODEX_HOME:-$HOME/.agents}/skills/insight-deck"

mkdir -p "$(dirname "$TARGET")"
ln -sfn "$ROOT/insight-deck" "$TARGET"

echo "Installed insight-deck -> $TARGET"
echo "Workers are internal; only the orchestrator skill is linked."
