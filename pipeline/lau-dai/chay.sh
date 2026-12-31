#!/bin/bash
# bash chay.sh [bien_dich] [nhap] [di <thu muc>] [chup <ten> [giay]] : lan luot, dung khi loi
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
cd "$DVK"; export MSYS_NO_PATHCONV=1 PYTHONUTF8=1; U=pipeline/ue_final; K=$DVK/$U/ket_qua      # trong_game.py cần đường dẫn tuyệt đối
while [ $# -gt 0 ]; do case "$1" in
 bien_dich) bash $U/bien_dich.sh; shift;;
 nhap) bash $U/ue_canh.sh py nhieu_nhom DVK_NHOM=${NHOM:-b1_texture,b2_vat_lieu,b3_luoi,b5_canh}; shift; for n in b1_texture b2_vat_lieu b3_luoi b5_canh; do grep -aE "LOI|LỖI|lỗi" $K/$n.log 2>/dev/null | tail -8 | cut -c1-300; done; [ -f $K/nhieu_nhom.OK ] || { echo "NHAP HONG"; exit 3; };;
 di) mkdir -p "$2"; bash $U/ue_canh.sh game lang "$2" ${GIAY_DI:-560} -DVKFast -DVKLangTep=thu_laudai.csv $THEM_DI > "$2/di.log"; grep -cE "TOI " "$2/di.log"; grep -E "KET|THAT BAI|SAI TANG|LOI|thoat|Fatal|Assert" "$2/di.log" | head -40; shift 2;;
 chup) bash $U/ue_canh.sh chup $K/kh_ld_$2.json ${3:-300} | cut -c1-220 | tail -30; shift 3;;
 *) echo "khong hieu $1"; exit 2;; esac; done
