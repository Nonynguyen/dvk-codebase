#!/bin/bash
# chup.sh <goc> <khung> <ten>: chụp trang bằng trình duyệt ẩn
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
S="$DVK/Luu_tu_nhap/tam"; timeout 80 "/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --user-data-dir="$S/cr_$3" --use-angle=d3d11 --enable-logging=stderr --hide-scrollbars --window-size=1500,1500 --virtual-time-budget=60000 --timeout=60000 --screenshot="$S/m_$3.png" "file:///$DVK/vfx/fire/mockup/index.html#goc=$1&t=$2" 2>&1 | grep CONSOLE | cut -c1-400 | head -5
