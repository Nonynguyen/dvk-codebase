"""kiem_may_quay.py <game.log>: duong di cua may quay tung khung (getall moi khung trong DVKMode=clip), tim cho giat khi quy o don chem manh.
Giat: van toc doc cua may doi hon 2 cm/khung giua hai khung lien nhau, hoac do ha may doi chieu nhieu lan trong mot lan ha."""
import sys, re
sys.stdout.reconfigure(encoding='utf-8'); s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
def z(t): m = re.search(r'Z=(-?[\d.]+)', t); return float(m.group(1)) if m else 0.
R = []; off = None
for l in s.split('\n'):
    if '.TargetOffset = ' in l: off = z(l.split('.TargetOffset = ')[1])
    elif '.CameraCachePrivate = ' in l:
        t = re.search(r'Time[Ss]tamp=([\d.]+)', l); p = re.search(r'Location=\(([^)]*)\)', l)
        if t and p and off is not None and (not R or float(t.group(1)) > R[-1][0]): R.append((float(t.group(1)), z(p.group(1)), off))
print('khung doc duoc', len(R))
if len(R) < 200: print('KHONG DU DU LIEU'); sys.exit(2)
xau = 0; doan = []; a = None
for i, r in enumerate(R):
    if r[2] < -.5 and a is None: a = i
    if r[2] >= -.5 and a is not None: doan.append((a, i)); a = None
print('so lan ha may', len(doan))
for a, b in doan:
    a0, b0 = max(1, a-10), min(len(R)-1, b+10)
    if b0-a0 < 5: continue
    def giat(k): return max((abs((R[i+1][k]-R[i][k])-(R[i][k]-R[i-1][k])*(R[i+1][0]-R[i][0])/(R[i][0]-R[i-1][0])), i) for i in range(a0, b0))
    v = [R[i+1][2]-R[i][2] for i in range(a, b0)]; v = [x for x in v if abs(x) > .05]; doi = sum(x*y < 0 for x, y in zip(v, v[1:]))
    go, gm = giat(2), giat(1); dai = max(R[i+1][0]-R[i][0] for i in range(a0, b0))*1000; x = go[0] > 2 or doi > 3; xau += x
    print('t=%.2f..%.2f s | ha sau nhat %.1f cm | can: doi van toc lon nhat %.2f cm/khung, doi chieu %d lan | may that (gom ca nhun nguoi): %.2f cm/khung luc %.2f | khung dai nhat %.0f ms %s' % (R[a][0], R[b][0], min(r[2] for r in R[a:b]), go[0], doi, gm[0], R[gm[1]][0], dai, 'GIAT' if x else 'em'))
print('KHONG DAT' if xau or not doan else 'DAT'); sys.exit(bool(xau or not doan))
