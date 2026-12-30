# -*- coding: utf-8 -*-
"""Tổng hợp toàn bộ âm của demo Đảo Vọng Kiếm bằng numpy/scipy. Không dùng mẫu thu hay âm tải về.
Chạy: python tao_am.py  -> ghi ../*.wav (48 kHz, 16 bit). Hạt giống cố định theo tên tệp nên chạy lại ra đúng tệp cũ.
Sau đó chạy kiem_am.py để đo, ghi audio.json và ảnh phổ."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '4'
import sys, time, zlib, wave, warnings
import numpy as np
from scipy.signal import stft, istft, resample_poly

SR = 48000
warnings.filterwarnings("ignore", message="NOLA")      # chỉ hai đầu phần đệm không đủ cửa sổ chồng; phần đệm bị cắt bỏ
RA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1024, 256
PHI = [1, 1.59, 2.14, 2.30, 2.65, 2.92, 3.50, 4.06, 4.60, 5.13]     # tỉ lệ tần số riêng của tấm mỏng, không hài
VONG = [1, 2.83, 5.42]                                                 # vòng tròn nhỏ (mắt xích)

def rg(ten): return np.random.default_rng(zlib.crc32(('DVK1:'+ten).encode()))
def giay(s): return int(round(s*SR))
def truc(s): return np.arange(giay(s))/SR
def chuong(x, tam, rong): return np.exp(-0.5*((x-tam)/rong)**2)
def dinh_that(x): return float(np.max(np.abs(resample_poly(x, 4, 1, axis=-1))))

# ---------------------------------------------------------------- khối cơ bản
def loc(x, lo, hi, bac=3):
    """Lọc dải pha không bằng FFT, vòng tròn (dùng được cho vòng lặp)."""
    f = np.fft.rfftfreq(x.shape[-1], 1/SR); f[0] = 1e-3
    g = np.ones_like(f)
    if lo: g /= np.sqrt(1+(lo/f)**(2*bac))
    if hi: g /= np.sqrt(1+(f/hi)**(2*bac))
    if lo: g[0] = 0
    return np.fft.irfft(np.fft.rfft(x)*g, x.shape[-1])
def cham(r, n, lo, hi, buoc=1):
    """Đường biến thiên chậm, tuần hoàn, trung bình 0, độ lệch chuẩn 1; mỗi mẫu cách nhau buoc/SR."""
    f = np.fft.rfftfreq(n, buoc/SR); X = np.where((f >= lo) & (f <= hi), 1/np.sqrt(np.maximum(f, 1e-6)), 0)*np.exp(2j*np.pi*r.random(f.size))
    y = np.fft.irfft(X, n); return y/y.std()
def to_mau(nhieu, G, vong):
    """Tô phổ biến thiên theo thời gian: nhieu (n), G(f, khung). vong=True: mọi thứ tuần hoàn nên mép nối khít tuyệt đối."""
    n = nhieu.size
    if vong:
        assert n % H == 0
        m = 8; x = np.concatenate([nhieu[-m*H:], nhieu, nhieu[:m*H]])
        _, _, Z = stft(x, SR, nperseg=W, noverlap=W-H, boundary=None, padded=False)
        k = (np.arange(Z.shape[1])-m+W//(2*H)) % (n//H)
        _, y = istft(Z*G[:, k], SR, nperseg=W, noverlap=W-H, boundary=False)
        return y[m*H:m*H+n]
    x = np.concatenate([nhieu, np.zeros((-n) % H)]); _, _, Z = stft(x, SR, nperseg=W, noverlap=W-H)
    _, y = istft(Z*G[:, np.minimum(np.arange(Z.shape[1]), G.shape[1]-1)], SR, nperseg=W, noverlap=W-H)
    return y[:n]
F = np.fft.rfftfreq(W, 1/SR); LF = np.log2(np.maximum(F, 20))[:, None]
def dai(tam_hz, rong_oct): return np.exp(-0.5*((LF-np.log2(np.atleast_1d(tam_hz))[None, :])/rong_oct)**2)*(F[:, None] > 25)
def mode(n, t0, f, d, a, r, tx=2e-4):
    """Tổng dao động tắt dần. f Hz, d giây (tắt 1/e), a biên độ; tx: thời gian tiếp xúc, càng cứng càng ngắn."""
    y = np.zeros(n); i0 = giay(t0)
    if i0 >= n: return y
    f, d, a = map(np.atleast_1d, (f, d, a)); L = min(n-i0, giay(float(d.max())*8)+64); t = np.arange(L)/SR
    ok = f < 20000; f, d, a = f[ok], d[ok], a[ok]
    a = a/(1+(f*tx*2.2)**2)
    s = (a[:, None]*np.exp(-t/d[:, None])*np.sin(2*np.pi*f[:, None]*t+r.uniform(0, .6, f.size)[:, None])).sum(0)
    s *= 1-np.exp(-t/max(tx, 5e-5)); y[i0:i0+L] = s; return y
def tam(n, t0, f0, tat, r, k=9, tx=2e-4, a=1.):
    """Tấm giáp bị gõ; quai da giữ nên tắt nhanh."""
    q = np.array(PHI[:k])*r.normal(1, .025, k); f = f0*q; return a*mode(n, t0, f, tat/q**.8*r.uniform(.7, 1.3, k), r.uniform(.35, 1, k)/q**.35, r, tx)
def mat_xich(n, t0, r, a=1., f=None):
    f0 = f or r.uniform(2300, 4600); q = np.array(VONG)*r.normal(1, .02, 3); return a*mode(n, t0, f0*q, r.uniform(.006, .028)/q**.5, [1, r.uniform(.4, .9), r.uniform(.1, .4)], r, 6e-5)
def chum_xich(n, r, tam_t, rong, so, a=1.):
    """Nhiều mắt xích va nhau, dày quanh tam_t, thưa và nhẹ dần về sau."""
    y = np.zeros(n)
    for _ in range(so):
        t = tam_t+abs(r.normal(0, rong)) if r.random() < .8 else tam_t-r.random()*rong*.5
        y += mat_xich(n, max(t, .001), r, a*r.lognormal(-.6, .6)*np.exp(-max(t-tam_t, 0)/(rong*1.6)))
    return y
def no(n, t0, len_, tat, lo, hi, r, a=1.):
    """Cụm nhiễu: lên trong len_ giây, tắt theo tat, dải lo-hi."""
    t = np.arange(n)/SR-t0; e = np.where(t < 0, np.exp(-(t/max(len_*.5, 1e-4))**2), np.exp(-np.maximum(t-len_, 0)/tat))
    e = np.where((t >= 0) & (t < len_), 1., e) if len_ > .004 else np.where(t < 0, 0, e*(1-np.exp(-np.maximum(t, 0)/2e-4)))
    x = loc(r.standard_normal(n), lo, hi); return a*e*x/(x.std()+1e-12)*.3
def uych(n, t0, f1, f2, tat, r, a=1.):
    """Thân trầm của cú dậm: sin tắt dần, cao độ rơi từ f1 xuống f2."""
    t = np.maximum(np.arange(n)/SR-t0, 0); f = f2+(f1-f2)*np.exp(-t/.018); return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/tat)*(1-np.exp(-t/.0012))*(np.arange(n)/SR >= t0)
def hat(n, r, t0, dai_s, so, lo, hi, a=1., tat=.004):
    """Hạt: cát, sỏi, cọng cỏ. Mỗi hạt là một cụm nhiễu rất ngắn."""
    y = np.zeros(n+giay(.06)); L = giay(tat*7); e = np.exp(-np.arange(L)/SR/tat)*(1-np.exp(-np.arange(L)/SR/1.5e-4)); kho = loc(r.standard_normal(giay(1)), lo, hi); kho /= kho.std()
    for _ in range(so):
        i = giay(min(max(t0+r.beta(1.4, 2.6)*dai_s, 0), n/SR-1e-3)); j = r.integers(0, kho.size-L); y[i:i+L] += a*r.lognormal(-.7, .7)*.25*e*kho[j:j+L]
    return y[:n]
def bot(n, r, t0, f0, a=1.):
    """Bọt khí nhỏ trong nước hoặc bùn: sin tắt nhanh, cao độ đi lên."""
    t = np.arange(n)/SR-t0; q = np.maximum(t, 0); tat = 13/f0; f = f0*(1+.28*np.minimum(q/tat, 3)); return a*(t >= 0)*np.sin(2*np.pi*np.cumsum(f*(t >= 0))/SR)*np.exp(-q/tat)*(1-np.exp(-q/3e-4))

# ---------------------------------------------------------------- tiếng đơn
def giap_theo_buoc(n, r, t, a): return tam(n, t+r.uniform(.004, .014), r.uniform(900, 1500), .022, r, 8, 1.6e-4, .30*a)+chum_xich(n, r, t+.02, .035, r.integers(7, 14), .16*a)
def buoc(loai, k):
    """Gót chạm trước, mũi giày hạ sau 55-95 ms. Âm chính bắt đầu ở mẫu đầu tiên."""
    r = rg('buoc_%s_%d' % (loai, k)); n = giay(.46 if loai != 'da' else .42); g, m = .002, .002+r.uniform(.055, .095); p = r.uniform(.92, 1.1); am = r.uniform(.45, .7)
    if loai == 'dat':
        y = uych(n, g, 170*p, 72*p, .030, r, .62)+uych(n, m, 140*p, 80*p, .026, r, .36*am)+no(n, g, .005, .026, 200, 1300, r, 1.15)+no(n, m, .012, .038, 260, 1700, r, 1.05*am)
        # đế nhấc khỏi đất ướt: tiếng nhép quét dải tần lên
        t = np.arange(n//H+3)*H/SR; G = dai(420*p*2**(np.clip((t-m-.05)/.16, 0, 1)*1.5), .42)*(chuong(t, m+.12, .040)*.55)[None, :]
        y += to_mau(r.standard_normal(n), G, False)*2.0+hat(n, r, g, .22, r.integers(18, 32), 900, 4200, .42)
        for _ in range(r.integers(3, 7)): y += bot(n, r, r.uniform(m, m+.17), r.uniform(500, 1500), r.uniform(.03, .10))
        y += giap_theo_buoc(n, r, g, .42)
    elif loai == 'da':
        y = uych(n, g, 230*p, 105*p, .016, r, .60)+no(n, g, .0005, .0045, 900, 9000, r, 1.6)+no(n, g, .0005, .016, 250, 2200, r, .85)
        y += tam(n, g, 820*p, .013, r, 8, 1e-4, .42)+no(n, m, .0005, .006, 1100, 8000, r, .95*am)+uych(n, m, 210*p, 120*p, .014, r, .35*am)+tam(n, m, 1250*p, .011, r, 7, 1e-4, .28*am)
        y += hat(n, r, g+.012, m+.10, r.integers(26, 48), 1800, 9500, .30, .0025)+giap_theo_buoc(n, r, g, .95)
        t = np.arange(n)/SR; y += loc(r.standard_normal(n), 1600, 6500)*chuong(t, m+.045, .020)*.055*r.uniform(.5, 1.4)
    else:
        y = uych(n, g, 130*p, 66*p, .028, r, .50)+no(n, g, .008, .030, 110, 900, r, .42)
        t = np.arange(n//H+3)*H/SR; c = 2300*p*2**(.6*np.sin(2*np.pi*(t*r.uniform(2, 3.5)+r.random()))); e = .8*chuong(t, .040, .026)+am*chuong(t, m+.045, .038)+.35*chuong(t, m+.16, .045)*r.uniform(.3, 1)
        y += to_mau(r.standard_normal(n), (dai(c, .85)*e[None, :]), False)*.62+hat(n, r, .0, .33, r.integers(90, 150), 1400, 7500, .36, .003)+hat(n, r, .02, .25, r.integers(4, 9), 500, 1600, .35, .007)+giap_theo_buoc(n, r, g, .34)
    return y
def giap(k):
    r = rg('giap_xich_%d' % k); n = giay(r.uniform(.50, .68)); y = np.zeros(n); t = .004
    for i in range(r.integers(2, 5)):
        y += tam(n, t, r.uniform(620, 1900), r.uniform(.022, .050), r, 9, 1.4e-4, r.uniform(.75, 1.35)*.8**i); y += no(n, t, .0005, .005, 1500, 9000, r, .28*.8**i); t += r.uniform(.035, .12)
    y += chum_xich(n, r, r.uniform(.02, .05), r.uniform(.07, .12), r.integers(45, 80), .42)
    return y+chum_xich(n, r, r.uniform(.16, .28), .06, r.integers(12, 28), .22)
def vay(k):
    r = rg('vay_%d' % k); n = giay(r.uniform(.42, .62)); T = n/SR; t = np.arange(n//H+3)*H/SR; dn = r.uniform(.36, .52)*T
    e = np.exp(-0.5*((t-dn)/(np.where(t < dn, .30, .42)*dn))**2)+.45*chuong(t, dn+r.uniform(.10, .16), .035); e *= 1+.42*np.interp(t, np.linspace(0, T+.1, 40), r.standard_normal(40)).clip(-1.6, 1.6)
    c = 1700*r.uniform(.85, 1.2)*2**(.55*np.sin(np.pi*np.clip(t/T, 0, 1))); y = to_mau(r.standard_normal(n), (dai(c, .95)+.45*dai([5200.], .7)+.5*dai([420.], .7))*np.maximum(e, 0)[None, :], False)
    return y+hat(n, r, dn*.4, T*.55, r.integers(30, 60), 1500, 7000, .10, .003)
def vut(k, manh):
    """Vút kiếm: xoáy khí sau lưỡi, tần số tỉ lệ tốc độ mũi. Đỉnh đặt đúng 0,120 s (nhẹ) và 0,170 s (mạnh) sau đầu tệp."""
    r = rg('vut_%s_%d' % ('manh' if manh else 'nhe', k)); d0 = .170 if manh else .120; T = .62 if manh else .42; n = giay(T); t = np.arange(n//H+3)*H/SR
    len_, ha = (.052*r.uniform(.92, 1.1), .082*r.uniform(.9, 1.2)) if manh else (.036*r.uniform(.9, 1.12), .056*r.uniform(.88, 1.2)); v = np.exp(-0.5*((t-d0)/np.where(t < d0, len_, ha))**2); v2 = np.exp(-0.5*((t-d0)/np.where(t < d0, len_*1.5, ha*1.6))**2)
    c0 = (760 if manh else 1250)*r.uniform(.88, 1.14); f = 170+(c0-170)*v2
    G = dai(f, .42)*v+.55*dai(f*2.1, .50)*v**1.4+.22*dai(np.minimum(f*4.6, 9500), .75)*v**1.8+(1.0 if manh else .35)*dai(f*.42, .55)*v**.9
    y = to_mau(r.standard_normal(n), G, False); y /= np.abs(y).max(); tt = np.arange(n)/SR
    y *= 1+.16*np.sin(2*np.pi*r.uniform(24, 38)*tt+r.uniform(0, 6))      # lưỡi nghiêng nhẹ trong đường chém
    fr = np.interp(tt, t, f); y += .10*np.sin(2*np.pi*np.cumsum(fr*1.02)/SR+3*loc(r.standard_normal(n), 5, 60))*np.interp(tt, t, v**1.6)
    q = np.array(PHI[:5])*r.normal(1, .01, 5); y += .016*np.interp(tt, t, v2)*np.sin(2*np.pi*2350*q[:, None]*tt).sum(0)/3      # ánh thép rất nhẹ
    if manh: y += .30*loc(r.standard_normal(n), 50, 190)*np.interp(tt, t, v2)*2.2
    return y
def cam_kiem():
    """Mũi kiếm cắm xuống nền đất lẫn sỏi, lưỡi ngân ngắn vì tay đang nắm chuôi."""
    r = rg('kiem_chong_dat'); n = giay(.85); g = .003
    y = uych(n, g, 190, 78, .034, r, .85)+no(n, g, .0008, .010, 700, 7000, r, 1.0)+no(n, g, .004, .035, 180, 1500, r, .65)+hat(n, r, g, .16, 34, 900, 6500, .36)
    f = np.array([410, 1130, 2215, 3660, 5470, 7630])*r.normal(1, .01, 6); y += .34*mode(n, g, f, [.10, .17, .15, .10, .06, .035], [.5, 1, .8, .55, .35, .2], r, 1.3e-4)
    return y+tam(n, g+.030, 1450, .03, r, 7, 1.5e-4, .12)+chum_xich(n, r, g+.06, .07, 22, .10)
def nhac_kiem():
    """Mũi rời đất: sột ngắn, đất rơi, lưỡi rung khẽ."""
    r = rg('kiem_nhac'); n = giay(.72); t = np.arange(n//H+3)*H/SR; e = np.where(t < .14, (t/.14)**1.6, np.exp(-np.maximum(t-.14, 0)/.035))
    y = to_mau(r.standard_normal(n), (dai(900*2**(1.5*np.clip(t/.15, 0, 1)), .75)*e[None, :]), False)*.95+hat(n, r, .01, .34, 60, 800, 6000, .34); tt = np.arange(n)/SR
    f = np.array([1130, 2215, 3660, 5470, 7630])*r.normal(1, .01, 5); y += .20*mode(n, .135, f, [.13, .15, .12, .07, .04], [.6, 1, .8, .5, .25], r, 2.5e-4)
    y += no(n, .135, .001, .014, 300, 1800, r, .30)
    return y+chum_xich(n, r, .20, .08, 20, .12)+tam(n, .21, 1250, .03, r, 7, 1.5e-4, .10)
def nhay(k):
    """Đạp đất bật lên: đế nghiến, váy phần phật, giáp xóc lên. Đạp ở đầu tệp."""
    r = rg('nhay_len_%d' % k); n = giay(.60); p = r.uniform(.92, 1.1); t = np.arange(n//H+3)*H/SR
    y = uych(n, .004, 125*p, 60*p, .040, r, .70)+no(n, .004, .020, .035, 160, 1600, r, .75)+hat(n, r, .0, .16, r.integers(40, 70), 900, 6500, .32)
    y += to_mau(r.standard_normal(n), dai(1500*p*2**(.8*chuong(t, .17, .08)), .9)*(chuong(t, r.uniform(.13, .18), .060)+.5*chuong(t, r.uniform(.28, .34), .05))[None, :], False)*.34
    y += tam(n, r.uniform(.02, .05), r.uniform(700, 1050), .040, r, 9, 1.6e-4, .34)+tam(n, r.uniform(.08, .13), r.uniform(1100, 1700), .030, r, 8, 1.4e-4, .24)
    return y+chum_xich(n, r, .04, .10, r.integers(45, 70), .26)
def dap(k):
    """Chạm đất hai chân gần như cùng lúc, cả bộ giáp dồn xuống rồi lắng."""
    r = rg('cham_dat_%d' % k); n = giay(.95); g, h = .003, .003+r.uniform(.012, .034); p = r.uniform(.92, 1.08); y = np.zeros(n)
    for t0, a in ((g, 1.), (h, .75)): y += uych(n, t0, 165*p, 48*p, .062, r, 1.05*a)+no(n, t0, .003, .030, 80, 800, r, .80*a)+no(n, t0, .0008, .010, 900, 7500, r, .60*a)
    y += hat(n, r, g, .30, r.integers(60, 95), 700, 6500, .34); t = g+.010
    for i in range(6): y += tam(n, t, r.uniform(520, 1700), r.uniform(.030, .060), r, 10, 1.6e-4, .52*.80**i); t += r.uniform(.012, .055)
    y += chum_xich(n, r, .02, .12, r.integers(85, 120), .36)+chum_xich(n, r, r.uniform(.26, .34), .09, r.integers(22, 40), .20); tt = np.arange(n//H+3)*H/SR
    return y+to_mau(r.standard_normal(n), dai([1500.], .9)*(chuong(tt, .16, .075))[None, :], False)*.22

# ---------------------------------------------------------------- nền lặp, tuần hoàn theo cấu tạo
def vong_quanh(t, t0, T): return (t-t0+T/2) % T-T/2
def rac(y, i, s, L, R): j = (i+np.arange(s.size)) % y.shape[1]; y[0, j] += L*s; y[1, j] += R*s
def ngan(y, r, tat, hi, uot):
    """Tiếng vang ngoài trời rất ngắn, chập vòng tròn nên không phá mép nối."""
    n = y.shape[1]; ra = y.copy()
    for c in (0, 1):
        h = np.zeros(n); L = giay(tat*6); h[:L] = r.standard_normal(L)*np.exp(-np.arange(L)/SR/tat); h[:giay(.008)] = 0; h = loc(h, 150, hi); h /= np.sqrt((h**2).sum()); ra[c] += uot*np.fft.irfft(np.fft.rfft(y[c])*np.fft.rfft(h), n)
    return ra
def song():
    T = 36.; n = giay(T); K = n//H; r = rg('nen_song'); t = np.arange(K)*H/SR; chung = r.standard_normal(n); y = np.zeros((2, n))
    luc = np.cumsum(r.uniform(4.1, 6.4, 7)); luc = luc/luc[-1]*T+r.uniform(-.5, .5, 7); suc = r.uniform(.55, 1, 7); pan = r.uniform(-.65, .65, 7); nen = 1+.18*cham(r, K, .05, .4, H)
    for c in (0, 1):
        G = (.17*dai([110.], 1.1)+.11*dai([420.], 1.2)+.035*dai([1900.], 1.3))*nen[None, :]       # sóng xa liên tục
        bot_ = 1+.32*cham(r, K, 5, 24, H).clip(-2.2, 2.2)
        for tw, s, p in zip(luc, suc, pan):
            d = vong_quanh(t, tw, T); q = np.maximum(d, 0); g = s*np.sqrt(.5*(1+(p if c else -p)))*1.41; tre = .02*p*(1 if c else -1); d = d+tre
            G = G+.55*g*dai([95.], .85)*np.exp(-0.5*(d/np.where(d < 0, 1.1, .7))**2)                  # con sóng dâng
            G = G+g*dai(700*2**(-.7*np.minimum(q, 2)), 1.25)*np.where(d < 0, np.exp(-(d/.22)**2), np.exp(-q/.85))*.62     # vỡ vào đá
            e = np.where(d < 0, 0, (1-np.exp(-q/.35))*np.exp(-q/1.9)); G = G+.30*g*dai(5200*2**(-.32*np.minimum(q, 5)), 1.0)*(e*bot_)[None, :]     # bọt rào rồi rút
        y[c] = to_mau(.62*chung+.78*r.standard_normal(n), G, True)
    kho = [loc(r.standard_normal(giay(.03)), 900, 5200)*np.exp(-np.arange(giay(.03))/SR/r.uniform(.0025, .006)) for _ in range(40)]; m = y.std()
    for tw, s, p in zip(luc, suc, pan):                                                                 # sỏi lăn theo nước rút
        for _ in range(int(170*s)):
            u = r.beta(2, 2.4)*3.1+1.2; a = m*r.lognormal(-.5, .6)*.42*s; w = np.clip(p+r.normal(0, .35), -.9, .9); rac(y, giay(tw+u), kho[r.integers(40)], a*np.sqrt(.5*(1-w)), a*np.sqrt(.5*(1+w)))
    return y
def gio():
    T = 40.; n = giay(T); K = n//H; r = rg('nen_gio'); chung = r.standard_normal(n); g0 = .8*cham(r, K, .025, .14, H)+.45*cham(r, K, .14, .6, H); g0 = np.tanh(g0*.75)/.75; y = np.zeros((2, n))
    for c in (0, 1):
        g = np.roll(g0, giay(.16)//H*c)+.16*cham(r, K, .3, 2, H); muc = 10**(5.2*g/20); la = 1+.30*cham(r, K, 6, 18, H).clip(-2.2, 2.2)
        G = dai(330*2**(.50*g), .95)*muc+.60*dai([95.], .9)*muc**.6+.12*dai(1250*2**(.4*g), .9)*muc**1.4
        G = G+.042*dai(4300*2**(.18*g), .85)*(muc**2.1*la)[None, :]+.17*dai(610*2**(.42*g), .10)*np.maximum(muc-1.05, 0)       # cỏ khô xào xạc; gió rít khẽ ở đỉnh cơn
        y[c] = to_mau(.45*chung+.89*r.standard_normal(n), G, True)
    return y
def la():
    T = 32.; n = giay(T); K = n//H; r = rg('nen_la'); chung = r.standard_normal(n); g0 = .9*cham(r, K, .03, .16, H)+.35*cham(r, K, .16, .5, H); g0 = np.tanh(g0*.7)/.7; y = np.zeros((2, n)); muc_ = 10**(4.2*g0/20)
    for c in (0, 1):
        g = np.roll(g0, -giay(.22)//H*c)+.20*cham(r, K, .4, 2.5, H); muc = 10**(4.2*g/20); r1 = 1+.36*cham(r, K, 4, 14, H).clip(-2.2, 2.2); r2 = 1+.40*cham(r, K, 9, 30, H).clip(-2, 2)
        G = dai(2900*2**(.22*g), .80)*(muc*r1)[None, :]+.55*dai(6400*2**(.12*g), .60)*(muc**1.3*r2)[None, :]+.30*dai([260.], 1.0)*muc**.7
        y[c] = to_mau(.30*chung+.95*r.standard_normal(n), G, True)
    m = y.std(); kho = []
    for _ in range(80):                                                                                   # từng chiếc lá chạm nhau
        L = giay(r.uniform(.006, .022)); kho.append(loc(r.standard_normal(L), r.uniform(1300, 3000), r.uniform(6000, 11000), 2)*np.exp(-np.arange(L)/SR/r.uniform(.0012, .005)))
    cum = np.cumsum(muc_**2); cum = cum/cum[-1]
    for _ in range(int(T*170)):
        i = int(np.searchsorted(cum, r.random()))*H+r.integers(H); a = m*r.lognormal(-.4, .75)*.95; w = r.uniform(-.95, .95); rac(y, i, kho[r.integers(80)], a*np.sqrt(.5*(1-w)), a*np.sqrt(.5*(1+w)))
    return y
def giot():
    T = 32.; n = giay(T); K = n//H; r = rg('nen_giot'); y = np.zeros((2, n)); L = giay(.20); so = int(T*4.6); luc = (np.arange(so)+r.uniform(-1.4, 1.4, so))/so*T
    for tl in luc:
        xa = r.beta(1.3, 1.6); a = 10**(-(4+22*xa)/20)*r.uniform(.7, 1.2); k = r.random(); s = np.zeros(L)
        if k < .40:                                                                                       # rơi trên lá
            s = no(L, .001, .0005, r.uniform(.002, .005), 900, 7500, r, 1.1)+mode(L, .001, r.uniform(650, 1700)*np.array([1, 1.7, 2.6]), [.010, .007, .004], [1, .5, .3], r, 2e-4)*.55
        elif k < .75:                                                                                    # rơi xuống vũng: tách rồi bọt
            f = r.uniform(900, 2900); s = no(L, .001, .0005, .0014, 2500, 11000, r, .55)+bot(L, r, r.uniform(.006, .018), f, .75)
            if r.random() < .45: s = s+bot(L, r, r.uniform(.03, .06), f*r.uniform(1.15, 1.7), .30)
        else: s = no(L, .001, .001, r.uniform(.006, .012), 220, 1900, r, 1.1)+uych(L, .001, 260, 150, .012, r, .35)     # rơi xuống đất mềm
        if xa > .2: s = loc(s, 0, 12000*2**(-2.6*xa), 1)
        s *= np.clip((L-np.arange(L))/giay(.02), 0, 1)*np.clip(np.arange(L)/24, 0, 1); w = r.uniform(-.95, .95); tre = giay(.0003*abs(w)); q = np.concatenate([np.zeros(tre), s])
        trai, phai = (np.concatenate([s, np.zeros(tre)]), q) if w < 0 else (q, np.concatenate([s, np.zeros(tre)])); i = giay(tl % T); rac(y, i, trai, a*np.sqrt(.5*(1-w)), 0); rac(y, i, phai, 0, a*np.sqrt(.5*(1+w)))
    y = ngan(y, r, .16, 4200, .34); chung = r.standard_normal(n)
    for c in (0, 1): z = to_mau(.4*chung+.92*r.standard_normal(n), (.5*dai([520.], 1.4)+.35*dai([3600.], 1.1))*(1+.15*cham(r, K, .05, .5, H))[None, :], True); y[c] += z/z.std()*.0042     # không khí ẩm rất khẽ
    return y

# ---------------------------------------------------------------- danh sách và ghi tệp
def ds():
    """(tên, nhóm, lặp, hàm, mô tả)"""
    ra = [('AMB_SongBo_Loop', 'nen_song', True, song, 'Sóng vỗ bờ đá: dâng, vỡ, bọt rào, sỏi lăn theo nước rút'), ('AMB_GioDong_Loop', 'nen_gio', True, gio, 'Gió đồng trống, từng cơn, cỏ úa xào xạc'),
          ('AMB_LaRung_Loop', 'nen_la', True, la, 'Lá rừng, xạc xào theo cơn gió'), ('AMB_GiotMua_Loop', 'nen_giot', True, giot, 'Nhỏ giọt sau mưa: trên lá, xuống vũng, xuống đất')]
    for m, t, d in (('dat', 'DatAm', 'đất ẩm'), ('da', 'Da', 'đá'), ('co', 'Co', 'cỏ ướt')): ra += [('SFX_Buoc_%s_%02d' % (t, k), 'buoc_'+m, False, (lambda m=m, k=k: buoc(m, k)), 'Bước chân giày giáp trên '+d) for k in range(1, 6)]
    ra += [('SFX_GiapXich_%02d' % k, 'giap_xich', False, (lambda k=k: giap(k)), 'Tấm giáp và xích lách cách') for k in range(1, 6)]
    ra += [('SFX_Vay_%02d' % k, 'vay', False, (lambda k=k: vay(k)), 'Váy vải sột soạt') for k in range(1, 4)]
    ra += [('SFX_Kiem_VutNhe_%02d' % k, 'kiem_vut_nhe', False, (lambda k=k: vut(k, False)), 'Vút kiếm nhẹ') for k in range(1, 4)]
    ra += [('SFX_Kiem_VutManh_%02d' % k, 'kiem_vut_manh', False, (lambda k=k: vut(k, True)), 'Vút kiếm mạnh') for k in range(1, 3)]
    ra += [('SFX_Kiem_ChongDat_01', 'kiem_chong', False, cam_kiem, 'Chống mũi kiếm xuống đất'), ('SFX_Kiem_Nhac_01', 'kiem_nhac', False, nhac_kiem, 'Nhấc mũi kiếm khỏi đất')]
    ra += [('SFX_NhayLen_%02d' % k, 'nhay_len', False, (lambda k=k: nhay(k)), 'Đạp đất nhảy lên') for k in (1, 2)]
    return ra+[('SFX_ChamDat_%02d' % k, 'cham_dat', False, (lambda k=k: dap(k)), 'Chạm đất sau cú nhảy') for k in (1, 2)]
def hoan_thien(y, lap, dinh_db):
    y = np.atleast_2d(np.asarray(y, float)); n = y.shape[1]
    if lap: y = np.stack([loc(c, 28, 17000, 4) for c in y])
    else:
        y = np.stack([loc(np.concatenate([c, np.zeros(SR//2)]), 32, 17500, 2)[:n] for c in y]); a, b = 24, giay(.045); y[:, :a] *= np.sin(np.linspace(0, np.pi/2, a))**2; y[:, -b:] *= np.cos(np.linspace(0, np.pi/2, b))**2
        y -= y.mean(1, keepdims=True)*(np.hanning(n)/np.hanning(n).mean())       # khử DC mà vẫn về 0 ở hai đầu
    return y*10**(dinh_db/20)/dinh_that(y)
def ghi(ten, y, lap):
    """16 bit. Nền lặp thêm dither TPDF (nhiễu trắng nên không ảnh hưởng mép nối); tiếng đơn làm tròn thẳng để đuôi về đúng 0."""
    q = y.T*32767
    if lap: r = rg(ten+'/dither'); q = q+r.random(q.shape)-r.random(q.shape)
    q = np.clip(np.round(q), -32767, 32767).astype('<i2')
    with wave.open('%s/%s.wav' % (RA, ten), 'wb') as f: f.setnchannels(y.shape[0]); f.setsampwidth(2); f.setframerate(SR); f.writeframes(q.tobytes())
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); chi = sys.argv[1:]
    for ten, nhom, lap, ham, _ in ds():
        if chi and not any(c in ten for c in chi): continue
        t0 = time.time(); y = hoan_thien(ham(), lap, -4. if lap else -3.); ghi(ten, y, lap); print('%-24s %d kênh %6.2f s  (%.1f s)' % (ten, y.shape[0], y.shape[1]/SR, time.time()-t0), flush=True)
