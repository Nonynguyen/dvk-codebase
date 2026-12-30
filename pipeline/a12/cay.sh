#!/bin/bash
# Nhu thu_a14_a15.sh mode cay, nhung lay khoa ten a12 (khong dung chung ten dieu_phoi). cay.sh <ten luot>
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; O="$DVK/kit/reports/A15/$1"; mkdir -p "$O"
bash pipeline/ue_final/khoa.sh lay a12 3000 || exit 9; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a12' EXIT
timeout 230 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$DVK/game/DaoVongKiem/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -unattended -DVKTest -DVKMode=cay -DVKOut="$O" -stdout > "$O/ue.log" 2>&1; echo "thoat $? $(date +%T)"; ls "$O"
