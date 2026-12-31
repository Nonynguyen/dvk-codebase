#!/bin/bash
# Chụp và đo thời tiết trong game thật.   bash thu_game.sh <tên lượt> <cảnh,...> <kiểu,...> [do]     Ảnh ra Luu_tu_nhap/thoi_tiet/game/<tên lượt>
# NHAP_AM=1: nhập tiếng trước (b13). Khóa mang tên riêng thoi_tiet: hai phiên cùng dùng tên "canh" sẽ lọt vào cùng lúc.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd "$DVK"; O="$DVK/Luu_tu_nhap/thoi_tiet/game/$1"; mkdir -p "$O"; PYTHONIOENCODING=utf-8 python vfx/weather/script/ke_hoach.py "$O" "$O/kh.json" "$2" "$3" $4 || exit 2
for i in 1 2 3 4 5 6; do bash pipeline/ue_final/khoa.sh lay thoi_tiet 540 && ok=1 && break; done; [ -n "$ok" ] || { echo "chua toi luot"; exit 9; }
trap 'bash "$DVK/pipeline/ue_final/khoa.sh" nha thoi_tiet' EXIT; export KHOA_SAN=1
[ -n "$NHAP_AM" ] && { bash pipeline/ue_final/ue_canh.sh py b13_thoi_tiet; cat pipeline/ue_final/ket_qua/b13_thoi_tiet.log; }
bash pipeline/ue_final/ue_canh.sh chup "$O/kh.json" 215; cp pipeline/ue_final/ket_qua/game_chup.log "$O/game.log"; grep -aE "Thoi tiet|DVKWeather|Shader.*[Ee]rror" "$O/game.log" | cut -c1-300 | head -20
