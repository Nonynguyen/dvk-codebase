# -*- coding: utf-8 -*-
"""Đối chứng cho do_game.py: cố ý làm hỏng bản ghi thật rồi xem phép đo có bắt được không. Kèm mức tiếng vút còn sót khi bị ngắt. python do_doi_chung.py <lượt am> -> doi_chung.json"""
import sys, json, copy, numpy as np
from scipy.io import wavfile
import do_game as g
D = sys.argv[1]; _, w = wavfile.read(D+'/am_tong.wav'); E = g.doc(D+'/am_su_kien.csv'); F = g.doc(D+'/am_khung.csv'); R = {}
def ham(e, i, n=1): return {k: np.concatenate([np.delete(v, i) if n == 0 else np.insert(v, i, v[i])]) for k, v in e.items()}
g0 = g.do(D, w, E, F); R['goc'] = dict(loi=g0['loi'], tre=g0['tre_ghi_am_ms'].get('trung_vi'))
r = g.do(D, np.roll(w, 4800, 0), E, F); R['dich_wav_100ms'] = dict(tre=r['tre_ghi_am_ms'].get('trung_vi'), vut_moc=r['lech_vut_moc_ms'].get('trung_vi'), vut_moc_goc=g0['lech_vut_moc_ms'].get('trung_vi'))
V = [i for i in range(len(E['am'])) if E['loai'][i] == 'am' and E['am'][i].startswith(g.VUT)]
R['bo_mot_vut'] = g.do(D, w, ham(E, V[0], 0), F)['loi']; R['vut_hai_lan'] = g.do(D, w, ham(E, V[0], 1), F)['loi']
e = copy.deepcopy(E); e['khung'] = E['khung'].copy(); yen = np.nonzero((F['toc_do'] < 5) & (F['montage'] == '') & (F['t_game'] > 5))[0][30]; b = [i for i in range(len(E['am'])) if E['am'][i].startswith('SFX_Buoc')][0]; e['khung'][b] = F['khung'][yen]; R['buoc_luc_dung_yen'] = g.do(D, w, e, F)['loi']
x = w.copy(); x[20*48000:21*48000] = 0; R['im_1s'] = g.do(D, x, E, F)['loi']; R['to_gap_6_lan'] = g.do(D, w*6, E, F)['loi']
f = dict(F); f['gio'] = F['gio'].copy(); q = (F['t_game'] > 48) & (F['t_game'] < 50); f['gio'][q] *= .5; R['gio_sut_nua'] = g.do(D, w, E, f)['loi']
# tiếng vút bị cắt: đỉnh rms 10 ms trên 300 Hz từ lúc gọi tới 60 ms sau lệnh cắt, so với tiếng vút trọn cùng loại
m = g.sosfiltfilt(g.SOS, w.mean(1).astype(float)); rms = lambda a, b: float(np.sqrt(np.convolve(m[int(a*g.SR):int(b*g.SR)]**2, np.ones(480)/480, 'valid')).max()); C = [i for i in range(len(E['am'])) if E['loai'][i] == 'cat_vut']; tron = {}; sot = []
for i in V:
    c = [j for j in C if 0 <= E['t_am'][j]-E['t_am'][i] < .4]; n = E['am'][i].rsplit('_', 1)[0]
    if c: sot.append((n, round(1000*(E['t_am'][c[0]]-E['t_am'][i])), rms(E['t_am'][i], E['t_am'][c[0]]+.06)))
    else: tron.setdefault(n, []).append(rms(E['t_am'][i], E['t_am'][i]+.4))
R['vut_bi_cat'] = [dict(loai=n, keu_ms=t, thap_hon_vut_tron_dB=round(float(g.db(np.median(tron[n])/r)), 1)) for n, t, r in sot if n in tron]
json.dump(R, open(D+'/doi_chung.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); [print(k, json.dumps(v, ensure_ascii=False)) for k, v in R.items()]
