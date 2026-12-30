# -*- coding: utf-8 -*-
"""Tiếng thời tiết vào audio/thoi_tiet: mưa, gió bão (lặp khít vì dựng trong miền tần số) và ba tiếng sấm. Tự tổng hợp bằng numpy, không dùng bản thu. Chưa kiểm bằng tai."""
import os, wave, numpy as np
HZ = 48000; RA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'thoi_tiet'); os.makedirs(RA, exist_ok=True)
rng = np.random.default_rng(20261231)
def on(giay, pho):
    """Nhiễu tuần hoàn đúng `giay`, phổ biên độ pho(f)."""
    n = int(giay*HZ); f = np.fft.rfftfreq(n, 1/HZ); X = (rng.normal(size=f.size)+1j*rng.normal(size=f.size))*pho(np.maximum(f, 1)); X[0] = 0
    x = np.fft.irfft(X, n); return x/np.sqrt(np.mean(x*x))
dai = lambda a, b, d=2: lambda f: 1/np.sqrt(1+(a/f)**(2*d))/np.sqrt(1+(f/b)**(2*d))
def cham(giay, lo, hi, n=6):
    t = np.arange(int(giay*HZ))/HZ; s = sum(rng.uniform(.4, 1)/k*np.sin(2*np.pi*k*t/giay+rng.uniform(0, 6.28)) for k in range(1, n+1)); s = (s-s.min())/(s.max()-s.min()); return lo+(hi-lo)*s
def ghi(ten, x, dinh=.7):
    x = x/np.max(np.abs(x))*dinh; x = x if x.ndim == 2 else x[:, None]; w = wave.open(os.path.join(RA, ten+'.wav'), 'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(HZ); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    print(ten, '%.1f s' % (len(x)/HZ), 'kênh', x.shape[1], 'rms %.1f dBFS' % (20*np.log10(np.sqrt(np.mean(x*x)))), 'mối nối %.4f' % np.max(np.abs(x[0]-x[-1])))
def mua(g=20):
    ra = []
    for _ in range(2):
        x = .55*on(g, dai(1800, 9000, 1))*cham(g, .85, 1.1)+.6*on(g, dai(350, 1500, 1))*cham(g, .8, 1.1)+.25*on(g, dai(80, 260))
        n = x.size; giot = np.zeros(n)
        for _k in range(int(g*130)):      # hạt rơi gần, vòng qua mối nối
            i = rng.integers(n); m = int(rng.uniform(.004, .014)*HZ); t = np.arange(m)/HZ; giot[(i+np.arange(m)) % n] += rng.uniform(.3, 1)**2*np.sin(2*np.pi*rng.uniform(1400, 5200)*t)*np.exp(-t*rng.uniform(350, 900))
        ra.append(x+1.6*giot)
    return np.stack(ra, 1)
def gio(g=24):
    m = cham(g, .25, 1, 7); ra = []
    for _ in range(2): ra.append(on(g, dai(60, 240))*m+.55*on(g, dai(230, 420, 4))*m**2+.22*on(g, dai(520, 760, 6))*m**4+.08*on(g, dai(1200, 5000, 1))*m**2)
    return np.stack(ra, 1)
def sam(g, gan):
    t = np.arange(int(g*HZ))/HZ; ra = []; moc = np.sort(rng.uniform(.15, g*.55, 7)); manh = rng.uniform(.35, 1, 7)
    for _ in range(2):
        am = np.exp(-t*.75)*(1-np.exp(-t*30))+sum(a*np.exp(-np.maximum(t-b, 0)*2.4)*(1-np.exp(-np.maximum(t-b, 0)*14)) for a, b in zip(manh, moc))
        x = on(g, dai(28, 110))*am+.45*on(g, dai(90, 420, 1))*am**1.5
        x += gan*1.3*on(g, dai(300, 4500, 1))*np.exp(-t*7)*(1-np.exp(-t*220))*(.4+.6*np.abs(np.interp(t, np.arange(0, g+.02, .012), rng.normal(size=int((g+.02)/.012)+1)[:len(np.arange(0, g+.02, .012))])))
        ra.append(x*np.clip((g-t)/1.2, 0, 1))
    return np.stack(ra, 1)
ghi('AMB_Mua_Loop', mua(), .6); ghi('AMB_GioBao_Loop', gio(), .6)
for i, (g, k) in enumerate(((6.5, 1.), (7.5, .35), (8., .1))): ghi('SFX_Sam_%02d' % (i+1), sam(g, k), .85)
