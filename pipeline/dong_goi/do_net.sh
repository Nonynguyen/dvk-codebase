#!/bin/bash
# Do do net o 2560x1440: moi diem mot lan mo game, sau ca noi tiep nhau cung goc may.  [ID=<build_id>] bash do_net.sh [thu muc] [diem...]
# Moi ca 2200 khung: doi thong so, chup o khung +300, do tu +420 toi het ca. Ca cuoi lap lai ca dau de biet nhieu.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G; RX=2560; RY=1440
R=${1:-kit/reports/A24/net}; shift; DIEM=${*:-P06 P08}; mkdir -p $R/goc $R/anh $R/log; chep_sach || exit 1; SV="$NAY/Windows/DaoVongKiem/Saved"
CA="62.5:-1 75:-1 75:0.5 85:-1 100:-1 62.5:-1"; DAU=900; DAI=2200
for P in $DIEM; do
  C="1:scalability 3,2:r.VSync 0,3:t.MaxFPS 0,100:$(python $DG/diem.py $P),101:Walk,200:r.SetRes,201:r.Shadow.Virtual.ResolutionLodBiasDirectional"; k=$DAU
  for c in $CA; do C="$C,$k:r.ScreenPercentage ${c%:*},$((k+1)):r.Tonemapper.Sharpen ${c#*:},$((k+5)):r.ScreenPercentage,$((k+6)):r.Tonemapper.Sharpen,$((k+300)):Shot"; k=$((k+DAI)); done
  het=$(( $(date +%s) + ${CHO_GPU:-900} )); RANH=0
  while :; do lay; gpu_ranh && { RANH=1; break; }; [ "$BO_QUA_GPU" = 1 ] && break; tra; [ $(date +%s) -ge $het ] && { echo "$P: GPU KHONG RANH ($GPU_TB%), CHUA DO"; continue 2; }; sleep 15; done
  N1=$(tai_nen | tr '\n' ' '); rm -rf "$SV/Profiling" "$SV/Screenshots"
  choi 330 $W/$R/log/$P.log -csvGpuStats -csvCaptureFrames=$k -ExitAfterCsvProfiling -csvExecCmds="$C"
  N2=$(tai_nen | tr '\n' ' '); tra; F=$(ls "$SV"/Profiling/CSV/*.csv 2>/dev/null | head -1); [ -n "$F" ] || { echo "$P: KHONG CO CSV"; continue; }
  cp "$F" $R/goc/$P.csv; i=0; for a in "$SV"/Screenshots/*/*.png; do i=$((i+1)); cp "$a" $R/anh/${P}_$i.png; done
  echo "$P | GPU ranh truoc luot $RANH ($GPU_TB%) | truoc: $N1| sau: $N2| anh $i"; python $DG/bang_net.py $R $P $DAU $DAI $CA; done
