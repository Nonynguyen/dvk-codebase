#!/bin/bash
# Xep hang dung UE, vao truoc duoc truoc, BUILD uu tien. bash khoa.sh lay <ten> [giay_cho_toi_da=540] | nha <ten> | xem
_d="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; while [ ! -f "$_d/.dvk_root" ] && [ "$_d" != / ]; do _d="$(dirname "$_d")"; done; . "$_d/moi_truong.sh"
R=$DVK/pipeline/ue_final; K=$R/khoa; M=$R/khoa_mutex; C=$R/khoa_cho; mkdir -p $K $C
dau_hang(){ local now m f t bt=9999999999 best=; printf -v now '%(%s)T' -1   # mot lan stat, khong sinh them tien trinh
  while read -r m f; do [ $((now-m)) -gt 20 ] && continue; t=; read -r t < "$f" 2>/dev/null; [ -z "$t" ] && continue
    [ "${f##*/}" = BUILD ] && t=0; [ "$t" -lt $bt ] && { bt=$t; best=${f##*/}; }; done < <(stat -c '%Y %n' "$C"/* 2>/dev/null); DAU=$best; }
case "$1" in
 xem) echo "giu:"; ls -l --time-style=+%T $K | awk 'NR>1{print $(NF-1),$NF}'; echo "cho:"; for f in $C/*; do [ -f "$f" ] && [ $(( $(date +%s) - $(stat -c %Y $f) )) -le 20 ] && echo "$(basename $f) tu $(date -d @$(cat $f) +%T)"; done; true;;
 nha) rm -f "$K/$2";;
 lay) T=$(( $(date +%s) + ${3:-540} )); W="$C/$2"
      if [ ! -f "$W" ] || [ $(( $(date +%s) - $(stat -c %Y "$W") )) -gt 60 ]; then date +%s > "$W"; fi
      while [ $(date +%s) -lt $T ]; do if [ -s "$W" ]; then touch "$W"; else date +%s > "$W"; fi
        [ -d $M ] && [ $(( $(date +%s) - $(stat -c %Y $M 2>/dev/null || date +%s) )) -gt 30 ] && rmdir $M 2>/dev/null
        dau_hang
        if [ "$DAU" = "$2" ] && [ -z "$(ls $K | grep -vx "$2")" ]; then
          for z in 1 2 3 4 5 6 7 8 9 10; do if mkdir $M 2>/dev/null; then
            if [ -z "$(ls $K | grep -vx "$2")" ]; then touch "$K/$2"; rm -f "$W"; rmdir $M; echo "co khoa $2 $(date +%T)"; exit 0; fi; rmdir $M; break; fi; sleep 0.2; done; fi
        sleep 2
        # khoa sot: nguoi giu da qua 60 s ma 5 lan lien tiep (moi lan cach ~10 s) khong thay UE, UBT, game hay ffmpeg nao chay
        n=$((n+1)); if [ $((n%5)) = 0 ]; then H=$(ls $K | head -1)
          if [ -n "$H" ] && [ $(( $(date +%s) - $(stat -c %Y "$K/$H" 2>/dev/null || date +%s) )) -gt 60 ] && ! tasklist 2>/dev/null | grep -qiE "UnrealEditor-Cmd|UnrealBuildTool|UnrealPak|ShaderCompile|DaoVongKiem|dotnet|ffmpeg|^cl.exe|link.exe"; then
            if [ "$H" = "$HC" ]; then v=$((v+1)); else HC=$H; v=1; fi; [ $v -ge 5 ] && { echo "don khoa sot $H"; rm -f "$K/$H"; v=0; }
          else v=0; fi; fi; done
      echo "chua toi luot, dang giu: $(ls $K | tr '\n' ' ')"; exit 1;;
esac
