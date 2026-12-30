#!/bin/bash
# Thử phím đổi thời tiết trong game (thu_phim.py). Ảnh ở game/DaoVongKiem/Saved/Screenshots được chép ra Luu_tu_nhap/thoi_tiet/game/phim
# bash thu_phim.sh thu_dong <thư mục>: chụp lúc chạy, xoay camera (thu_dong.py)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd "$DVK"; export MSYS_NO_PATHCONV=1 PYTHONDONTWRITEBYTECODE=1 DVK_TT_OUT="$DVK/Luu_tu_nhap/thoi_tiet/game/${2:-phim}"; mkdir -p "$DVK_TT_OUT"; touch "$DVK_TT_OUT/.moc"
for i in 1 2 3 4 5 6; do bash pipeline/ue_final/khoa.sh lay thoi_tiet 540 && ok=1 && break; done; [ -n "$ok" ] || { echo "chua toi luot"; exit 9; }
trap 'bash "$DVK/pipeline/ue_final/khoa.sh" nha thoi_tiet' EXIT
timeout 150 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$DVK/game/DaoVongKiem/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1600 -ResY=900 -nosplash -nosound -unattended -DVKNoAuto -ForceEnablePython -ExecCmds="py $DVK/vfx/weather/script/${1:-thu_phim}.py" -stdout > "$DVK_TT_OUT/phim.log" 2>&1; echo "thoat $? $(date +%T)"
find game/DaoVongKiem/Saved/Screenshots -name '*.png' -newer "$DVK_TT_OUT/.moc" -exec cp {} "$DVK_TT_OUT/" \;; ls "$DVK_TT_OUT"
grep -aE "DVKPHIM|DVKDONG|Thoi tiet|Fatal|Assert" "$DVK_TT_OUT/phim.log" | sed 's/^\[[^]]*\]\[[^]]*\]//' | cut -c1-600
