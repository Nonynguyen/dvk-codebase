#!/bin/bash
# anh.sh <ten> <zoom> <goc:khung,...> [thêm vào hash]: nhiều khung trong một lần tải trang
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
S="$DVK/Luu_tu_nhap/tam"; rm -f "$S/m_$1.png"; timeout 100 "/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --user-data-dir="$S/cr_$1" --use-angle=d3d11 --enable-logging=stderr --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=20000 --timeout=60000 --screenshot="$S/m_$1.png" "file:///$DVK/vfx/fire/mockup/index.html#to=$3&z=$2$4" 2>&1 | grep CONSOLE | cut -c1-400 | head -5; ls -la "$S/m_$1.png" | cut -c25-60
