#!/bin/bash
# Xuat than + vai cho AS_Light. light_xuat.sh [AS_Light4 | AS_Light1,AS_Light2...]  -> anims/kiem/fbx/V4_light/Anim
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; BL="$DVK_BLENDER"; O=$DVK/anims/kiem/fbx/V4_light/than
"$BL" -b --factory-startup --disable-autoexec anims/kiem/blender/Knight_Light.blend --python-exit-code 1 -P anims/kiem/script/a10_export.py -- $O AS_Light1,AS_Light2,AS_Light3,AS_Light4 2>&1 | grep -E "Error|XUAT" | head
"$BL" -b --factory-startup --disable-autoexec anims/kiem/blender/Knight_Light.blend --python-exit-code 1 -P anims/kiem/script/a10_light_info.py -- $O 2>&1 | grep -E "Error|INFO"
python -X utf8 models/nhan-vat/script/a09_clips.py anims/kiem/fbx/V4_light/than anims/kiem/fbx/V4_light/Anim ${1:+--chi $1} --so 2 --ram 4 --them anims/kiem/fbx/V3 2>&1 | tail -20 | cut -c1-700
