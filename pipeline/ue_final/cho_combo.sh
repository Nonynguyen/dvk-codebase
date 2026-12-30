#!/bin/bash
# Cho du 5 clip combo 142 xuong roi nhap va thu. $1: thu muc anh
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; S=models/nhan-vat/fbx/Hair_xuong/Anim_v3_dot3
until [ "$(ls $S/AS_Combo[1-5].fbx 2>/dev/null | wc -l)" = 5 ] && [ -f $S/READY.txt ]; do sleep 3; done
a=0; b=$(du -b $S/AS_Combo*.fbx | md5sum); until [ "$a" = "$b" ]; do a=$b; sleep 4; b=$(du -b $S/AS_Combo*.fbx | md5sum); done
cp $S/AS_Combo[1-5].fbx anims/kiem/fbx/V3/
python -X utf8 -c "
import json
p='anims/kiem/fbx/V3/anim_info.json';a=json.load(open(p,encoding='utf8'));d=json.load(open('anims/kiem/fbx/goc/dot3/anim_info.json',encoding='utf8'))['clip'];a['clip'].update(d);json.dump(a,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
for k,v in d.items(): print(k,'dai',v.get('dai_s'),'dinh',v.get('notify_luoi_nhanh_nhat_s'),'noi khung',v.get('khung_noi'),'blend',v.get('blend_noi_s'))"
cat $S/READY.txt | cut -c1-300
bash pipeline/ue_final/dung_va_thu.sh $1
