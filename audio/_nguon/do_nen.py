# -*- coding: utf-8 -*-
"""Đo hệ số từng nền NGAY TRONG am_tong.wav (không tin nhật ký): dò điểm bắt đầu của từng vòng lặp, rồi bình phương tối thiểu theo cửa sổ 0,25 s.
python do_nen.py <thư mục lượt> -> do_nen.json, nen.csv"""
import sys, json, csv, numpy as np
from scipy.signal import fftconvolve
import do_game as g
F4 = ['AMB_SongBo_Loop', 'AMB_GioDong_Loop', 'AMB_LaRung_Loop', 'AMB_GiotMua_Loop']; B = ['song', 'gio', 'la', 'giot']
def do(D):
    from scipy.io import wavfile
    _, w = wavfile.read(D+'/am_tong.wav'); w = w[:, 0].astype(float); F = g.doc(D+'/am_khung.csv'); t = F['t_am']; X = []; k = []
    for b, f in zip(B, F4):
        _, s = wavfile.read(g.AM+f+'.wav'); s = s/32768.; s = s if s.ndim == 1 else s[:, 0]; L = len(s)
        # đoạn 8 s nơi nền này to nhất
        lv = np.interp(np.arange(0, t[-1]-8, 1.), t, F[b]); a = int(np.argmax(np.convolve(lv, np.ones(8), 'valid')))*g.SR+g.SR; x = w[a:a+8*g.SR]
        d = np.diff; c = fftconvolve(np.r_[s, s[:len(x)]], x[::-1], 'valid')[:L]; i = int(np.argmax(np.abs(c))); k.append(round(float(np.abs(c[i])/np.partition(np.abs(np.delete(c, slice(max(i-200, 0), i+200))), -1)[-1]), 2))
        X.append(s[(np.arange(len(w))-a+i) % L])
    X = np.stack(X, 1); n = g.SR//4; m = len(w)//n; H = np.zeros((m, 4)); tt = (np.arange(m)+.5)/4
    # trọng số nghịch với năng lượng từng đoạn 5 ms để tiếng bước, tiếng giáp ít kéo lệch
    q = 240; e = np.sqrt((w[:len(w)//q*q].reshape(-1, q)**2).mean(1)); W = np.repeat(1/np.maximum(e, np.median(e)*.5)**2, q)
    for j in range(m):
        s = slice(max(j*n-n, 0), min(j*n+2*n, len(W))); A = X[s]*W[s, None]; H[j] = np.linalg.solve(A.T@X[s]+1e-9*np.eye(4), A.T@w[s])
    R = dict(do_ro_diem_bat_dau=dict(zip(B, k))); N = np.stack([np.interp(tt, t, F[b]) for b in B], 1); ok = tt > 5
    nh = np.r_[False, np.hypot(np.diff(F['x']), np.diff(F['y'])) > 100]
    for x in t[nh]: ok &= ~((tt > x-1) & (tt < x+4))
    K = np.array([np.sum(H[ok, i]*N[ok, i])/np.sum(N[ok, i]**2) for i in range(4)]); R['he_so_wav_tren_nhat_ky'] = {b: round(float(x), 3) for b, x in zip(B, K)}
    R['sai_lech_dB_p95_khi_nen_tren_0.15'] = {b: round(float(np.percentile(np.abs(g.db(np.abs(H[ok & (N[:, i] > .15), i])/K[i])-g.db(N[ok & (N[:, i] > .15), i])), 95)), 2) if (ok & (N[:, i] > .15)).any() else None for i, b in enumerate(B)}
    P = np.mean(X**2, 0); T = 10*np.log10((H**2*P).sum(1)+1e-12); v = ok[2:] & ok[:-2]; R['tong_nen_doi_dB_trong_0.5s'] = round(float(np.abs(T[2:]-T[:-2])[v].max()), 2); R['tong_nen_dB_min_max'] = [round(float(T[ok].min()), 1), round(float(T[ok].max()), 1)]
    csv.writer(open(D+'/nen.csv', 'w', newline='')).writerows([['t']+[b+'_wav' for b in B]+B]+[[round(float(a), 3) for a in np.r_[tt[j], H[j]/K, N[j]]] for j in range(m)]); json.dump(R, open(D+'/do_nen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return R
if __name__ == '__main__':
    for D in sys.argv[1:]: print(D, json.dumps(do(D), ensure_ascii=False))
