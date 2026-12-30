#!/bin/bash
# Ban tho: 5 clip 74 xuong (vay dung yen) vao UE ngay de thu nhip; ban co vay do cho_combo.sh thay sau
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd $DVK; S=anims/kiem/fbx/goc/dot3
until [ "$(ls $S/AS_Combo[1-5].fbx 2>/dev/null | wc -l)" = 5 ] && python -X utf8 -c "import json,sys;c=json.load(open('$S/anim_info.json',encoding='utf8'))['clip'];sys.exit(0 if all('AS_Combo%d'%i in c for i in range(1,6)) else 1)" 2>/dev/null; do sleep 2; done
sleep 4
[ -f models/nhan-vat/fbx/Hair_xuong/Anim_v3_dot3/READY.txt ] && { echo "ban co vay da co, bo qua ban tho"; exit 0; }
cp $S/AS_Combo[1-5].fbx anims/kiem/fbx/V3/
python -X utf8 -c "
import json
p='anims/kiem/fbx/V3/anim_info.json';a=json.load(open(p,encoding='utf8'));d=json.load(open('$S/anim_info.json',encoding='utf8'))['clip'];a['clip'].update(d);json.dump(a,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
for k,v in d.items(): print(k,'dai',v.get('dai_s'),'dinh',v.get('notify_luoi_nhanh_nhat_s'),'noi khung',v.get('khung_noi'),'blend',v.get('blend_noi_s'))"
bash pipeline/ue_final/dung_va_thu.sh ue_combo_tho
