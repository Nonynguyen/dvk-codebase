#!/bin/bash
# Chạy lần lượt nhiều lượt UE, mỗi lượt tự lấy và nhả khóa. Chờ hàng trước (khoa_canh_ban) xong mới bắt đầu.
#   py:<nhóm>   chup:<kế hoạch>:<RxC>:<giây>   choi:<chế độ>:<thư mục dưới kit/reports>:<giây>:<cờ thêm>   "[" ... "]" gộp nhiều lượt trong một lần giữ khóa (dưới 4 phút)
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
G=$DVK; cd $G/pipeline/ue_final
while [ -e khoa_canh_ban ] && kill -0 "$(cat khoa_canh_ban)" 2>/dev/null; do sleep 3; done
echo $$ > khoa_canh_ban; ket() { [ -n "$KHOA_SAN" ] && bash $G/pipeline/ue_final/khoa.sh nha canh; rm -f $G/pipeline/ue_final/khoa_canh_ban; }; trap ket EXIT
lay() { for i in 1 2 3 4 5 6 7 8; do bash khoa.sh lay canh 540 && return 0; done; return 1; }
date +"hang bat dau %T"
for v in "$@"; do
  if [ "$v" = "[" ]; then lay || exit 9; export KHOA_SAN=1; continue; fi
  if [ "$v" = "]" ]; then bash khoa.sh nha canh; unset KHOA_SAN; continue; fi
  IFS=: read -r k n c t them <<< "$v"; echo "== $v"
  case $k in
    py) bash re_map.sh $n || exit 1;;
    choi) RX=1920 RY=1080 bash ue_canh.sh game $n kit/reports/$c ${t:-230} $them; cp -f ket_qua/game_$n.log $G/kit/reports/$c/ue.log;;
    chup) if [ -n "$c" ]; then export RX=${c%x*} RY=${c#*x}; else unset RX RY; fi; bash ue_canh.sh chup $DVK/pipeline/ue_final/ket_qua/kh_$n.json ${t:-220}; cp -f ket_qua/game_chup.log ket_qua/game_chup_$n.log;;
  esac
done
date +"HET HANG %T"
