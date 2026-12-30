"""doc.py tuyen <thu muc> <ten> | bang <ten ke hoach>. Doc CSV cua UE va tep vi tri."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, csv, json, glob, os, numpy as np
sys.stdout.reconfigure(encoding='utf-8'); C = DVK+'/game/DaoVongKiem/Saved/Profiling/CSV/'
def nap(ten):
    r = list(csv.reader(open(C+ten, encoding='utf8', errors='replace'))); h = max(r, key=lambda x: sum(1 for y in x if '/' in y or y.endswith('Time'))); d = {}
    ds = [x for x in r if x is not h and len(x) > 10]
    def so(x):
        try: return float(x)
        except ValueError: return np.nan
    M = np.array([[so(x[i]) if i < len(x) else np.nan for i in range(len(h))] for x in ds])
    M = M[~np.isnan(M[:, h.index('FrameTime')])]
    for i, n in enumerate(h): d.setdefault(n, np.nan_to_num(M[:, i]))
    return d
CHINH = ('FrameTime', 'GameThreadTime', 'RenderThreadTime', 'RHIThreadTime', 'GPUTime')
def gpu(d, m=None, k=14):
    m = slice(None) if m is None else m; return sorted(((n[4:], d[n][m].mean()) for n in d if n.startswith('GPU/')), key=lambda t: -t[1])[:k]
def tom(v): return '%6.2f %6.2f %6.2f %6.2f' % (v.mean(), np.percentile(v, 50), np.percentile(v, 95), v.max())
if __name__ == '__main__' and sys.argv[1] == 'tuyen':
    d = nap('u1_%s_tuyen.csv' % sys.argv[3]); f = d['FrameTime']; n = len(f); print('khung', n)
    for k in CHINH: print('%-18s tb p50 p95 max' % k, tom(d[k]))
    for k in ('RHI/DrawCalls', 'RHI/PrimitivesDrawn'): print(k, tom(d[k]))
    cham = f > np.percentile(f, 95); print('nguong p95 %.2f' % np.percentile(f, 95)); g = d['GPUTime']
    print('khung cham: %d, GPU>=.9*khung %d, render thread>=.9*khung %d, game thread>=.9*khung %d' % (cham.sum(), (g[cham] >= .9*f[cham]).sum(), (d['RenderThreadTime'][cham] >= .9*f[cham]).sum(), (d['GameThreadTime'][cham] >= .9*f[cham]).sum()))
    a, b = dict(gpu(d, None, 99)), dict(gpu(d, cham, 99)); print('%-28s %6s %6s %6s' % ('GPU', 'tb', 'cham', 'tang')); [print('%-28s %6.2f %6.2f %+6.2f' % (k, a[k], b[k], b[k]-a[k])) for k in list(a)[:18]]
    tc = np.cumsum(f)/1000; qm = tc*1.8      # di deu 180 cm/s, CSV bat dau luc nhan vat vua buoc
    print('tung 10 m: quang, n, khung tb, p95, GPU tb, bong tb, cham')
    for s in range(0, int(qm.max()), 10):
        m = (qm >= s) & (qm < s+10)
        if m.sum() > 5: print('%4d %4d %6.2f %6.2f %6.2f %6.2f %3d' % (s, m.sum(), f[m].mean(), np.percentile(f[m], 95), g[m].mean(), d['GPU/ShadowDepths'][m].mean(), cham[m].sum()))
elif __name__ == '__main__':
    ten = sys.argv[2]; J = json.load(open(DVK+'/kit/reports/U1/01/so_do/%s.json' % ten)); R = {}
    for r in J['do']:
        d = nap('u1_%s_%s_%s.csv' % (ten, r['ten'], r['kieu'])); R[r['ten'], r['kieu']] = (r, d)
    for kieu in ('dung', 'di'):
        gs = [k for k in R if k[0].startswith('goc') and k[1] == kieu]; g = {x: np.mean([R[k][1][x].mean() for k in gs if x in R[k][1]]) for x in R[gs[0]][1]}
        print('== %s: goc GPU tb %s, p95 khung %s' % (kieu, ' '.join('%.2f' % R[k][1]['GPUTime'].mean() for k in gs), ' '.join('%.2f' % R[k][0]['p95'] for k in gs)))
        for k, (r, d) in R.items():
            if k[1] != kieu: continue
            doi = sorted(((n[4:], d[n].mean()-g.get(n, 0)) for n in d if n.startswith('GPU/')), key=lambda t: -abs(t[1]))[:4]
            print('%-20s khung %6.2f p95 %6.2f GPU %6.2f (%+5.2f) p95 %6.2f | %s' % (k[0], r['tb'], r['p95'], d['GPUTime'].mean(), d['GPUTime'].mean()-g['GPUTime'], np.percentile(d['GPUTime'], 95), ' '.join('%s %+.2f' % x for x in doi)))
