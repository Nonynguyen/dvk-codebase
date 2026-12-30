# -*- coding: utf-8 -*-
"""Chọn bản FBX và mục anim_info cho từng clip. Dùng chung cho do_clip.py (trong Blender) và tao_su_kien.py.
Mặc định lấy Character/V3 (bản b4 nhập vào game). Clip trong Anim/dot2 hoặc dot3 đã xuất lại mà V3 chưa làm theo thì lấy bản dot:
nhận ra vì sha256 của FBX trong dot khác sha256 ghi ở anim_info của V3."""
import os, json, glob, hashlib
X = os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../anims/kiem/fbx').replace('\\', '/')
def sha(f): return hashlib.sha256(open(f, 'rb').read()).hexdigest()
def _info(d):
    f = d+'/anim_info.json'; return json.load(open(f, encoding='utf-8-sig'))['clip'] if os.path.exists(f) else {}
def chon():
    """({clip: đường dẫn FBX}, {clip: mục anim_info}, [clip lấy từ dot])"""
    v3 = _info(X+'/V3'); tep = {k: '%s/V3/%s.fbx' % (X, k) for k in v3}; info = dict(v3); moi = []
    for dot in ('dot2', 'dot3'):
        for k, m in _info(X+'/goc/'+dot).items():
            f = '%s/goc/%s/%s.fbx' % (X, dot, k)
            if os.path.exists(f) and sha(f) == m.get('sha256') != v3.get(k, {}).get('sha256'): tep[k], info[k] = f, m; moi.append(k)      # FBX và anim_info của dot phải khớp nhau, tránh đọc lúc đang xuất dở
    return {k: f for k, f in tep.items() if os.path.exists(f)}, info, moi
