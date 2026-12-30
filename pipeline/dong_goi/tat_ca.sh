#!/bin/bash
# MOT LENH khi noi dung chot: dong goi, mo thu hai lan, do ba diem, hoi quy, roi thu kho goi giao.
#   bash pipeline/dong_goi/tat_ca.sh [Development] [lan, vi du 02]
# Can tep pipeline/dong_goi/DUOC_COOK. Moi phan tu xep hang bang khoa.sh. Bao cao vao kit/reports/A23..A25/<lan>. Khong gom Delivery.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; cd $G; D=pipeline/dong_goi; CH=${1:-Development}; LAN=$2
[ -n "$LAN" ] || for n in $(seq -w 2 99); do [ -e kit/reports/A23/$n ] || [ -e kit/reports/A24/$n ] || [ -e kit/reports/A25/$n ] || { LAN=$n; break; }; done
export ID=dvk_$(date +%Y%m%d_%H%M)_$(echo $CH | cut -c1-4 | tr A-Z a-z); mkdir -p kit/reports/A23/$LAN; echo "ban $ID, bao cao lan $LAN"
bash $D/dong_goi.sh $CH $ID 2>&1 | tee kit/reports/A23/$LAN/dong_goi_tom_tat.txt; [ -f Build/$ID/build_manifest.json ] || { echo "DONG GOI HONG"; exit 1; }
cp Build/$ID/build_manifest.json kit/reports/A23/$LAN/
bash $D/chay_thu.sh kit/reports/A23/$LAN; bash $D/do_ba_diem.sh kit/reports/A24/$LAN; bash $D/do_rung.sh kit/reports/A24/$LAN; bash $D/hoi_quy.sh kit/reports/A25/$LAN
PYTHONIOENCODING=utf-8 python $D/gom_ban_giao.py $ID | tee kit/reports/A23/$LAN/gom_thu_kho.txt
