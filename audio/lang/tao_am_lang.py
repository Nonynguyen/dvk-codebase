# -*- coding: utf-8 -*-
"""Tiếng của làng, tự tổng hợp bằng numpy/scipy trên bộ hàm của audio/_nguon/tao_am.py. Không dùng mẫu thu.
python tao_am_lang.py [chữ có trong tên...]   ghi *.wav cạnh tệp này
python tao_am_lang.py kiem                    đo bằng hàm của audio/_nguon/kiem_am.py, ghi am_lang.json và ảnh dạng sóng ở kit/reports/LANG/L10"""
import os, sys, json, hashlib, itertools
D = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); GOC = os.path.dirname(D); sys.path.insert(0, GOC+'/_nguon'); sys.dont_write_bytecode = True
import numpy as np, tao_am as T
from tao_am import SR, H, giay, loc, cham, to_mau, dai, mode, no, uych, hat, bot, chum_xich, mat_xich, giap_theo_buoc, chuong, tam
def rg(t): return T.rg('lang_'+t)
def giong(f, a, to, r, so=26):
    """Giọng cộng hài: f cao độ theo mẫu, a biên độ, to = [(tần số, rộng quãng tám, mức)] các dải cộng hưởng."""
    ph = 2*np.pi*np.cumsum(f)/SR; y = np.zeros(f.size)
    for k in range(1, so+1): q = np.maximum(k*f, 20); g = sum(m*np.exp(-.5*(np.log2(q/c)/w)**2) for c, w, m in to)*(q < 15000); y += g*np.sin(k*ph+r.uniform(0, .7))
    return y*a
def qua_keu(k):
    r = rg('qua_%d' % k); so = [1, 2, 3, 2, 1, 3][k-1]; dl = r.uniform(.27, .38); n = giay(.05+so*(dl+.20)+.25); y = np.zeros(n); f0 = r.uniform(400, 500); t0 = .004
    for i in range(so):
        L = giay(dl*r.uniform(.9, 1.1)); u = np.arange(L)/L; t = np.arange(L)/SR; f = f0*(.86+.20*np.sin(np.pi*np.minimum(u*1.25, 1))**.7-.16*np.maximum(u-.6, 0))*(1+.022*loc(r.standard_normal(L), 30, 160)/.08*.2); a = np.minimum(u/.05, 1)*np.minimum((1-u)/.28, 1)**1.2
        g = giong(f, a, [(1150*r.uniform(.94, 1.06), .30, 1), (1850, .25, .8), (3300, .35, .42), (560, .4, .22)], r); g *= 1+.55*np.sin(np.pi*np.cumsum(f)/SR+.6)+.30*loc(r.standard_normal(L), 40, 130)/.09*.4      # rung nửa cao độ: tiếng khàn
        x = loc(r.standard_normal(L), 900, 4200); g = np.tanh(g*.8/np.abs(g).max()*2.2)+x/x.std()*.13*a; i0 = giay(t0); y[i0:i0+L] += g*[1, .88, .8][i]; t0 += dl+r.uniform(.10, .19); f0 *= r.uniform(.95, 1.01)
    return ngoai_troi(y, r)
def ngoai_troi(y, r, uot=.16): L = giay(.32); h = r.standard_normal(L)*np.exp(-np.arange(L)/SR/.07); h[:giay(.018)] = 0; h = loc(h, 200, 3200); h /= np.sqrt((h**2).sum()); return y+uot*np.convolve(y, h)[:y.size]
def mong(k):
    r = rg('mong_%d' % k); so = [1, 4, 2, 6][k-1]; n = giay(.6+so*.34+.35); y = np.zeros(n); t0 = .004; f0 = r.uniform(820, 960)
    for i in range(so):
        dl = r.uniform(.55, .7) if i == 0 else r.uniform(.17, .25); L = giay(dl); u = np.arange(L)/L; f = f0*(.80+.62*np.sin(np.pi*np.minimum(u*1.05, 1))**.8*(1 if i == 0 else .8)-.10*u); f *= 1+.012*np.sin(2*np.pi*r.uniform(24, 34)*np.arange(L)/SR); a = np.minimum(u/.08, 1)*np.minimum((1-u)/.30, 1)
        g = giong(f, a, [(2700, .42, 1), (1250, .35, .65), (4900, .35, .28)], r, 14); x = loc(r.standard_normal(L), 1800, 6000); i0 = giay(t0); L = min(L, n-i0); y[i0:i0+L] += (np.tanh(1.3*g/np.abs(g).max())+x/x.std()*.05*a)[:L]*(.95**i); t0 += dl+r.uniform(.05, .10)
    return ngoai_troi(y, r, .14)
def vo_canh(k):
    r = rg('vo_%d' % k); so = r.integers(5, 8); n = giay(.25+so*.19); y = np.zeros(n); t = np.arange(n//H+3)*H/SR; t0 = .03; e = np.zeros(t.size); q = np.zeros(t.size)
    for i in range(so): a = .86**i; e += a*np.where(t < t0, np.exp(-((t-t0)/.018)**2), np.exp(-np.maximum(t-t0, 0)/.042)); q += a*.45*chuong(t, t0+.085, .022); y += uych(n, t0, 150, 70, .022, r, .30*a); t0 += r.uniform(.135, .165)+.006*i
    return y+to_mau(r.standard_normal(n), dai([430.], .95)*e[None]+.45*dai([1700.], .8)*e[None]**1.3+.30*dai([3400.], .7)*q[None], False)*1.3+hat(n, r, .01, n/SR*.8, 60, 1500, 6500, .10, .003)
def chit(k):
    r = rg('chuot_%d' % k); so = [2, 4, 3, 5][k-1]; n = giay(.10+so*.12); y = np.zeros(n); t0 = .004
    for i in range(so):
        L = giay(r.uniform(.035, .085)); u = np.arange(L)/L; f = r.uniform(2900, 4300)*(1+r.uniform(.12, .32)*np.sin(np.pi*u)-.12*u)*(1+.012*np.sin(2*np.pi*95*np.arange(L)/SR)); p = 2*np.pi*np.cumsum(f)/SR; a = np.sin(np.pi*u)**.6*r.uniform(.6, 1); i0 = giay(t0); y[i0:i0+L] += a*(np.sin(p)+.32*np.sin(2*p)+.12*np.sin(3*p)+.10*loc(r.standard_normal(L), 3000, 9000)); t0 += L/SR+r.uniform(.015, .06)
    return y
def bien_hieu(k):
    """Xích và móc sắt cọt kẹt: dính rồi trượt, nhịp dày dần rồi thưa."""
    r = rg('bien_%d' % k); T_ = r.uniform(1.3, 1.9); n = giay(T_); y = np.zeros(n); cq = r.uniform(520, 900)*np.array([1, 1.63, 2.41, 3.7, 5.2])*r.normal(1, .02, 5)
    for t0, dl, a, hs in ((.01, r.uniform(.45, .65), 1, 1), (r.uniform(.75, .95), r.uniform(.30, .45), .7, 1.22)):
        t = t0; w = np.zeros(n)
        while t < t0+dl: u = (t-t0)/dl; i = giay(t); w[min(i, n-1)] += a*np.sin(np.pi*min(u*.96+.04, 1))**.7*r.uniform(.6, 1); t += 1/(r.uniform(.93, 1.07)*(46+105*np.sin(np.pi*u)))
        L = giay(.06); h = mode(L, 0, cq*hs, np.array([.013, .010, .008, .005, .003]), [.8, 1, .8, .45, .25], r, 5e-5); y += np.convolve(w, h)[:n]
    y /= np.abs(y).max(); return ngoai_troi(y*.8+chum_xich(n, r, .05, .30, 16, .16)+mat_xich(n, r.uniform(.6, .8), r, .22, 1900), r, .12)
def buoc_go(k):
    r = rg('go_%d' % k); n = giay(.50); g, m = .002, .002+r.uniform(.055, .095); p = r.uniform(.90, 1.12); am = r.uniform(.5, .75); y = np.zeros(n); q = np.array([1, 1.71, 2.55, 3.9, 5.6])*r.normal(1, .03, 5)
    for t0, a in ((g, 1.), (m, .6*am)): y += .95*a*mode(n, t0, 128*p*q, np.array([.050, .034, .022, .013, .008]), [1, .75, .5, .32, .18], r, 6e-4)+uych(n, t0, 190*p, 92*p, .024, r, .55*a)+no(n, t0, .0006, .007, 500, 5200, r, .70*a)
    if k % 2: t = m+.05; w = np.zeros(n); [w.__setitem__(giay(t+i*r.uniform(.010, .013)), r.uniform(.3, 1)*np.sin(np.pi*(i+1)/11)) for i in range(10)]; h = mode(giay(.05), 0, np.array([410, 760, 1300])*p, [.012, .008, .005], [1, .7, .4], r, 2e-4); y += .11*np.convolve(w, h)[:n]      # ván cọt kẹt
    return y+hat(n, r, g+.02, .18, 14, 900, 5000, .12, .003)+giap_theo_buoc(n, r, g, .60)
def buoc_lat(k):
    """Đá lát phố, có bùn mỏng ở kẽ: đanh như đá, ít sỏi, có tiếng ướt nhẹ."""
    r = rg('lat_%d' % k); n = giay(.44); g, m = .002, .002+r.uniform(.055, .090); p = r.uniform(.9, 1.12); am = r.uniform(.45, .7)
    y = uych(n, g, 215*p, 96*p, .019, r, .72)+no(n, g, .0005, .006, 700, 6500, r, 1.25)+tam(n, g, 620*p, .012, r, 7, 1.4e-4, .34)+no(n, m, .0006, .009, 700, 5500, r, .8*am)+uych(n, m, 190*p, 110*p, .017, r, .4*am)
    t = np.arange(n//H+3)*H/SR; y += to_mau(r.standard_normal(n), dai(900*p*2**(np.clip((t-m-.03)/.12, 0, 1)*1.1), .5)*(chuong(t, m+.075, .026)*.40)[None], False)*1.3+hat(n, r, g+.01, m+.12, r.integers(12, 22), 1500, 7000, .24, .0028)
    return y+giap_theo_buoc(n, r, g, .80)
def song_cau():
    """Nước vỗ quanh cọc gỗ: sóng nhỏ, ọc ạch dưới sàn, thỉnh thoảng cọc kẽo kẹt."""
    T_ = 32.; n = giay(T_); K = n//H; r = rg('song_cau'); t = np.arange(K)*H/SR; chung = r.standard_normal(n); y = np.zeros((2, n)); so = 15; luc = np.cumsum(r.uniform(1.4, 2.9, so)); luc = luc/luc[-1]*T_; suc = r.uniform(.4, 1, so); pan = r.uniform(-.7, .7, so); nen = 1+.2*cham(r, K, .05, .4, H)
    for c in (0, 1):
        G = (.20*dai([120.], 1.)+.16*dai([480.], 1.1)+.040*dai([2100.], 1.2))*nen[None]; b_ = 1+.35*cham(r, K, 6, 26, H).clip(-2, 2)
        for tw, s, p in zip(luc, suc, pan): d = T.vong_quanh(t, tw, T_); q = np.maximum(d, 0); g = s*np.sqrt(.5*(1+(p if c else -p)))*1.41; G = G+.55*g*dai(520*2**(-.8*np.minimum(q, 1.5)), 1.)*np.where(d < 0, np.exp(-(d/.10)**2), np.exp(-q/.32))+.17*g*dai([3300.], .9)*(np.where(d < 0, 0, (1-np.exp(-q/.10))*np.exp(-q/.7))*b_)[None]
        y[c] = to_mau(.55*chung+.83*r.standard_normal(n), G, True)
    m = y.std()
    for tw, s, p in zip(luc, suc, pan):
        for _ in range(r.integers(4, 10)): L = giay(.16); q = bot(L, r, .002, r.uniform(210, 720), m*1.7*s*r.uniform(.3, 1))*np.clip((L-np.arange(L))/giay(.02), 0, 1); w = np.clip(p+r.normal(0, .3), -.9, .9); T.rac(y, giay((tw+r.uniform(.05, .7)) % T_), q, np.sqrt(.5*(1-w)), np.sqrt(.5*(1+w)))
    for tk in (5.3, 13.9, 24.2):
        L = giay(.8); w = np.zeros(L); t_ = .02
        while t_ < .55: w[giay(t_)] = np.sin(np.pi*t_/.57)*r.uniform(.5, 1); t_ += 1/r.uniform(28, 52)
        q = np.convolve(w, mode(giay(.08), 0, np.array([190, 340, 610, 980])*r.uniform(.9, 1.1), [.022, .016, .010, .006], [1, .8, .5, .3], r, 5e-4))[:L]; q *= np.clip((L-np.arange(L))/giay(.03), 0, 1); T.rac(y, giay(tk), q/np.abs(q).max()*m*1.5, .8, .5)
    return y
def gio_nha():
    """Gió lùa nhà trống: khe cửa hú trầm, xà gỗ rung khẽ."""
    T_ = 36.; n = giay(T_); K = n//H; r = rg('gio_nha'); g0 = np.tanh((.8*cham(r, K, .03, .16, H)+.4*cham(r, K, .16, .7, H))*.8)/.8; chung = r.standard_normal(n); y = np.zeros((2, n))
    for c in (0, 1):
        g = np.roll(g0, 6*c)+.12*cham(r, K, .4, 2, H); muc = 10**(6.5*g/20); hu = np.maximum(muc-.75, 0)
        G = dai(230*2**(.35*g), .75)*muc+.55*dai([95.], .7)*muc**.6+.55*dai(415*2**(.26*g), .055)*hu+.32*dai(655*2**(.20*np.roll(g, 9)), .05)*hu**1.2+.05*dai([1900.], .9)*muc**1.4; y[c] = to_mau(.4*chung+.92*r.standard_normal(n), G, True)
    return y
def bien_lap():
    """Một kênh, 26 giây: năm lần cọt kẹt cách nhau không đều, giữa là lặng, để đặt thẳng bằng AmbientSound."""
    n = giay(26.); y = np.zeros(n); r = rg('bien_lap')
    for t0, k, a in ((1.1, 1, 1), (5.9, 3, .6), (11.4, 2, .85), (14.2, 4, .45), (21.3, 1, .7)): q = T.hoan_thien(bien_hieu(k), False, -3.)[0]; i = giay(t0); y[i:i+q.size] += a*q
    return y+loc(r.standard_normal(n), 60, 400)*.0006
def ds():
    L = lambda ten, nhom, so, f, mt: [('SFX_Lang_%s_%02d' % (ten, k), nhom, False, (lambda k=k: f(k)), mt) for k in range(1, so+1)]
    return L('Qua_Keu', 'qua_keu', 6, qua_keu, 'Quạ kêu')+L('Qua_VoCanh', 'vo_canh', 3, vo_canh, 'Chim vỗ cánh bay lên')+L('MongBien', 'mong_bien', 4, mong, 'Mòng biển kêu')+L('Chuot', 'chuot', 4, chit, 'Chuột chít')+L('BienHieu', 'bien_hieu', 4, bien_hieu, 'Xích biển hiệu cọt kẹt')+L('Buoc_Go', 'buoc_go', 5, buoc_go, 'Bước chân trên sàn gỗ')+L('Buoc_Lat', 'buoc_lat', 5, buoc_lat, 'Bước chân trên đá lát')+[('AMB_Lang_CauTau_Loop', 'nen_cau_tau', True, song_cau, 'Sóng vỗ cọc cầu tàu'), ('AMB_Lang_GioNha_Loop', 'nen_gio_nha', True, gio_nha, 'Gió lùa nhà trống'), ('AMB_Lang_BienHieu_Loop', 'bien_hieu_lap', True, bien_lap, 'Biển hiệu cọt kẹt, bản lặp')]
# Độ to muốn có trong game, cùng thước với DICH trong kiem_am.py; so với bước đá -23, vút kiếm -20, nền gió -31
DICH = dict(qua_keu=-24, vo_canh=-27, mong_bien=-26, chuot=-32, bien_hieu=-30, buoc_go=-23, buoc_lat=-23, nen_cau_tau=-28, nen_gio_nha=-33, bien_hieu_lap=-36)
KHOANG = dict(qua_keu=(900, 2600), vo_canh=(200, 2000), mong_bien=(1200, 4000), chuot=(2800, 7000), bien_hieu=(700, 4500), buoc_go=(120, 1500), buoc_lat=(300, 3500), nen_cau_tau=(150, 2500), nen_gio_nha=(100, 900), bien_hieu_lap=(700, 4500))
def kiem():
    import kiem_am as Q; from PIL import Image, ImageDraw, ImageFont
    X, A, loi, bt = {}, [], [], {}; BC = os.path.dirname(GOC)+'/kit/reports/LANG/L10'; os.makedirs(BC, exist_ok=True)
    for ten, nhom, lap, _, mt in ds():
        x, tt = Q.doc('lang/'+ten); X[ten] = x; m = dict(ten=ten, tep='lang/%s.wav' % ten, nhom=nhom, mo_ta=mt, lap=lap, kenh=tt[2], hz=tt[0], bit=tt[1], thoi_luong_s=round(x.shape[1]/SR, 4), dinh_that_dbtp=round(Q.db(T.dinh_that(x)), 2), lufs=round(Q.lufs(x), 2) if lap else None, do_to_100ms=round(Q.to100(x), 2), dc=float('%.2e' % np.abs(x.mean(1)).max()), pho=Q.pho(x))
        g = 10**((DICH[nhom]-(m['lufs'] if lap else m['do_to_100ms']))/20)*Q.BU['nen' if lap else 'dong']; m['am_luong_goi_y'] = round(float(min(g, 2.5)), 3); m['nguon'] = 'tự tổng hợp'; m['nguon_chi_tiet'] = 'audio/lang/tao_am_lang.py, numpy và scipy; không dùng bản thu hay âm tải về'; m['sha256'] = hashlib.sha256(open('%s/%s.wav' % (D, ten), 'rb').read()).hexdigest()
        if tt != (48000, 16, 2 if lap and nhom != 'bien_hieu_lap' else 1): loi.append(ten+': định dạng')
        if m['dinh_that_dbtp'] > -1: loi.append(ten+': đỉnh')
        if m['dc'] > 3e-4: loi.append(ten+': DC')
        if g > 2.5: loi.append(ten+': cần âm lượng %.2f' % g)
        if not KHOANG[nhom][0] <= m['pho']['trong_tam_hz'] <= KHOANG[nhom][1]: loi.append('%s: trọng tâm phổ %d ngoài %s' % (ten, m['pho']['trong_tam_hz'], KHOANG[nhom]))
        if lap: m['mep_noi'] = M = Q.mep(x); M['bach_phan_vi'] > 99.5 and loi.append('%s: mép nối %s' % (ten, M))
        A.append(m); print('%-26s %5.2fs lufs %s to100 %6.1f vol %.3f tâm %5d' % (ten, m['thoi_luong_s'], m['lufs'], m['do_to_100ms'], m['am_luong_goi_y'], m['pho']['trong_tam_hz']))
    for nhom in dict.fromkeys(m['nhom'] for m in A):
        t = [m['ten'] for m in A if m['nhom'] == nhom]; dai_ = min(X[a].shape[1] for a in t)
        if len(t) > 1: k = [Q.khac(X[a][:, :min(X[a].shape[1], SR)], X[b][:, :min(X[b].shape[1], SR)]) for a, b in itertools.combinations(t, 2)]; bt[nhom] = dict(tuong_quan=round(max(q[0] for q in k), 3), chenh_db=round(min(q[1] for q in k), 2)); (bt[nhom]['tuong_quan'] > .85 or bt[nhom]['chenh_db'] < 2) and loi.append('biến thể quá giống: '+nhom)
    json.dump(dict(_doc='Cùng cấu trúc với audio/audio.json. tep tính từ thư mục audio. Chưa ai nghe và chốt.', am=A, bien_the=bt, do_to_muc_tieu=DICH, loi=loi), open(D+'/am_lang.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(bt); print('LOI', loi)
    chu = lambda s, d=False: ImageFont.truetype('C:/Windows/Fonts/%s.ttf' % ('segoeuib' if d else 'segoeui'), s); M = Q.bang_mau()
    for nhom in dict.fromkeys(m['nhom'] for m in A):      # mỗi loại tiếng một ảnh: dạng sóng trên, phổ dưới
        ms = [m for m in A if m['nhom'] == nhom]; W, h = 1400, 190; im = Image.new('RGB', (W, 70+h*len(ms)), (247, 248, 246)); d = ImageDraw.Draw(im); d.text((30, 16), ms[0]['mo_ta'], fill=(28, 34, 38), font=chu(28, True)); dm = max(m['thoi_luong_s'] for m in ms)
        for i, m in enumerate(ms):
            y = 70+h*i; x = X[m['ten']]; w = max(int((W-60)*m['thoi_luong_s']/dm), 2); s = x[0]/np.abs(x[0]).max(); ix = np.linspace(0, s.size, w+1).astype(int); d.text((30, y), '%s   %.2f giây' % (m['ten'], m['thoi_luong_s']), fill=(105, 115, 120), font=chu(16))
            for c in range(w): z = s[ix[c]:max(ix[c+1], ix[c]+1)]; d.line((30+c, y+58-z.max()*32, 30+c, y+58-z.min()*32+1), fill=(38, 100, 118))
            P = Q.anh_pho(x, w, 80); im.paste(Image.fromarray(M[(np.clip((P-P.max()+60)/60, 0, 1)*255).astype(int)]), (30, y+96))
        im.save(BC+'/song_%s.png' % nhom)
    return bool(loi)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if 'kiem' in sys.argv: sys.exit(kiem())
    T.RA = D
    for ten, nhom, lap, f, _ in ds():
        if len(sys.argv) > 1 and not any(c in ten for c in sys.argv[1:]): continue
        y = T.hoan_thien(f(), lap, -4. if lap else -3.); T.ghi(ten, y, lap); print(ten, y.shape, flush=True)
