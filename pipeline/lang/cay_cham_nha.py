# -*- coding: utf-8 -*-
"""Tìm cây có lá, cành nằm trong hộp nhà (nới 0,3 m, từ sàn tới đỉnh). Ghi bo-tri/lang_bo.json: b5_canh bỏ qua các vật này, tệp gốc của đảo giữ nguyên."""
import sys, os, json, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
sys.path.insert(0, L.DVK+'/pipeline/ue_final'); import dvk_fbx
sys.stdout.reconfigure(encoding='utf-8'); V = {}
def dinh(a):
    """Đỉnh lưới theo trục UE, mét."""
    if a not in V:
        t = dvk_fbx.doc('%s/models/moi-truong/fbx/Island/%s.fbx' % (L.DVK, a)); t = t[1] if isinstance(t, tuple) else t; ds = []
        for g in t.tim('Objects').loc('Geometry'):
            if 'UCX' in str(g.gt[1]): continue
            p = np.array(g.tim('Vertices').gt[0], float).reshape(-1, 3); ds.append(p)
        P = np.vstack(ds); b = dvk_fbx.tom_tat('%s/models/moi-truong/fbx/Island/%s.fbx' % (L.DVK, a))['mesh'][0]; lo, hi = np.array(b['min']), np.array(b['max'])
        # tìm cách đổi trục khớp hộp bao đã biết (cm, trục UE)
        import itertools; best = None
        for pm in itertools.permutations(range(3)):
            for sg in itertools.product((1, -1), repeat=3):
                for k in (1, 100):
                    Q = P[:, pm]*sg*k; e = abs(Q.min(0)-lo).max()+abs(Q.max(0)-hi).max()
                    if best is None or e < best[0]-1e-3: best = (e, Q)
        assert best[0] < 2, (a, best[0]); V[a] = best[1][::3]/100
    return V[a]
cay = [p for p in L.doc('island') if 'Tree' in p['asset']]; bo = []
for n in L.NHA:
    b = L.nha(n[0]); g = L.luoi_nha(b); san = float(L.cao(g[:, 0], g[:, 1]).max())+.15; R = math.hypot(b['w'], b['d'])/2
    for p in cay:
        c = np.array([p['x'], p['y']])/100
        if np.linalg.norm(c-b['tam']) > R+16: continue
        s = p['scale'] if isinstance(p['scale'], (int, float)) else p['scale'][0]; q = dinh(p['asset'])*s; a = math.radians(p['yaw']); X = c[0]+q[:, 0]*math.cos(a)-q[:, 1]*math.sin(a); Y = c[1]+q[:, 0]*math.sin(a)+q[:, 1]*math.cos(a); Z = p['z']/100+q[:, 2]
        d = np.column_stack([X, Y])-b['tam']; k = int(((abs(d@b['t']) < b['w']/2+.3) & (abs(d@b['f']) < b['d']/2+.3) & (Z > san) & (Z < san+b['cao']*.85)).sum())
        if k > 4: bo.append(dict(asset=p['asset'], x=p['x'], y=p['y'], nha=n[0], dinh_trong_nha=k)); print(n[0], p['asset'], round(float(L.cach(c, b)[0]), 1), 'm', k)
ra, thay = [], set()
for x in bo:
    if (x['x'], x['y']) not in thay: thay.add((x['x'], x['y'])); ra.append(x)
json.dump(ra, open(L.BT+'lang_bo.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('bỏ', len(ra), 'trên', len(cay), 'cây')
