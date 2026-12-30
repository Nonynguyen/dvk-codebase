#!/bin/bash
# Cho READY.txt cua dot2/dot3 (142 xuong) doi so voi dau da nhap, roi nhap va thu mot lan. $1: thu muc anh
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; R=models/nhan-vat/fbx/Hair_xuong; T=pipeline/ue_final/khoa_clip; mkdir -p $T
[ "$2" = moc ] && for d in dot2 dot3; do cp -p $R/Anim_v3_$d/READY.txt $T/$d; done
doi(){ for d in dot2 dot3; do f=$R/Anim_v3_$d/READY.txt; [ -f $f ] && [ "$(stat -c %Y $f)" != "$(stat -c %Y $T/$d 2>/dev/null)" ] && echo $d; done; }
until [ -n "$(doi)" ]; do sleep 3; done; sleep 5
for d in $(doi); do echo "moi: $d"; cp $R/Anim_v3_$d/AS_*.fbx anims/kiem/fbx/V3/; cp -p $R/Anim_v3_$d/READY.txt $T/$d
python -X utf8 -c "
import json
p='anims/kiem/fbx/V3/anim_info.json';a=json.load(open(p,encoding='utf8'));a['clip'].update(json.load(open('anims/kiem/fbx/goc/$d/anim_info.json',encoding='utf8'))['clip']);json.dump(a,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)"; done
bash pipeline/ue_final/dung_va_thu.sh $1
