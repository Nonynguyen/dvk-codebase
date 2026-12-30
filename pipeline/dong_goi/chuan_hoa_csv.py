"""CSV profiler cua UE -> mot cot frame_ms.
chuan_hoa_csv.py do <goc.csv> <ra.csv> <khung_moc> <giay cho> <giay do>    bat dau sau khung_moc + giay cho; in JSON
chuan_hoa_csv.py khoi_dong <goc.csv>                                      liet ke khung dai luc khoi dong"""
import sys, csv, json, math, statistics as S
csv.field_size_limit(10**9)
def doc(p):
    R = [r for r in csv.reader(open(p, encoding='utf-8-sig', errors='replace')) if r]; H = max((r for r in R if 'FrameTime' in r), key=len); D = []
    for r in R:
        if 'FrameTime' in r or r[0].startswith('['): continue
        try: float(r[H.index('FrameTime')])
        except (ValueError, IndexError): continue
        D.append(r)
    return H, D
def cot(H, D, c):
    if c not in H: return None
    i = H.index(c); o = []
    for r in D:
        try: o.append(float(r[i]))
        except (ValueError, IndexError): pass
    return o
v, p = sys.argv[1:3]; H, D = doc(p); F = cot(H, D, 'FrameTime')
if v == 'do':
    ra, moc, cho, do = sys.argv[3], int(sys.argv[4]), float(sys.argv[5])*1000, float(sys.argv[6])*1000; t = 0; a = None; b = None
    for i, x in enumerate(F):
        if i < moc: continue
        t += x
        if a is None and t >= cho: a = i+1; t = 0
        elif a is not None and t >= do: b = i+1; break
    if b is None: print(json.dumps(dict(du=False, khung=len(F), giay=round(sum(F)/1000, 1), fps=round(1000*len(F[moc:])/max(1, sum(F[moc:])), 1)))); sys.exit(3)
    open(ra, 'w', newline='\n').write('frame_ms\n'+'\n'.join('%.4f' % x for x in F[a:b])+'\n'); E = D[a:b]; kq = dict(du=True, khung_dau=a, khung_cuoi=b)
    for c in ('GameThreadTime', 'RenderThreadTime', 'RHIThreadTime', 'GPUTime', 'RHI/DrawCalls', 'RHI/PrimitivesDrawn', 'GPUMem/LocalUsedMB', 'MemoryFreeMB', 'PhysicalUsedMB'):
        x = cot(H, E, c)
        if x: kq[c] = round(S.median(x), 2)
    g = sorted(((S.median(cot(H, E, c) or [0]), c) for c in H if c.startswith('GPU/')), reverse=True)[:14]; kq['gpu_nhom_ms'] = {c: round(m, 2) for m, c in g if m > .1}
    print(json.dumps(kq))
else:
    t = 0; dai = []
    for i, x in enumerate(F):
        t += x
        if x > 50: dai.append((i, round(t/1000, 1), round(x)))
    print('khung', len(F), 'tong %.1f s, khung tren 50 ms: %d, trung vi 300 khung cuoi %.1f ms' % (sum(F)/1000, len(dai), S.median(F[-300:]))); print('(khung, giay, ms):', dai[:60])
    for c in H:
        if 'PSO' in c or 'TextureStreaming' in c:
            x = cot(H, D, c)
            if x and max(x) > 0: print('  %s: dau %s, lon nhat %.1f, cuoi %.1f' % (c, x[:1], max(x), x[-1]))
