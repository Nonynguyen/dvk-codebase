# nhap.sh: nhap tai nguyen mode phep. Chay duoc trong WSL va Git Bash.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
export MSYS_NO_PATHCONV=1; cd "$DVK"; W="$(wslpath -m "$DVK" 2>/dev/null || echo "$DVK")"; U="$(wslpath -u "$DVK_UE" 2>/dev/null || echo "$DVK_UE")"
bash pipeline/ue_final/khoa.sh lay phep 60 || exit 1; trap 'bash pipeline/ue_final/khoa.sh nha phep' EXIT; mkdir -p Luu_tu_nhap/phep_ue
timeout ${HAN:-1500} "$U/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" "$W/game/DaoVongKiem/DaoVongKiem.uproject" -ExecutePythonScript="$W/pipeline/ue_phep/p2_nhap.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > Luu_tu_nhap/phep_ue/nhap_ue.log 2>&1 </dev/null; cat Luu_tu_nhap/phep_ue/nhap.log; grep -aE "Fatal|LogPython: Error|Failed to compile" Luu_tu_nhap/phep_ue/nhap_ue.log | cut -c1-250 | head
