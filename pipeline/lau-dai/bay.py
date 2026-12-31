# -*- coding: utf-8 -*-
"""Gom mọi vật của lâu đài thành models/moi-truong/bo-tri/de-xuat/placements_laudai.json. python bay.py
Vỏ: mọi SM_LauDai_*, SM_NgaiVang trong fbx/LauDai (thiếu thì lấy fbx/LauDaiTho), chung gốc. Đồ, xác, mảnh vỡ: các tệp bo-tri/laudai/*.json do script D05..D10 ghi, cùng dạng với placements."""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
F = L.DVK+'/models/moi-truong/fbx/'; ten = sorted({os.path.basename(f)[:-4] for d in ('LauDaiTho', 'LauDai') for f in glob.glob(F+d+'/SM_*.fbx') if os.path.basename(f).startswith(('SM_LauDai_', 'SM_NgaiVang'))}); x, y, z = L.dao(0, 0, 0)
ds = [dict(asset=n, x=round(x*100, 1), y=round(y*100, 1), z=round(z*100, 1), yaw=0, pitch=0, roll=0, scale=1., group='vo', collide=True) for n in ten]; dem = {'vo': len(ds)}
for f in sorted(glob.glob(L.BT+'laudai/*.json')): q = json.load(open(f, encoding='utf-8')); ds += q; dem[os.path.basename(f)[:-5]] = len(q)
# đồ làng nhường chỗ cho đồ riêng của lâu đài (bay_rieng.py ghi rieng_bo.json); phong.json giữ nguyên để bay_rieng.py chạy lại được
BO = {(p['asset'], p['x'], p['y'], p['z']) for p in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/rieng_bo.json', encoding='utf-8'))} if os.path.exists(L.BT+'laudai/rieng.json') else set(); n0 = len(ds); ds = [p for p in ds if (p['asset'], p['x'], p['y'], p['z']) not in BO]; assert n0-len(ds) == len(BO), 'rieng_bo.json không khớp phong.json: chạy lại bay_rieng.py'
json.dump(ds, open(L.BT+'de-xuat/placements_laudai.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('BAY', len(ds), dem)
