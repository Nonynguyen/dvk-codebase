#!/bin/bash
# Nhap mot lan: vai hau ky, AO vai, AO mieng_vai_tay, cuong do tan xa da. Roi chup bo anh cuoi. ap_dung.sh <thu muc vai> <thu muc ao> <CuongDoSSS>
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
R=$DVK; A=$R/pipeline/a12; G=$R/Luu_tu_nhap/_truoc_A12; T=$R/models/nhan-vat/textures/Knight; B=$R/pipeline/ue_final/dvk_bang.py
bash $R/pipeline/ue_final/khoa.sh lay a12 3000 || exit 9; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a12' EXIT; export GIU_KHOA=1
for f in T_Cloth_BC T_Cloth_N T_Cloth_ORM T_ArmorUpper_ORM; do [ -f $G/$f.png ] || cp -p $T/$f.png $G/$f.png; cmp -s $T/$f.png $G/$f.png || { echo "$f khac ban sao luu, DUNG"; exit 8; }; done
cp -p $B $G/dvk_bang_$(date +%H%M).py; grep -q CuongDoSSS $B || sed -i "s/dict(KenhSSS=(1, 0, 0))/dict(KenhSSS=(1, 0, 0), CuongDoSSS=$3)/; s/dict(KenhSSS=(0, 1, 0))/dict(KenhSSS=(0, 1, 0), CuongDoSSS=$3)/" $B; grep -o "CuongDoSSS=[.0-9]*" $B
cp "$1"/T_Cloth_BC.png "$1"/T_Cloth_N.png $T/; cp "$2"/T_Cloth_ORM.png "$2"/T_ArmorUpper_ORM.png $T/
A12_TEN=ap_dung A12_DA=1 bash $A/ue.sh py $DVK/pipeline/a12/nhap_lai.py && bash $A/ue.sh chup $DVK/pipeline/a12/kh_cuoi.json 150
