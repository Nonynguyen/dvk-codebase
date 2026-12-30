#!/bin/bash
# A24, them: di bo P01 den P10 (rung) trong ban dong goi, 1920x1080, Epic.  [ID=<build_id>] bash do_rung.sh [thu muc bao cao] [tu] [den]
# So chinh lay tu dong KHUNG HINH cua may thu (cung thuoc voi kit/reports/A16/03/di_P01_P10: tb 14,4, p95 19,1 ms). CSV ghi 6000 khung de tach phan GPU.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G
R=${1:-kit/reports/A24/01}; A=${2:-1}; B=${3:-10}; T=di_P${A}_P$B; mkdir -p $R/goc $R/$T; chep_sach || exit 1; SV="$NAY/Windows/DaoVongKiem/Saved"
het=$(( $(date +%s) + ${CHO_GPU:-900} )); RANH=0
while :; do lay; gpu_ranh && { RANH=1; break; }; [ "$BO_QUA_GPU" = 1 ] && break; tra; [ $(date +%s) -ge $het ] && { echo "GPU KHONG RANH ($GPU_TB%), CHUA DO"; exit 3; }; sleep 15; done
N1=$(tai_nen | tr '\n' ' '); rm -rf "$SV/Profiling"
choi 225 $W/$R/$T/game.log -DVKTest -DVKMode=doan -DVKFrom=$A -DVKTo=$B -DVKOut=$W/$R/$T -csvGpuStats -csvCaptureFrames=6000 -csvExecCmds="1:scalability 3,2:r.VSync 0,3:t.MaxFPS 0,200:r.Shadow.Virtual.ResolutionLodBiasDirectional"
N2=$(tai_nen | tr '\n' ' '); tra; C=$(ls "$SV"/Profiling/CSV/*.csv 2>/dev/null | head -1)
{ echo "ban $ID | GPU ranh truoc luot: $RANH ($GPU_TB%) | nen truoc: $N1| nen sau: $N2"; grep -hE "Cau hinh do|Ti le dung|KHUNG HINH|TONG|LOI|ESC" $R/$T/test_log.txt; grep -aoE "r.Shadow.Virtual.ResolutionLodBiasDirectional = .*" $R/$T/game.log
  [ -n "$C" ] && { cp "$C" $R/goc/$T.csv; python $DG/chuan_hoa_csv.py do $R/goc/$T.csv $R/$T/khung_csv.csv 600 5 40; }; } | tee $R/$T/ket_qua.txt
