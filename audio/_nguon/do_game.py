# -*- coding: utf-8 -*-
"""Đo âm trong game từ am_tong.wav + am_su_kien.csv + am_khung.csv (cờ -DVKRecord). python do_game.py <thư mục lượt> -> do.json, in tóm tắt.
Lệch thời gian tính bằng ms, dương = âm ra SAU hình. Vị trí âm trong WAV tìm bằng tương quan với đúng tệp nguồn đã phát (đã chỉnh cao độ)."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, csv, json
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, butter, sosfiltfilt, fftconvolve
sys.stdout.reconfigure(encoding='utf-8')
AM = DVK+'/audio/'; SR = 48000; IM = 1.0
VUT = ('SFX_Kiem_VutNhe', 'SFX_Kiem_VutManh')
def db(x): return 20*np.log10(np.maximum(x, 1e-9))
def doc(p):
    r = list(csv.DictReader(open(p, encoding='utf-8')))
    def so(c):
        try: return np.array([float(x[c]) for x in r])
        except ValueError: return np.array([x[c] for x in r])
    return {c: so(c) for c in r[0]} if r else {}
_n = {}
def nguon(t):
    if t not in _n: s, a = wavfile.read(AM+t+'.wav'); a = a/32768.; _n[t] = a if a.ndim == 1 else a.mean(1)
    return _n[t]
SOS = butter(3, 300, 'high', fs=SR, output='sos')
def tim(m, t, ten, cao, truoc=.06, sau=.25):
    """Lệch (s) giữa lúc ghi nhật ký và lúc tệp thật sự bắt đầu trong bản ghi, kèm độ khớp 0..1."""
    s = nguon(ten); n = int(len(s)/cao); s = np.interp(np.arange(n)*cao, np.arange(len(s)), s); s = sosfiltfilt(SOS, s)
    k = np.nonzero(np.cumsum(s**2) > .98*np.sum(s**2))[0][0]+1; s = s[:max(k, 2400)]
    a = int((t-truoc)*SR); b = int((t+sau)*SR)+len(s)
    if a < 0 or b > len(m): return None
    x = m[a:b]; c = fftconvolve(x, s[::-1], 'valid'); e = np.sqrt(np.maximum(fftconvolve(x**2, np.ones(len(s)), 'valid'), 1e-12)*np.sum(s**2)); r = np.abs(c)/e; i = int(np.argmax(r))
    return i/SR-truoc, float(r[i])
def tk(a): a = np.asarray(a, float); return dict(n=len(a), trung_vi=round(float(np.median(a)), 1), p5=round(float(np.percentile(a, 5)), 1), p95=round(float(np.percentile(a, 95)), 1), lon_nhat=round(float(a[np.argmax(np.abs(a))]), 1)) if len(a) else dict(n=0)
def do(D, wav=None, sk=None, kh=None):
    if wav is None: _, wav = wavfile.read(D+'/am_tong.wav')
    E = sk or doc(D+'/am_su_kien.csv'); F = kh or doc(D+'/am_khung.csv'); R = {}; loi = []
    m = wav.mean(1) if wav.ndim > 1 else wav; mh = sosfiltfilt(SOS, m)
    t, tg = F['t_am'], F['t_game']; dt = np.diff(tg)
    # 1. mức, méo, im lặng
    pk = float(np.abs(wav).max()); up = max(float(np.abs(resample_poly(wav[i:i+SR*5], 4, 1, axis=0)).max()) for i in range(0, len(wav), SR*5))
    k = int(.1*SR); n = len(m)//k; e = db(np.sqrt((m[:n*k].reshape(n, k)**2).mean(1))); e2 = e[20:]; im = e2 < -60; d = c = 0
    for x in im: c = c+1 if x else 0; d = max(d, c)
    R['muc'] = dict(giay=round(len(m)/SR, 2), dinh_dBFS=round(db(pk), 2), dinh_that_dBTP=round(db(up), 2), rms_dBFS=round(float(db(np.sqrt((m**2).mean()))), 1), nen_thap_nhat_dBFS=round(float(e2.min()), 1), im_dai_nhat_s=round(d*.1, 1))
    if db(up) >= 0: loi.append('vuot 0 dBFS')
    if d*.1 >= .3: loi.append('co khoang im %.1f s' % (d*.1))
    # 2. độ trễ thật trong bản ghi
    A = [i for i in range(len(E['t_am'])) if E['loai'][i] == 'am']; tre = {}; rows = []
    for i in A:
        o = tim(mh, E['t_am'][i], E['am'][i], E['cao_do'][i]); rows.append(o)
        if o and o[1] > .35: tre.setdefault(E['am'][i].rsplit('_', 1)[0], []).append(o[0]*1000)
    al = np.concatenate([np.array(v) for v in tre.values()]) if tre else np.array([]); R['tre_ghi_am_ms'] = tk(al); T0 = float(np.median(al))/1000 if len(al) else 0.
    R['khung_ms'] = dict(trung_vi=round(float(np.median(dt))*1000, 1), p95=round(float(np.percentile(dt, 95))*1000, 1))
    # 3. mỗi đòn một tiếng vút, đúng đỉnh
    gd = np.nonzero(np.diff(F['don']) > 0)[0]+1; dd = np.nonzero(np.diff(F['dinh']) > 0)[0]+1; ng = np.nonzero(np.diff(F['ngat']) > 0)[0]+1
    tip = np.c_[F['kx'], F['ky'], F['kz']]; v = np.r_[0, np.linalg.norm(np.diff(tip, axis=0), axis=1)/np.maximum(dt, 1e-3)]
    vut = [i for i in A if E['am'][i].startswith(VUT)]; cat = [i for i in range(len(E['t_am'])) if E['loai'][i] == 'cat_vut']; don = []
    for j, g in enumerate(gd):
        z = gd[j+1] if j+1 < len(gd) else len(t); a, b = F['khung'][g]-1, F['khung'][z]-1 if z < len(t) else 1e18
        V = [i for i in vut if a <= E['khung'][i] < b]; C = [i for i in cat if a <= E['khung'][i] < b+1]; P = dd[(dd >= g) & (dd < z)]; N = ng[(ng >= g) & (ng < z)]
        q = dict(clip=str(F['montage'][g] or F['upper'][g]), t=round(float(tg[g]), 2), vut=len(V), cat=len(C), dinh=len(P), ngat=len(N))
        if len(N): q['ngat_luc_s'] = round(tg[N[0]]-tg[g], 3)
        if len(V) and len(P):
            s = nguon(E['am'][V[-1]]); w = np.convolve(s**2, np.ones(480), 'same'); dinh = np.argmax(w)/SR/E['cao_do'][V[-1]]; o = rows[A.index(V[-1])]; oo = o[0] if o and o[1] > .35 else T0
            q['lech_moc_ms'] = round((E['t_am'][V[-1]]+oo+dinh-t[P[0]])*1000, 1)
            u = slice(max(P[0]-4, 0), P[0]+4); k = u.start+int(np.argmax(v[u])); q['lech_mui_kiem_ms'] = round((E['t_am'][V[-1]]+oo+dinh-(t[k]-np.median(dt)/2))*1000, 1); q['do_khop'] = round(o[1], 2) if o else None
        dung = len(V)-len(C) == len(P) and len(V) <= 1; q['dung'] = bool(dung); don.append(q)
        if not dung: loi.append('don %s t=%.2f: vut %d cat %d dinh %d' % (q['clip'], q['t'], len(V), len(C), len(P)))
    R['don'] = don; R['lech_vut_moc_ms'] = tk([q['lech_moc_ms'] for q in don if 'lech_moc_ms' in q]); R['lech_vut_mui_kiem_ms'] = tk([q['lech_mui_kiem_ms'] for q in don if 'lech_mui_kiem_ms' in q])
    # 4. đứng yên: không bước, không giáp, không vải
    yen = (F['toc_do'] < 5) & (F['montage'] == '') & (F['upper'] == '') if F['montage'].dtype.kind in 'US' else F['toc_do'] < 5
    ix = np.searchsorted(F['khung'], E['khung']).clip(0, len(t)-1); dai = np.zeros(len(t))
    for i in range(1, len(t)): dai[i] = dai[i-1]+dt[i-1] if yen[i] else 0
    sai = [E['am'][i] for i in A if dai[ix[i]] > .1]; R['dung_yen'] = dict(giay=round(float(dt[yen[1:]].sum()), 1), am_sai=sai)
    if sai: loi.append('co am khi dung yen: %s' % sai[:4])
    # 5. bước chân so với lúc bàn chân đặt xuống: cổ chân hoặc mũi chân thôi hạ
    tb = np.array([i for i in A if E['am'][i].startswith('SFX_Buoc')], int); R['buoc'] = buoc(F, E, tb, t, tg, dt, rows, T0, loi)
    # 6. mặt nền
    from collections import Counter
    R['mat_nen'] = {'P%02d %s' % (int(z[1:]) if isinstance(z, str) else z, n): c for (z, n), c in sorted(Counter((str(E['vung'][i]), str(E['mat_nen'][i])) for i in tb).items())}
    # 7. chuyển vùng: hệ số từng nền và tổng công suất nền
    B = ['song', 'gio', 'la', 'giot']; f = ['AMB_SongBo_Loop', 'AMB_GioDong_Loop', 'AMB_LaRung_Loop', 'AMB_GiotMua_Loop']; Pw = np.array([np.mean(sosfiltfilt(SOS, nguon(x))**2) for x in f])
    L = np.stack([F[b] for b in B], 1); on = tg > tg[0]+4; g = np.arange(tg[0]+4, tg[-1], .1); Li = np.stack([np.interp(g, tg, L[:, i]) for i in range(4)], 1); tot = 10*np.log10((Li**2*Pw).sum(1)+1e-12); nhay = {}
    nh = np.r_[False, np.hypot(np.diff(F['x']), np.diff(F['y'])) > 100]; tn = tg[nh]; sach = np.array([not ((x-tn > -1) & (x-tn < 4)).any() for x in g]) # bỏ 4 s sau mỗi lần dịch chuyển của bài thử
    if len(g) > 10:
        for i, b in enumerate(B):
            q = db(Li[:, i]); s = np.abs(q[5:]-q[:-5])[(np.maximum(Li[5:, i], Li[:-5, i]) > .15) & sach[5:] & sach[:-5]]; nhay[b] = round(float(s.max()), 2) if len(s) else 0.
        y = np.abs(tot[5:]-tot[:-5])[sach[5:] & sach[:-5]]; nhay['tong'] = round(float(y.max()), 2) if len(y) else 0.
        # nền đo thẳng trong WAV: bách phân vị 10 của mức 20 ms trong cửa sổ 1 s, tránh tiếng động ngắn
        k = 960; n = len(mh)//k if not nh.any() else 0; h = db(np.sqrt((mh[:n*k].reshape(n, k)**2).mean(1))) if n else []; w = np.array([np.percentile(h[i:i+50], 10) for i in range(200, n-50, 5)]); R['nen_wav_dB_moi_0.5s'] = round(float(np.abs(w[5:]-w[:-5]).max()), 2) if len(w) > 5 else None
        if max(nhay.values()) > 3: loi.append('nen nhay qua 3 dB trong 0,5 s: %s' % nhay)
    R['nen_doi_dB_trong_0.5s'] = nhay; R['loi'] = loi; return R
def buoc(F, E, tb, t, tg, dt, rows, T0, loi):
    di = (F['toc_do'] > 100) & (F['montage'] == '') if F['montage'].dtype.kind in 'US' else F['toc_do'] > 100; ra = {}; X = []; moc = []
    for c in 'lr':
        # Gót không có xương: suy từ cổ chân và độ chúc của bàn chân (gót lùi 5 cm sau cổ chân, cổ chân tới ụ ngón 13 cm). Mốc nghỉ lấy lúc đứng yên.
        A0, B0 = 14.6, 4.1; ca, mb = F['cao_c'+c], F['cao_m'+c]; goc = np.arcsin(np.clip(((A0-B0)-(ca-mb))/13., -.9, .9)); got = ca-A0-5*np.sin(goc); de = np.minimum(got, mb-B0)
        p = np.c_[F['m'+c+'x'], F['m'+c+'y']]; vn = np.r_[0, np.linalg.norm(np.diff(p, axis=0), axis=1)/np.maximum(dt, 1e-3)]; ng = .55*np.maximum(F['toc_do'], 60); bay = False
        for i in range(1, len(t)):
            if vn[i] > ng[i] or de[i] > 4: bay = bay or vn[i] > 1.2*max(F['toc_do'][i], 60)
            elif bay and di[i]:
                f = np.clip((vn[i-1]-ng[i])/max(vn[i-1]-vn[i], 1e-3), 0, 1); moc.append((t[i-1]+f*(t[i]-t[i-1]), c, i)); bay = False # nội suy lúc bàn chân hãm lại giữa hai khung
    moc.sort(); M = np.array([m[0] for m in moc]); A = [i for i in range(len(E['t_am'])) if E['loai'][i] == 'am']; vi = {a: j for j, a in enumerate(A)}
    v = {'di': [], 'chay': []}; du = 0; dung = set(); ix = np.searchsorted(F['khung'], E['khung']).clip(0, len(t)-1)
    for i in tb:
        k = ix[i]
        if not di[k] or not len(M): continue
        o = rows[vi[i]]; ts = E['t_am'][i]+(o[0] if o and o[1] > .35 else T0); j = int(np.argmin(np.abs(M-ts)))
        if abs(M[j]-ts) > .25: du += 1; continue
        dung.add(j); v['chay' if F['toc_do'][k] > 250 else 'di'].append((ts-M[j])*1000)
    # chỗ đang tăng, giảm tốc không tính là thiếu
    on = [j for j, m in enumerate(moc) if di[max(m[2]-15, 0):m[2]+15].all()]; thieu = [j for j in on if j not in dung]
    r = dict(cham_dat=len(on), am_buoc=len(tb), am_thua=du, cham_khong_am=len(thieu), lech_di_ms=tk(v['di']), lech_chay_ms=tk(v['chay'])); return r
if __name__ == '__main__':
    for D in sys.argv[1:]:
        r = do(D); r = json.loads(json.dumps(r, default=float)); json.dump(r, open(D+'/do.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('==', D)
        for k, v in r.items():
            if k == 'don': [print('  ', q) for q in v]
            else: print(k, json.dumps(v, ensure_ascii=False))
