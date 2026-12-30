#!/bin/bash
# Bai thu dieu khien va chem (A14, A15) tren dao that. $1: ten luot, $2: mode (mac dinh slash)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; M=${2:-slash}; O="$DVK/kit/reports/A15/$1"; mkdir -p "$O"
until bash pipeline/ue_final/khoa.sh lay dieu_phoi 600; do :; done; trap 'bash pipeline/ue_final/khoa.sh nha dieu_phoi' EXIT
timeout 230 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$DVK/game/DaoVongKiem/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -unattended -DVKTest -DVKMode=$M -DVKOut="$O" -stdout > "$O/ue.log" 2>&1; echo "thoat $? $(date +%T)"
grep -aE "DVKTEST|Fatal|Assert" "$O/ue.log" | cut -c30-300
