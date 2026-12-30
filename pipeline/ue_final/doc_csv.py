"""python doc_csv.py <csv> [khung dau] [khung cuoi]: trung vi thoi gian GPU, luong game, luong ve. Chi de so tuong doi khi GPU ban."""
import sys, csv, statistics as S
csv.field_size_limit(10**9); p = sys.argv[1]; a, b = (int(x) for x in (sys.argv[2:4] or (40, 9999)))
R = [r for r in csv.reader(open(p, encoding='utf-8', errors='replace'))]; H = [r for r in R if r and 'FrameTime' in r][-1]; D = []
for r in R[1:]:
    if len(r) > 100 and 'FrameTime' not in r: D.append(r+['']*(len(H)-len(r)))
D = D[a:b]; kq = []
for i, h in enumerate(H):
    v = []
    for r in D:
        try: v.append(float(r[i]))
        except Exception: pass
    if v: kq.append((S.median(v), h))
T = {h: m for m, h in kq}
print('khung', len(D), {k: round(T[k], 1) for k in ('FrameTime', 'GameThreadTime', 'RenderThreadTime', 'RHIThreadTime', 'GPUTime', 'RHI/DrawCalls', 'RHI/PrimitivesDrawn') if k in T})
for m, h in sorted(kq, reverse=True):
    if h.startswith('GPU') and m > .3: print('%8.2f  %s' % (m, h))
for m, h in sorted(kq, reverse=True):
    if h.startswith('Exclusive/') and m > 1 and 'Wait' not in h: print('   cpu %8.2f  %s' % (m, h))
