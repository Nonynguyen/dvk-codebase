# -*- coding: utf-8 -*-
"""U3: % điểm ảnh gần trắng trong vùng nhân vật, trước và sau. Vùng nhân vật = chỗ khác khung không người, bỏ mảnh nhỏ (cỏ đung đưa)."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, sys, numpy as np; from PIL import Image, ImageFilter, ImageDraw; sys.stdout.reconfigure(encoding='utf-8')
V = DVK+'/kit/reports/A21/02/u3/'; doc = lambda n: np.asarray(Image.open(V+n+'.png').convert('RGB')).astype(int); KQ = []; W, H = 480, 270; im = Image.new('RGB', (W*8, H*3))
for i, y in enumerate(range(0, 360, 45)):
    t, s, n = (doc('%s_%03d' % (k, y)) for k in ('truoc', 'sau', 'nen')); d = (np.abs(s-n).max(2) > 22).astype(np.uint8)*255; g = Image.fromarray(d).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)); m = np.asarray(g) > 0; hop = np.zeros_like(m); hop[int(.18*m.shape[0]):, int(.24*m.shape[1]):int(.56*m.shape[1])] = True; m &= hop
    r = dict(goc=y, vung_px=int(m.sum()))
    for k, a in (('truoc', t), ('sau', s)): p = a[m]; r[k] = dict(moi_kenh_tren_250=round(100*float((p.min(1) > 250).mean()), 3), mot_kenh_tren_250=round(100*float((p.max(1) > 250).mean()), 3), sang_tren_235=round(100*float((p@[.2126, .7152, .0722] > 235).mean()), 2), trung_binh=round(float((p@[.2126, .7152, .0722]).mean()), 1))
    KQ.append(r); print(r)
    for j, a in enumerate((t, s)): im.paste(Image.fromarray(a.astype(np.uint8)).resize((W, H)), (i*W, j*H))
    q = s.copy(); q[~m] //= 5; im.paste(Image.fromarray(q.astype(np.uint8)).resize((W, H)), (i*W, 2*H))
im.save(V+'bang.jpg', quality=88); json.dump(KQ, open(V+'do_chay.json', 'w', encoding='utf-8'), indent=1)
