#!/bin/bash
# Nhiều lượt chung một lần giữ khóa: chay_loat.sh "<tên> <giây> <tham số>" ... ; tên có tiền tố PHIM: hay THUC: thì bật cờ đó; quá 120 s kể từ lúc lấy khóa thì nhả rồi xếp hàng lại.
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
D=$DVK/pipeline/ue_final; H=$(dirname "$0"); export GIU=1; T0=0
trap 'bash $D/khoa.sh nha a22' EXIT
for L in "$@"; do
  if [ $T0 = 0 ] || [ $(( $(date +%s)-T0 )) -gt 120 ]; then [ $T0 = 0 ] || { bash $D/khoa.sh nha a22; sleep 3; }; until bash $D/khoa.sh lay a22 540; do :; done; T0=$(date +%s); fi
  C=$(( 230-($(date +%s)-T0) )); set -- $L; N=$1; T=$2; shift 2; [ $T -lt $C ] || T=$C; PH=0; TH=0; case $N in PHIM:*) PH=1;; THUC:*) TH=1;; esac; PHIM=$PH THUC=$TH bash $H/chay_kiem.sh ${N#*:} $T "$@"
done
echo XONG_LOAT
