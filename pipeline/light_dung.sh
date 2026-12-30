#!/bin/bash
# Dung lai AS_Light1..4 trong Blender va to anh kiem. light_dung.sh [anh=1]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"; O=anims/kiem/fbx/V4_light; T=kit/reports/LIGHT/blender; mkdir -p $O $T/k
"$BL" -b --factory-startup --disable-autoexec models/nhan-vat/blender/Knight_Rig.blend --python-exit-code 1 -P anims/kiem/script/a10_light.py -- $DVK/anims/kiem/blender/Knight_Light.blend > $O/log.txt 2>&1 || { grep -E "Error|File" $O/log.txt; exit 1; }
grep -E "CHAN AS_L|^CBK|^CB AS|^CB bap" $O/log.txt | cut -c1-900
[ "${1:-1}" = 1 ] || exit 0
for c in 1 2 3 4; do ( "$BL" -b --factory-startup --disable-autoexec anims/kiem/blender/Knight_Light.blend -P anims/kiem/script/a10_render.py -- $DVK/$T/k AS_Light$c 0:truoc,-90:ben 2 300x300 3.4 > /dev/null 2>&1; for v in truoc ben; do ffmpeg -v error -y -i $T/k/AS_Light${c}_${v}_%03d.png -vf "tile=8x3" -frames:v 1 $T/${v}_$c.png; done ) & done; wait
