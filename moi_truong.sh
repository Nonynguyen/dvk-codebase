# Nap boi moi script .sh: tim goc repo va cac phan mem. May khac thi tao moi_truong_rieng.sh (khong commit) de ghi de.
_g="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export DVK="$(cygpath -m "$_g" 2>/dev/null || echo "$_g")"
[ -f "$_g/moi_truong_rieng.sh" ] && . "$_g/moi_truong_rieng.sh"
mkdir -p "$_g"/{Luu_tu_nhap/{giao_ue,giao_thu,tam},pipeline/{ue_final/ket_qua,a12/log,a12/fps/log}}
export DVK_UE="${DVK_UE:-C:/Program Files/Epic Games/UE_5.9}"
export DVK_BLENDER="${DVK_BLENDER:-C:/Program Files/Blender Foundation/Blender 5.2/blender.exe}"
export DVK_SP_MCP="${DVK_SP_MCP:-$DVK/../tools/SubstancePainterMCP}"
