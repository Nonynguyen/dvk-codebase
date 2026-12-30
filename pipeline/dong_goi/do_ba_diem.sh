#!/bin/bash
# A24: do P06, P14, P18 trong ban dong goi.  [ID=<build_id>] [MUC=3] bash do_ba_diem.sh [thu muc bao cao] [diem...]
# Moi diem mot lan mo game: dich chuyen o khung 100, cho tai 10 s sau khung 400, do GIAY giay (35). Goc may trung DVKMode=shots.
# MUC: 3 Epic (mac dinh, theo nguoi dieu phoi), 2 High (theo phieu). CHO_GPU=giay cho GPU ranh (900). NGUONG_GPU=12 (%). BO_QUA_GPU=1 do ca khi GPU ban, ket qua ghi khong hop le.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
source $DVK/pipeline/dong_goi/hang_doi.sh; source $G/pipeline/dong_goi/game.sh; cd $G
R=${1:-kit/reports/A24/01}; shift; DIEM=${*:-P06 P14 P18}; MUC=${MUC:-3}; GIAY=${GIAY:-35}; mkdir -p $R/goc $R/log $R/anh; chep_sach || exit 1; SV="$NAY/Windows/DaoVongKiem/Saved"
for P in $DIEM; do
  LENH=$(python $DG/diem.py $P); K=4500; H=$R/$P.json; T=${P}_m$MUC; [ $MUC = 3 ] && T=$P
  for lan in 1 2 3; do
    het=$(( $(date +%s) + ${CHO_GPU:-900} )); while :; do lay; if gpu_ranh; then RANH=1; break; fi; RANH=0; tra; [ "$BO_QUA_GPU" = 1 ] && { lay; break; }; [ $(date +%s) -ge $het ] && { echo "$P: GPU KHONG RANH ($GPU_TB%), CHUA DO"; continue 3; }; sleep 15; done
    N1=$(tai_nen | tr '\n' ' '); rm -rf "$SV/Profiling" "$SV/Screenshots"
    choi 230 $W/$R/log/$T.log -csvGpuStats -csvCaptureFrames=$K -ExitAfterCsvProfiling -csvExecCmds="1:scalability $MUC,2:r.VSync 0,3:t.MaxFPS 0,100:$LENH,101:Walk,300:getall CapsuleComponent RelativeLocation,301:r.ScreenPercentage,302:sg.ShadowQuality,303:sg.GlobalIlluminationQuality,304:r.SetRes,305:r.Shadow.Virtual.ResolutionLodBiasDirectional,400:Shot"
    N2=$(tai_nen | tr '\n' ' '); tra; C=$(ls "$SV"/Profiling/CSV/*.csv 2>/dev/null | head -1); [ -n "$C" ] || { echo "$P: KHONG CO CSV"; break; }
    cp "$C" $R/goc/$T.csv; cp "$SV"/Screenshots/*/*.png $R/anh/$T.png 2>/dev/null
    J=$(python $DG/chuan_hoa_csv.py do $R/goc/$T.csv $R/$T.csv 401 10 $GIAY); r=$?; echo "$T lan $lan: $J"
    [ $r = 0 ] && { python $DG/perf.py them $R $T $ID $MUC $RANH "$N1" "$N2" "$J"; break; }
    K=$(python -c "import json,sys; j=json.loads(sys.argv[1]); print(min(20000, max(int($K*1.3), int(j['fps']*(10+$GIAY+8))+500)))" "$J"); [ -n "$K" ] || break; done; done
python $DG/perf.py bang $R
