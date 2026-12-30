#!/bin/bash
# Sau khi doi .uproject hoac ini: mot luot -game ngan bang editor vao map mac dinh, xem DLL nap duoc va 0 loi.  bash thu_editor.sh [thu muc bao cao]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; cd $G; export MSYS_NO_PATHCONV=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1
R=${1:-kit/reports/A23/01/editor}; mkdir -p $R; O=$DVK/$R; CO=""; tra() { [ -n "$CO" ] && bash $KHOA nha dong_goi; CO=""; }; trap tra EXIT
xep_hang dong_goi ${CHO:-3600} 1 && CO=1 || { echo "KHONG LAY DUOC KHOA"; exit 9; }
python pipeline/dong_goi/cau_hinh.py --ghi | tee $R/cau_hinh.txt
timeout 200 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$DVK/game/DaoVongKiem/DaoVongKiem.uproject" -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -nosound -unattended -DisablePlugins=XInputDevice,GameInput,GameInputWindows \
  -DVKTest -DVKMode=trong -DVKOut=$O -abslog=$O/game.log -stdout > /dev/null 2>&1; echo "thoat $? $(date +%T)"; tra
python pipeline/dong_goi/kiem_log.py $R/game.log --editor | tee $R/kiem_log.txt
