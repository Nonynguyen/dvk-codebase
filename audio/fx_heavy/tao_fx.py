# -*- coding: utf-8 -*-
"""Bốn nhóm tiếng cho mock HeavyFX, tổng hợp bằng mã, dùng lại khối của tao_am.py. python tao_fx.py -> *.wav cạnh tệp này."""
import os, sys, wave
O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(O), '_nguon')); sys.dont_write_bytecode = True
import numpy as np
from tao_am import SR, rg, giay, loc, no, uych, tam, hat, mode, hoan_thien
def bao(x): return np.tanh(1.7*x)
def gam():
    """Dâng 0,58 s rồi cắt gọn trước cú vút; hài 2, 3 để loa nhỏ còn nghe được."""
    r = rg('fx_gam'); n = giay(.68); t = np.arange(n)/SR; u = np.clip(t/.58, 0, 1); e = u**2.2*np.where(t < .58, 1, np.exp(-(t-.58)/.018))
    ph = 2*np.pi*np.cumsum(46+52*u**1.6)/SR; y = np.sin(ph)+.55*np.sin(2*ph+.4)+.32*np.sin(3*ph)
    x = loc(r.standard_normal(n), 110, 620); hot = loc(r.standard_normal(n), 1400, 5200)
    return e*(y*(1+.22*np.sin(2*np.pi*21*t))+.75*x/x.std()*.5+.22*hot/hot.std()*u**3)
def xe(k):
    """Đỉnh ở 30 ms (gọi sớm 0,03 s): nổ gọn, xé dải cao quét xuống, thân trầm rơi, thép ngân."""
    r = rg('fx_xe_%d' % k); n = giay(1.1); t = np.arange(n)/SR; g = .028; q = np.maximum(t-g, 0); p = r.uniform(.94, 1.06)
    y = no(n, g, .002, .016, 500, 11000, r, 2.6)+no(n, g, .012, .075, 180, 1500, r, 1.7)+1.7*uych(n, g, 150*p, 38*p, .19, r)
    a = loc(r.standard_normal(n), 2200, 9000); b = loc(r.standard_normal(n), 600, 2400); m = np.exp(-q/.05)
    y += (t >= g)*(a/a.std()*m*.34+b/b.std()*(1-m)*.42)*np.exp(-q/.11)
    y += .5*tam(n, g+.004, 540*p, .42, r, 9, 7e-5)+.20*tam(n, g+.006, 1730*p, .30, r, 6, 5e-5)
    return bao(y*.8)
def dap(k):
    r = rg('fx_dap_%d' % k); n = giay(.75); p = r.uniform(.94, 1.06)
    return bao(1.5*uych(n, .028, 118*p, 36*p, .13, r)+no(n, .028, .006, .055, 60, 420, r, 1.3))+hat(n, r, .04, .42, 70, 500, 4200, .30, .004)
def tan(k):
    r = rg('fx_tan_%d' % k); n = giay(1.3); t = np.arange(n)/SR; y = np.zeros(n)
    for _ in range(64): y += no(n, .01+min(r.exponential(.33), 1.2), .0004, r.uniform(.0008, .005), r.uniform(900, 2600), 9500, r, r.lognormal(-.9, .8))
    x = loc(r.standard_normal(n), 700, 3800); return y+x/x.std()*.05*np.exp(-t/.35)
for ten, f in [('Gam_01', gam)]+[('Xe_%02d' % k, lambda k=k: xe(k)) for k in (1, 2, 3)]+[('Dap_%02d' % k, lambda k=k: dap(k)) for k in (1, 2)]+[('Tan_%02d' % k, lambda k=k: tan(k)) for k in (1, 2)]:
    y = hoan_thien(f(), False, -3.); q = np.clip(np.round(y.T*32767), -32767, 32767).astype('<i2')
    with wave.open('%s/SFX_FX_%s.wav' % (O, ten), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(q.tobytes())
    print(ten, 'dai %.2f' % (y.shape[1]/SR), 'dinh luc %.3f' % (np.abs(y[0]).argmax()/SR), 'rms %.1f dB' % (20*np.log10(y.std())))
