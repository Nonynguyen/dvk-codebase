#!/bin/bash
# Thu toc do chuot, dao camera tay cam, luu tuy chinh, D-pad xuong. Chay ngam, khong dung ban phim that.  [ID=<build_id>] bash thu_tuy_chinh.sh [thu muc]
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G
R=${1:-kit/reports/A23/01/tuy_chinh}; mkdir -p $R/lan1 $R/lan2; chep_sach || exit 1; lay; SV="$NAY/Windows/DaoVongKiem/Saved"; rm -rf "$SV"
for i in 1 2; do rm -rf "$SV/Screenshots"; choi 100 $W/$R/lan$i/game.log -csvCaptureFrames=30000 -csvExecCmds="$(python $DG/thu_tuy_chinh.py lenh $i | tr -d '\r')"; cp "$SV"/Screenshots/*/*.png $R/lan$i/; cp "$SV"/Config/Windows/GameUserSettings.ini $R/lan$i/; sleep 2; done; tra
grep -A4 '^\[DVK\]' $R/lan2/GameUserSettings.ini; python $DG/thu_tuy_chinh.py kiem $R | tee $R/ket_qua.txt
