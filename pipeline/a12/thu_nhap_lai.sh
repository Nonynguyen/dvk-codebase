#!/bin/bash
# Phieu A12 buoc 5: doi nham cua PK (xich) ra ban cuc nham, ghi de cung ten, nhap, chup, roi tra nguyen ban va nhap lai. Mot luot khoa, luon tra ban goc khi thoat.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
R=$DVK; A=$R/pipeline/a12; T=$R/models/nhan-vat/textures/Knight/T_PK_ORM.png; G=$R/Luu_tu_nhap/_truoc_A12/T_PK_ORM.png
bash $R/pipeline/ue_final/khoa.sh lay a12 3000 || exit 9; tra(){ [ -f $G ] && cp -p $G $T; bash $R/pipeline/ue_final/khoa.sh nha a12; }; trap tra EXIT; export GIU_KHOA=1
cp -p $T $G && cmp $T $G || exit 8
python -c "
from PIL import Image
r,g,b=Image.open('$DVK/Luu_tu_nhap/_truoc_A12/T_PK_ORM.png').convert('RGB').split();Image.merge('RGB',(r,g.point(lambda x:max(x,235)),b)).save('$DVK/models/nhan-vat/textures/Knight/T_PK_ORM.png')"
A12_TEN=doi_nham bash $A/ue.sh py $DVK/pipeline/a12/nhap_lai.py; bash $A/ue.sh chup $DVK/pipeline/a12/kh_nham.json 90
cp -p $G $T; bash $A/ue.sh py $DVK/pipeline/a12/slot_ue.py; A12_TEN=tra_lai bash $A/ue.sh py $DVK/pipeline/a12/nhap_lai.py; bash $A/ue.sh chup $DVK/pipeline/a12/kh_vai2.json 90; sha1sum $T $G
