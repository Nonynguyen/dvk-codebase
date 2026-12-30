# -*- coding: utf-8 -*-
"""Tách texture đang dùng thành từng kênh cho Painter, và so ảnh Painter xuất thử với bản đang dùng.
python 3_kenh.py tach | python 3_kenh.py so <csv ra>"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, glob, csv, numpy as np
from PIL import Image
G = DVK+'/'; KE = G+'models/chung/painter/kenh/'; TH = G+'models/chung/painter/xuat_thu/'
NH = dict(Castle=['Masonry', 'CastleTrim', 'Ivy'], Island=['Rock', 'Moss', 'GroundForest', 'GroundGrass', 'GroundShore', 'Mud', 'Bark', 'Grass', 'Leaves', 'LeavesBG'], Weapons=['FieldWeapons'], Sword=['Sword'])
def goc(n, s, h): return G+'models/%s/textures/%s/T_%s_%s.png' % ('kiem' if n == 'Sword' else 'moi-truong', n, s, h)
if sys.argv[1] == 'tach':
    os.makedirs(KE, exist_ok=True)
    for n, ds in NH.items():
        for s in ds:
            bc = Image.open(goc(n, s, 'BC')); bc.convert('RGB').save(KE+s+'_BC.png')
            if bc.mode == 'RGBA': bc.getchannel('A').save(KE+s+'_A.png')
            Image.open(goc(n, s, 'N')).convert('RGB').save(KE+s+'_N.png')
            for k, i in zip(('AO', 'R', 'M'), Image.open(goc(n, s, 'ORM')).convert('RGB').split()): i.save(KE+s+'_'+k+'.png')
            print(s, bc.mode, bc.size, 'alpha' if bc.mode == 'RGBA' else '')
    a = np.asarray(Image.open(KE+'FieldWeapons_M.png'), float); Image.fromarray(a.astype('u1')).save(KE+'FieldWeapons_mask_Thep_tran.png')
    b = np.asarray(Image.open(KE+'Sword_BC.png'), float); w = np.clip((b[..., 0]-b[..., 2]-4)/12, 0, 1); Image.fromarray((w*255).astype('u1')).save(KE+'Sword_mask_Vang_co.png'); Image.fromarray(((1-w)*255).astype('u1')).save(KE+'Sword_mask_Thep_va_bac.png')
else:
    ra = []
    for n, ds in NH.items():
        for s in ds:
            for h in ('BC', 'N', 'ORM'):
                f = TH+'T_%s_%s.png' % (s, h)
                if not os.path.exists(f): continue
                a, b = Image.open(goc(n, s, h)), Image.open(f); r = dict(bo=s, anh=h, che_do_goc=a.mode, che_do_xuat=b.mode, co=a.size == b.size)
                m = np.ones(a.size[::-1], bool)
                if os.path.exists(KE+s+'_trong_dao.npy'): m = np.load(KE+s+'_trong_dao.npy')
                k = 4 if h == 'BC' and a.mode == 'RGBA' and b.mode == 'RGBA' else 3; d = np.abs(np.asarray(a.convert('RGBA'), int)[m][:, :k]-np.asarray(b.convert('RGBA'), int)[m][:, :k]); q = d.max(1)
                r.update(vung='trong dao UV' if not m.all() else 'toan anh', lech_TB=round(float(d.mean()), 4), lech_lon_nhat=int(d.max()), phan_tram_lech_tren_2=round(float((q > 2).mean()*100), 4), theo_kenh=' '.join('%d' % x for x in d.max(0))); ra.append(r); print(*r.values())
    with open(sys.argv[2], 'w', newline='', encoding='utf-8-sig') as f: w = csv.DictWriter(f, ra[0]); w.writeheader(); w.writerows(ra)
