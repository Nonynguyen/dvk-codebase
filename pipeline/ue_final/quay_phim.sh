#!/bin/bash
# Quay phim trong game bang chuoi anh. $1: thu muc ra (duoi kit/reports), $2: ten tep mp4, $3..: tham so game (vd -DVKMode=clip)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; export MSYS_NO_PATHCONV=1; O="$DVK/kit/reports/$1"; N=$2; shift 2; mkdir -p "$O"; P="$DVK/game/DaoVongKiem"; S="$P/Saved/Screenshots/WindowsEditor"
until bash pipeline/ue_final/khoa.sh lay quay_phim 600; do :; done; trap 'bash pipeline/ue_final/khoa.sh nha quay_phim' EXIT
mkdir -p "$S"; rm -f "$S"/MovieFrame*.png "$S"/MovieFrame*.bmp
timeout 235 "$DVK_UE/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$P/DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 -game -RenderOffscreen -windowed -ResX=1280 -ResY=720 -nosplash -unattended -benchmark -fps=30 -dumpmovie -DVKTest -DVKOut="$O/$N" "$@" -stdout > "$O/$N.log" 2>&1; echo "thoat $? $(date +%T)"
# Doi khung sang thu muc rieng TRUOC khi nha khoa, de luot sau khong ghi de
K="$P/Saved/Khung_$$"; mkdir -p "$K"; find "$S" -maxdepth 1 -name 'MovieFrame*' -exec mv -t "$K" {} +
bash pipeline/ue_final/khoa.sh nha quay_phim; trap - EXIT; ls "$K" | wc -l; F=$(ls "$K" | grep -E "^MovieFrame[0-9]{5}[.]" | head -1); X="${F##*.}"
[ -n "$F" ] && ffmpeg -y -loglevel error -framerate 30 -start_number $((10#$(echo "$F" | grep -oE '[0-9]+' | head -1))) -i "$K/MovieFrame%05d.$X" -c:v libx264 -crf 20 -pix_fmt yuv420p "$O/$N.mp4" && ls -l "$O/$N.mp4" && rm -f "$K"/MovieFrame* && rmdir "$K"
