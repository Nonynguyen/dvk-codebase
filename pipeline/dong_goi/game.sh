#!/bin/bash
# source tep nay sau hang_doi.sh. Chay ban dong goi tu ban chep sach, khong chay ngay trong Build/.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
export MSYS_NO_PATHCONV=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1
DG=$DVK/pipeline/dong_goi; W=$DVK; ID=${ID:-$(cat $G/Build/MOI_NHAT.txt 2>/dev/null)}
SACH="$DVK/Luu_tu_nhap/chay_thu"; [ -n "$DVK_SACH" ] && SACH="$DVK_SACH"
NAY="$SACH/$ID"
chep_sach() { [ -n "$ID" ] && [ -f $G/Build/$ID/build_manifest.json ] || { echo "KHONG CO BAN $ID"; exit 2; }
  [ -d "$NAY/Windows" ] || { mkdir -p "$NAY" && cp -r $G/Build/$ID/Windows "$NAY/"; }; python $DG/ban_ke.py kiem "$NAY" $W/Build/$ID/build_manifest.json; }
giet() { powershell.exe -NoProfile -Command "Get-Process | ? { \$_.Path -like '*chay_thu*$ID*' } | Stop-Process -Force"; }      # chi tien trinh cua ban chep nay
# trong luc choi, neu co game hay editor DaoVongKiem khac chay thi ghi gio vao chung.txt
canh_khac() { rm -f "$NAY/chung.txt"; while :; do sleep 6; powershell.exe -NoProfile -Command "if (Get-Process DaoVongKiem* -EA SilentlyContinue | ? { \$_.Path -and \$_.Path -notlike '*chay_thu*$ID*' }) { Get-Date -f HH:mm:ss }" | tr -d '\r' | head -1 > "$NAY/chung.tam"; [ -s "$NAY/chung.tam" ] && cp "$NAY/chung.tam" "$NAY/chung.txt"; done; }
# choi <giay toi da> <log> [tham so...]
choi() { local t=$1 lg=$2; shift 2; [ "$KHO" = 1 ] && { echo "[kho] ${#lg} $lg | $*"; [ -n "$KHO_CSV" ] && { mkdir -p "$NAY/Windows/DaoVongKiem/Saved/Profiling/CSV"; cp "$KHO_CSV" "$NAY/Windows/DaoVongKiem/Saved/Profiling/CSV/a.csv"; }; return 0; }; canh_khac & local pc=$!; timeout $t "$NAY/Windows/DaoVongKiem.exe" ${CUA_SO:--RenderOffscreen} -windowed -ResX=${RX:-1920} -ResY=${RY:-1080} -unattended -nosplash ${AUTO:--DVKNoAuto} ${TIENG:--nosound} -DisablePlugins=XInputDevice,GameInput,GameInputWindows \
   -abslog="$lg" "$@" > /dev/null 2>&1; local r=$?; [ $r = 124 ] && giet; kill $pc 2>/dev/null; wait $pc 2>/dev/null; CHUNG=$(cat "$NAY/chung.txt" 2>/dev/null); echo "thoat $r $(date +%T)${CHUNG:+ | BO KET QUA: co ban khac chay cung luc $CHUNG}"; }
[ "$KHO" = 1 ] && KHOA=/dev/null
lay() { [ "$KHO" = 1 ] || xep_hang ban_choi ${CHO:-3600} && CO=1 || [ "$KHO" = 1 ] || { echo "KHONG LAY DUOC KHOA"; exit 9; }; }
tra() { [ -n "$CO" ] && bash $KHOA nha ban_choi; CO=""; }; trap tra EXIT
nguon_on() { :; }      # chay ban da dong goi khong phu thuoc C++ dang sua
tai_nen() { nvidia-smi --query-gpu=utilization.gpu,memory.used,clocks.sm,temperature.gpu --format=csv,noheader; powershell.exe -NoProfile -Command "'CPU '+[int](Get-CimInstance Win32_Processor).LoadPercentage+'%, RAM trong '+[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)+' GB'" | tr -d '\r'; }
gpu_ranh() { local s=0 i; for i in 1 2 3 4 5; do s=$((s+$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1))); sleep 1; done; GPU_TB=$((s/5)); [ $GPU_TB -le ${NGUONG_GPU:-12} ]; }
