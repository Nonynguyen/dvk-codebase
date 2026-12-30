"""bang_net.py <thu muc> <diem> <khung dau> <do dai ca> <ca...>: frame_ms trung binh, p95 tung ca trong mot CSV cua do_net.sh"""
import sys, csv, math, os, statistics as S
sys.stdout.reconfigure(encoding='utf-8'); csv.field_size_limit(10**9); R, P, a, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
D = [r for r in csv.reader(open(os.path.join(R, 'goc', P+'.csv'), encoding='utf-8-sig', errors='replace')) if r]; H = max((r for r in D if 'FrameTime' in r), key=len)
def so(r, c):
    try: return float(r[H.index(c)])
    except (ValueError, IndexError): return None
D = [r for r in D if 'FrameTime' not in r and so(r, 'FrameTime') is not None]; print('| Điểm | ScreenPercentage | Sharpen | Giây | TB ms | P95 ms | P99 ms | GPU ms (trung vị) |\n|---|---|---|---|---|---|---|---|')
for i, c in enumerate(sys.argv[5:]):
    E = D[a+i*n+420:a+(i+1)*n-5]; F = sorted(so(r, 'FrameTime') for r in E); g = [x for x in (so(r, 'GPUTime') for r in E) if x is not None]
    if len(F) < 500: print('| %s | %s | THIEU KHUNG %d |' % (P, c, len(F))); continue
    q = lambda p: F[math.ceil(p*len(F))-1]; sp, sh = c.split(':')
    print('| %s | %s | %s | %.1f | %.2f | %.2f | %.2f | %.2f |' % (P, sp, 'mặc định' if sh == '-1' else sh, sum(F)/1000, S.mean(F), q(.95), q(.99), S.median(g) if g else -1))
