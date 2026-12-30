#!/bin/bash
# A25: hoi quy tren ban dong goi.  [ID=<build_id>] bash hoi_quy.sh [thu muc bao cao] [phan...]
# phan: vong1 vong2 vong3 (di va ve P01-P18, moi vong mot lan mo game moi, thoi gian x6)
#       that_di that_ve (mot vong o toc do that, tach hai luot de moi luot duoi 4 phut)
#       chem (10 don dung, 10 don di, giu chuot 3 s, bam don, ngat, thieu montage, dieu khien)  tuong (5 huong ra bien)  cay (camera goc cay)
# Moi phan lay va nha khoa rieng. Phan nao chua chay thi trong test_log.csv van la NOT_RUN.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G
R=${1:-kit/reports/A25/01}; shift; PHAN=${*:-vong1 vong2 vong3 that_di that_ve chem tuong cay}; mkdir -p $R; chep_sach || exit 1; export RX=${RX:-1280} RY=${RY:-720}
for p in $PHAN; do
  case $p in
   vong*) M="-DVKMode=route -DVKFast"; t=230;; that_di) M="-DVKMode=doan -DVKFrom=1 -DVKTo=18"; t=238;; that_ve) M="-DVKMode=doan -DVKFrom=18 -DVKTo=1 -DVKRun"; t=200;;
   chem) M="-DVKMode=slash"; t=230;; tuong) M="-DVKMode=walls -DVKFast"; t=200;; cay) M="-DVKMode=cay"; t=150;; *) echo "khong co phan $p"; continue;; esac
  O=$W/$R/$p; mkdir -p $R/$p; rm -f $R/$p/test_log.txt; lay; tai_nen | tr '\n' ' ' > $R/$p/nen.txt
  echo "== $p"; choi $t $O/game.log -DVKTest $M -DVKOut=$O; tra; [ -f $R/$p/test_log.txt ] && grep -aE "KET|THAT BAI|TONG|GIU|BAM|NGAT|THIEU|TUONG|KHUNG|LOI|CAMERA|SHIFT|W theo" $R/$p/test_log.txt | cut -c1-240 || echo "KHONG CO test_log"
done
python $DG/hoi_quy.py $R $ID
