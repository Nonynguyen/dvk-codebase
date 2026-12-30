#!/bin/bash
# A/B r.AllowStaticLighting, mot luot khoa: B lam nong (bien dich shader), A, B. Khong sua ini. ab.sh <thu muc ra>
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
R=$DVK; A=$R/pipeline/a12; cd $A; bash $R/pipeline/ue_final/khoa.sh lay a12 3000 || exit 9; trap 'bash $DVK/pipeline/ue_final/khoa.sh nha a12' EXIT; export GIU_KHOA=1 RX=1920 RY=1080; t0=$(date +%s)
A12_TEN=nhap_vai2 bash ue.sh py $DVK/pipeline/a12/nhap_lai.py
export X='-ini:Engine:[/Script/Engine.RendererSettings]:r.AllowStaticLighting=False'
dau(){ find $R/game/DaoVongKiem/Content/DVK/V2/Maps -name "LV_DaoVongKiem_V2*" -type f -exec sha1sum {} + | sort | sha1sum | cut -c1-10; sha1sum $R/pipeline/ue_final/anh_sang.json | cut -c1-10; }
for l in nong a b; do echo "== $l map/anh_sang: $(dau | tr "\n" " ")"; python ke_hoach.py ab "$1/$l"; cp kh_ab.json kh_ab_$l.json; con=$((700-$(date +%s)+t0)); [ $con -lt 60 ] && { echo "HET 12 PHUT, dung truoc $l"; break; }
 [ $l = nong ] && g=$((con<420?con:420)) || g=$((con<200?con:200)); [ $l = a ] && unset THEM || export THEM="$X"; bash ue.sh chup $DVK/pipeline/a12/kh_ab_$l.json $g; echo "== $l xong sau $(($(date +%s)-t0)) s"; done
