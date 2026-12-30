# -*- coding: utf-8 -*-
"""Tiếng kiếm lửa bản 2: chất liệu là tiếng lửa CC0 (vfx/nguon/tieng_lua_cc0), nắn theo đường chém. python tao_lua2.py -> thu/<tên>.wav
Bat_A..C: bén lửa. Chay: lửa chạy dọc lưỡi 2,2 giây. Vu<đòn>_A..C: tiếng vù của từng đòn, đỉnh đúng 0,18 s sau đầu tệp (DVKHeavyFX.cpp gọi sớm chừng đó)."""
import os, sys, wave, subprocess
O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(O), '_nguon')); sys.dont_write_bytecode = True
import numpy as np
from tao_am import SR, H, rg, giay, loc, cham, to_mau, dai, uych, tam, hoan_thien
from kiem_am import to100
G = os.path.join(O, '../../vfx/nguon/tieng_lua_cc0/'); DINH = .18
def doc(f, cao=1.):
    """Đọc mono 48 kHz; cao<1 là hạ giọng (dài ra)."""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', G+f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float)
    k = np.flatnonzero(np.abs(x) > .02*np.abs(x).max()); x = x[k[0]:k[-1]+1]      # bỏ khoảng im hai đầu
    return np.interp(np.arange(0, x.size-1, cao), np.arange(x.size), x)
def phang(x):
    """San phẳng phổ và âm lượng chậm, giữ lại chất phần phật của lửa."""
    X = np.fft.rfft(x); P = np.abs(X)**2; f = np.log2(np.fft.rfftfreq(x.size, 1/SR)+20); o = np.linspace(f[0], f[-1], 40); i = np.clip(np.digitize(f, o)-1, 0, 39)
    m = np.bincount(i, P, 40)/np.maximum(np.bincount(i, minlength=40), 1); X = X/np.sqrt(np.interp(f, o, m+1e-7*m.max())); y = np.fft.irfft(X, x.size)
    k = np.hanning(giay(.16)); e = np.sqrt(np.convolve(y**2, k/k.sum(), 'same')); return y/(e+.08*e.max())
def lat(x, n, r): # lấy một đoạn n mẫu, thiếu thì nối vòng
    while x.size < n+10: a = min(2400, x.size//4); w = np.linspace(0, 1, a); x = np.concatenate([x[:-a], x[-a:]*np.sqrt(1-w)+x[:a]*np.sqrt(w), x[a:]])
    i = r.integers(0, x.size-n); return x[i:i+n]
NHAT = {1: (.070, .110, 640, .95), 2: (.078, .135, 560, .85), 3: (.082, .150, 600, .90), 4: (.075, .230, 430, 1.)}   # lên, xuống (giây), tần số lúc nhanh nhất, độ dày
CHAT = {'A': ('fireball/fireball.wav', .9), 'B': ('fire_staff/LEGIT_FIR_Fire_Staff 25-Audio.wav', 1.), 'C': ('catching_fire/flame.ogg', .7)}
def vu(d, kieu):
    r = rg('lua2_vu%d%s' % (d, kieu)); len_, ha, c0, day = NHAT[d]; n = giay(DINH+ha*3.6+.12); t = np.arange(n)/SR; T = np.arange(n//H+3)*H/SR
    bao = lambda u, k=1.: np.exp(-.5*((u-DINH)/np.where(u < DINH, len_*k, ha*k))**2)
    x = phang(lat(doc(*CHAT[kieu]), n, r)); v = bao(T); f = 150+(c0-150)*bao(T, 1.25)                     # giọng lên theo tốc độ kiếm rồi hạ xuống
    y = to_mau(x, dai(f, .50)*v+.45*dai(f*2., .45)*v**1.5+.7*dai(f*.45, .5)*v**.8, False)
    y = y/y.std()*(1+.22*np.sin(2*np.pi*r.uniform(13, 17)*t+r.uniform(0, 6)))                               # ngọn lửa bị gió quạt phần phật
    y += day*.45*loc(r.standard_normal(n), 55, 130)*8*bao(t, 1.1)
    if d == 4: y += .5*to_mau(phang(lat(doc(*CHAT[kieu]), n, r)), dai(np.full(T.size, 260.), .7)*bao(T, 1.7), False)
    y = loc(y, 50, 2600, 2); m = giay(.004); y[:m] *= np.linspace(0, 1, m); q = giay(.06); y[-q:] *= np.linspace(1, 0, q)**2; return y
def bat(k):
    r = rg('lua2_bat'+k); n = giay(1.5); t = np.arange(n)/SR
    if k == 'A': a = doc('catching_fire/flame.ogg', 1.)[giay(.05):]
    elif k == 'B': a = doc('fireball/fireball.wav', 1.15)[giay(.22):]
    else: a = doc('fire_staff/LEGIT_FIR_Fire_Staff 12-Audio.wav', 1.)
    y = np.zeros(n); a = a[:n]; y[:a.size] = a/np.abs(a).max()
    nen = lat(doc('fire_staff/LEGIT_FIR_Fire_Staff 25-Audio.wav'), n, r); y += .18*nen/nen.std()*.3*np.clip(t/.15, 0, 1)
    y = loc(y, 45, 5200, 2); y = y+1.6*loc(y, 260, 5200, 1)                                             # nâng phần giữa để loa nhỏ nghe được
    y = np.tanh(1.6*y/np.abs(y).max())*np.interp(t, [0, .004, .9, 1.5], [0, 1, .8, 0]); return y
def chay():
    r = rg('lua2_chay'); n = giay(2.75); t = np.arange(n)/SR; T = np.arange(n//H+3)*H/SR; u = np.clip(T/2.2, 0, 1)
    x = lat(doc('fire_staff/LEGIT_FIR_Fire_Staff 25-Audio.wav')[:giay(10)], n, r); f = 700*(300/700)**u    # mũi mảnh cao hơn, gốc dày trầm hơn
    y = .7*x/x.std()+.6*to_mau(phang(x), dai(f, .6), False)/.35*.5
    tach = loc(lat(doc('fire_crackling/fire-1.wav'), n, r), 500, 6500, 2); y = y/y.std()+.55*np.clip(tach/tach.std(), -7, 7)   # củi nổ thật
    return loc(y, 45, 6000, 2)*np.interp(t, [0, .25, 1.9, 2.25, 2.75], [0, .7, 1., .8, 0])
def tach_cui(f, n, r, a):
    """Tiếng củi nổ lấy từ bản thu: chỉ giữ các cú nổ, bỏ nền xì; chặn cú quá to để không chói."""
    x = loc(lat(doc(f), n, r), 350, 5200, 2); k = np.hanning(giay(.012)); e = np.sqrt(np.convolve(x**2, k/k.sum(), 'same')); m = np.median(e)
    x = x*np.clip((e/m-1.6)/2.5, 0, 1); return a*np.tanh(x/(np.percentile(np.abs(x), 99.7)+1e-9))
CUI = {'A': (.75, 1.0, .55), 'B': (1.15, .55, .75), 'C': (1.1, 1.0, 1.)}      # nền rực, củi nổ, độ phập phồng
def cui(k):
    """Bật lửa kiểu đốt củi: nền lửa rực đều, giọng không trượt nên không ra tiếng vù; bén nhanh rồi cháy dọc lưỡi 2,2 giây."""
    r = rg('lua3_cui'+k); n = giay(3.1); t = np.arange(n)/SR; T = np.arange(n//H+3)*H/SR; ruc, no_, phong = CUI[k]
    x = phang(lat(doc('fireplace/fire.wav'), n, r)); nen = to_mau(x, dai(np.full(T.size, 230.), .75)+.55*dai(np.full(T.size, 560.), .6)+.10*dai(np.full(T.size, 1500.), .7), False)
    nen = nen/nen.std()*np.clip(1+.30*phong*cham(r, n, 5, 11)+.18*phong*cham(r, n, 1, 3), .25, 2)      # phập phồng "rực rực"
    y = .20*ruc*nen+tach_cui('fire_crackling/fire-1.wav', n, r, .55*no_)+tach_cui('fireplace/fire.wav', n, r, .45*no_)
    return loc(y, 60, 5200, 2)*np.interp(t, [0, .05, .22, .7, 2.0, 2.4, 3.1], [0, .55, 1., .85, .9, .6, 0])
def vang(x, r, tat, toi, tre=.02):
    """Vang nhà thờ đá: đuôi nhiễu tắt dần, càng về sau càng tối."""
    m = giay(tat*1.3); t = np.arange(m)/SR; w = r.standard_normal(m)
    ir = (loc(w, 120, toi, 2)*np.exp(-6.9*t/tat)+.8*loc(w, 120, toi*.35, 2)*np.exp(-5.2*t/tat))*np.clip((t-tre)/.03, 0, 1); ir /= np.sqrt((ir**2).sum())
    k = x.size+m; return np.fft.irfft(np.fft.rfft(x, k)*np.fft.rfft(ir, k), k)[:x.size]
def ngan(x, fs, q):
    """Cho tiếng lửa đi qua các thanh cộng hưởng hẹp: lửa "hát" theo nốt, không phải nhạc cụ gắn thêm."""
    X = np.fft.rfft(x); F = np.fft.rfftfreq(x.size, 1/SR); G = np.zeros(F.size)
    for f, a in fs: G += a/np.sqrt(1+(q*(F/f-f/np.maximum(F, 1)))**2)
    return np.fft.irfft(X*G, x.size)
def hop_xuong(r, n, not_, a_e_o):
    """Bè giọng trầm mờ: nhiều giọng lệch nhau nhẹ, lọc qua ba dải nguyên âm."""
    t = np.arange(n)/SR; y = np.zeros(n)
    for f0 in not_:
        for _ in range(5):
            f = f0*2**(r.normal(0, 9)/1200)*(1+.004*np.sin(2*np.pi*r.uniform(4.2, 5.8)*t+r.uniform(0, 6))+.002*cham(r, n, .5, 4)); p = 2*np.pi*np.cumsum(f)/SR+r.uniform(0, 6)
            y += sum(np.sin(h*p)/h for h in range(1, int(min(22, 3000/f0))))
    F = np.fft.rfftfreq(n, 1/SR); G = sum(a*np.exp(-.5*((F-c)/b)**2) for c, b, a in a_e_o); return np.fft.irfft(np.fft.rfft(y)*G, n)
# Nốt: Rê, La, Mi giáng: quãng năm trống rồi nửa cung lơ lửng, tối và linh thiêng. Mỗi kiểu: (dập, củi rực, lửa hát, hợp xướng, vang).
# Không thêm lớp thép hay chuông: chủ dự án chê tiếng "keng" ở đầu (bản cũ: ban_keng_v3).
PHEP = {'A': (.50, 1.0, .75, .25, .55), 'B': (.42, .75, .55, 1., .75), 'C': (.72, 1.5, .70, .35, .50)}
def phep(k):
    """Bật kiếm lửa kiểu dark fantasy: cú dập trầm mềm, lửa củi, lửa hát trầm, hợp xướng mờ, vang dài. Bén 0,1 s, cháy dọc lưỡi 2,2 s, đuôi vang tới 4,2 s."""
    r = rg('lua4_phep'+k); n = giay(4.2); t = np.arange(n)/SR; dap, ruc, hat_, xuong, am_vang = PHEP[k]; c = lambda x: x/np.abs(x).max()
    chay_ = np.interp(t, [0, .06, .16, .6, 1.9, 2.3, 3.0], [0, .5, 1., .8, .9, .55, 0])
    x = cui(k); cu = np.zeros(n); cu[:x.size] = c(x)
    g = .10; q = np.maximum(t-g, 0)
    y0 = dap*(.75*uych(n, g, 98, 34, .34, r)+.30*c(loc(r.standard_normal(n), 70, 420))*np.where(t < g, np.exp(-((t-g)/.03)**2), np.exp(-q/.16)))
    lua = phang(lat(doc('fire_staff/LEGIT_FIR_Fire_Staff 25-Audio.wav'), n, r)); D = 73.4
    h = ngan(lua, [(D*2, 1), (D*3, .9), (D*4, .6), (D*4*1.0595, .25)], 20); y2 = hat_*.55*c(h)*chay_
    y3 = xuong*.42*c(hop_xuong(r, n, [D, D*1.5, D*2, D*2*1.0595 if k == 'B' else D*3], [(300, 90, 1), (620, 130, .28)]))*np.interp(t, [0, .5, 1.5, 2.3, 3.4], [0, .5, 1., .8, 0])
    kho = y0+.62*ruc*cu+y2+y3; uot = vang(.35*y0+.45*cu*ruc+y2+1.1*y3, r, 2.6 if k != 'C' else 1.9, 3000)
    y = loc(kho/kho.std()+am_vang*uot/uot.std()*.8, 32, 6500, 2); return np.tanh(.9*y/np.percentile(np.abs(y), 99.8))*np.interp(t, [0, 3.2, 4.2], [1, .8, 0])
if __name__ == '__main__':
    os.makedirs(O+'/thu', exist_ok=True)
    for ten, f in [('Bat_'+k, lambda k=k: bat(k)) for k in 'ABC']+[('Chay', chay)]+[('Cui_'+k, lambda k=k: cui(k)) for k in 'ABC']+[('Phep_'+k, lambda k=k: phep(k)) for k in 'ABC']+[('Vu%d_%s' % (d, k), lambda d=d, k=k: vu(d, k)) for k in 'ABC' for d in (1, 2, 3, 4)]:
        y = hoan_thien(f(), False, -3.); q = np.clip(np.round(y.T*32767), -32767, 32767).astype('<i2')
        with wave.open('%s/thu/%s.wav' % (O, ten), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(q.tobytes())
        x = y[0]; P = np.abs(np.fft.rfft(x))**2; F = np.fft.rfftfreq(x.size, 1/SR); e = np.sqrt(np.convolve(x**2, np.ones(1920)/1920, 'same')); b = e[::x.size//40][:40]/e.max()
        print('%-7s %.2fs K100 %5.1f dinh bao %.3f tam %4.0f >2,5k %4.1f%% %s' % (ten, x.size/SR, to100(y), e.argmax()/SR, (P*F).sum()/P.sum(), 100*P[F > 2500].sum()/P.sum(), ''.join(' .:-=+*#%@'[int(v*9)] for v in b)))
