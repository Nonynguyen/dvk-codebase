#!/bin/bash
# Dung 8 clip AS_Dash_* va to anh kiem.  dash_dung.sh <thu muc tam> [F,L,...]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; S=$1; C=${2:-F,FL,FR,L,R,B,BL,BR}; BL="$DVK_BLENDER"; mkdir -p "$S/k"
"$BL" -b --factory-startup --disable-autoexec models/nhan-vat/blender/Knight_Rig.blend --python-exit-code 1 -P anims/kiem/script/a10_dash.py -- "$S/dash.blend" $C > "$S/dash_log.txt" 2>&1 || { grep -E "Error|File|line" "$S/dash_log.txt"; exit 1; }
grep -E "^KIEM" "$S/dash_log.txt"; n=0
for c in ${C//,/ }; do ( "$BL" -b --factory-startup --disable-autoexec "$S/dash.blend" -P anims/kiem/script/a10_dash_render.py -- "$S/k" AS_Dash_$c 180:sau,-90:cheo 2 300x260 3.2 > "$S/r_$c.txt" 2>&1; for v in sau cheo; do ffmpeg -v error -y -i "$S/k/AS_Dash_${c}_${v}_%03d.png" -vf "tile=7x2" -frames:v 1 "$S/${v}_$c.png"; done; ffmpeg -v error -y -i "$S/sau_$c.png" -i "$S/cheo_$c.png" -filter_complex vstack "$S/to_$c.png" ) & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait; ls "$S"/to_*.png
