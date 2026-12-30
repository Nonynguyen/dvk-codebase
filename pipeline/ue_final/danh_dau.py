# -*- coding: utf-8 -*-
"""Khoanh vị trí vũ khí (chiếu từ placements_weapons.json) lên ảnh toàn đồng chụp từ trên cao. python danh_dau.py <ảnh> <ra.jpg>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, math, sys, os; from PIL import Image, ImageDraw; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import ke_hoach
P = json.load(open(DVK+'/models/moi-truong/bo-tri/placements_weapons.json', encoding='utf-8')); im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; d = ImageDraw.Draw(im); x, y, z, pi, ya, f = ke_hoach.TREN_CAO; a, b = math.radians(ya), math.radians(pi); n = 0
F = (math.cos(b)*math.cos(a), math.cos(b)*math.sin(a), math.sin(b)); R = (-math.sin(a), math.cos(a), 0); U = (-math.sin(b)*math.cos(a), -math.sin(b)*math.sin(a), math.cos(b)); k = W/2/math.tan(math.radians(f/2)); M = {'Swo': (90, 200, 255), 'Spe': (255, 90, 80), 'Sta': (255, 210, 80)}
for i, p in enumerate(P):
    q = (p['x']-x, p['y']-y, p['z']+50-z); D = sum(s*t for s, t in zip(F, q)); u, v = W/2+k*sum(s*t for s, t in zip(R, q))/D, H/2-k*sum(s*t for s, t in zip(U, q))/D
    if 0 < u < W and 0 < v < H: n += 1; r = W/110; d.ellipse([u-r, v-r, u+r, v+r], outline=M[p['asset'][8:11]], width=max(2, W//1300)); d.text((u+r, v-r), str(i+1), fill=(255, 255, 255))
im.save(sys.argv[2], quality=90); print('trong khung', n, '/', len(P))
