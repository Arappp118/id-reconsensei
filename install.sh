#!/usr/bin/env bash
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_PATH="$DIR/reconsensei.py"
TARGET_BIN="$HOME/.local/bin/reconsensei"

echo "[+] Memasang ReconSensei v3.0..."
chmod +x "$BIN_PATH"
mkdir -p "$HOME/.local/bin"
ln -sf "$BIN_PATH" "$TARGET_BIN"

echo "[✓] Instalasi berhasil! binary terpasang di: $TARGET_BIN"
echo "[i] Jalankan dengan mengetik: reconsensei"
