#!/bin/bash
# source tep nay. Xep hang bang khoa.sh (vao truoc duoc truoc), khong tu do hang.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
G=$DVK; KHOA=$G/pipeline/ue_final/khoa.sh; DUNG=$G/pipeline/dong_goi/DUNG
game_mo() { powershell.exe -NoProfile -Command "@(Get-CimInstance Win32_Process | ? { \$_.Name -match '^(UnrealEditor|UnrealEditor-Cmd|DaoVongKiem.*)\.exe$' -and \$_.CommandLine -match 'DaoVongKiem' -and @(${BO_QUA_PID:-0}) -notcontains \$_.ProcessId }).Count" | tr -d '\r'; }
nguon_on() { local d=$G/game/DaoVongKiem/Binaries/Win64/UnrealEditor-DaoVongKiem.dll; [ -f $d ] && [ -z "$(find $G/game/DaoVongKiem/Source \( -name '*.cpp' -o -name '*.h' -o -name '*.inl' -o -name '*.cs' \) -newer $d)" ]; }   # C++ sua do thi chua dong goi
# xep_hang <ten> [toi da giay] [1 = can nguon C++ khop DLL]. Tao tep pipeline/dong_goi/DUNG de chan.
xep_hang() { local het=$(( $(date +%s) + ${2:-3600} ))
  while [ $(date +%s) -lt $het ]; do [ -e $DUNG ] && { echo "co tep DUNG"; return 1; }
    if [ "$3" = 1 ] && ! nguon_on; then [ -n "$_nhac" ] || { _nhac=1; echo "DANG CHO: C++ moi hon DLL editor, hay bien dich editor truoc (pipeline/ue_build.bat)"; }; sleep 5; continue; fi
    bash $KHOA lay $1 120 >/dev/null || continue
    [ ! -e $DUNG ] && [ "$(game_mo)" = 0 ] && { [ "$3" != 1 ] || nguon_on; } && { echo "co khoa $1 $(date +%T)"; return 0; }
    bash $KHOA nha $1; echo "tra khoa: con cua so DaoVongKiem hoac nguon C++ dang doi $(date +%T)"; sleep 20; done; return 1; }
