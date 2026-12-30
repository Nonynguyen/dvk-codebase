# -*- coding: utf-8 -*-
"""Độ to thật trong game của từng nhóm âm: bình phương tối thiểu tệp nguồn vào đúng chỗ trong am_tong.wav. python do_muc.py <lượt>... -> do_muc.json cạnh lượt đầu"""
import sys, json, numpy as np
from scipy.io import wavfile
import do_game as g, kiem_am as k
A = {a['ten']: a for a in json.load(open(g.AM+'audio.json', encoding='utf-8'))['am']}
def do(Ds):
    H = {}; ra = {}
    for D in Ds:
        _, w = wavfile.read(D+'/am_tong.wav'); E = g.doc(D+'/am_su_kien.csv'); m = [g.sosfiltfilt(g.SOS, w[:, c].astype(float)) for c in (0, 1)]
        for i in range(len(E['t_am'])):
            if E['loai'][i] != 'am': continue
            t = E['am'][i]; s = g.nguon(t); c = E['cao_do'][i]; n = int(len(s)/c); s = g.sosfiltfilt(g.SOS, np.interp(np.arange(n)*c, np.arange(len(s)), s)); a = int(round(E['t_am'][i]*g.SR))
            if a+n > len(m[0]): continue
            b = [float(x[a:a+n]@s/(s@s)) for x in m]; H.setdefault(A[t]['nhom'], []).append((np.hypot(*b), E['am_luong'][i]*A[t]['am_luong_goi_y'], A[t]['do_to_100ms']))
        ra['LUFS '+D.split('/')[-1]] = round(float(k.lufs(w.astype(float).T)), 1)
    for n, v in H.items():
        v = np.array(v); x = v[:, 2]+g.db(np.maximum(v[:, 0], 1e-6)); ra[n] = dict(n=len(v), do_to_100ms_trung_vi=round(float(np.median(x)), 1), nho_nhat=round(float(x.min()), 1), to_nhat=round(float(x.max()), 1), he_so_game_so_voi_dat=round(float(np.median(g.db(v[:, 0]/v[:, 1]))), 1))
    return ra
if __name__ == '__main__':
    r = do(sys.argv[1:]); json.dump(r, open(sys.argv[1]+'/do_muc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); [print(a, json.dumps(b, ensure_ascii=False)) for a, b in r.items()]
