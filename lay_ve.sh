#!/bin/bash
# Keo hai repo tai nguyen ve dung cho. lay_ve.sh [model] [anim]   (khong ghi gi: ca hai)
# Dia chi suy ra tu repo nay; ten khac thi dat DVK_REPO_MODEL, DVK_REPO_ANIM.
cd "$(dirname "$0")" || exit 1; git lfs install --skip-repo > /dev/null || { echo "Can cai Git LFS"; exit 1; }
G=$(git remote get-url origin 2>/dev/null); [ $# = 0 ] && set -- model anim
for r in "$@"; do
  case $r in model) d=models; u=${DVK_REPO_MODEL:-${G/dvk-codebase/dvk-model}};; anim) d=anims; u=${DVK_REPO_ANIM:-${G/dvk-codebase/dvk-anim}};; *) echo "khong ro $r"; exit 1;; esac
  if [ -d $d/.git ]; then echo "== $d: cap nhat"; git -C $d pull --ff-only || exit 1
  elif [ -z "$u" ] || [ "$u" = "$G" ]; then echo "Khong suy ra duoc dia chi $r, hay dat DVK_REPO_${r^^}"; exit 1
  else echo "== $d: keo tu $u"; git clone "$u" $d || exit 1; fi
done
