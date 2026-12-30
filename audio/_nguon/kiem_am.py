# -*- coding: utf-8 -*-
"""Đo mọi WAV trong audio, ghi audio.json, kit/reports/A22/01/kiem_so.json và ảnh phổ. Đọc lại từ tệp WAV, không dùng số liệu lúc tổng hợp."""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '4'
import sys, json, wave, hashlib, itertools, csv
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding='utf-8')
import numpy as np
from scipy.signal import lfilter, stft, fftconvolve
from scipy.linalg import solve_toeplitz
from PIL import Image, ImageDraw, ImageFont
import tao_am as T
RA = T.RA; GOC = os.path.dirname(RA); BC = GOC+'/kit/reports/A22/02'; os.makedirs(BC, exist_ok=True); SR = 48000; db = lambda x: 20*np.log10(max(float(x), 1e-9))

def doc(ten):
    with wave.open('%s/%s.wav' % (RA, ten)) as f: tt = (f.getframerate(), f.getsampwidth()*8, f.getnchannels()); x = np.frombuffer(f.readframes(f.getnframes()), '<i2').reshape(-1, tt[2]).T/32768
    return x, tt
def K(x):
    """Bộ lọc K theo ITU-R BS.1770, hệ số cho 48 kHz."""
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y)
def khoi(x, cua, buoc): c = np.cumsum(np.concatenate([[0], (K(x)**2).sum(0)])); i = np.arange(0, max(c.size-1-cua, 0)+1, buoc); return (c[np.minimum(i+cua, c.size-1)]-c[i])/cua
def lufs(x):
    p = khoi(x, int(.4*SR), int(.1*SR)); L = -.691+10*np.log10(p+1e-12); p = p[L > -70]; g = -.691+10*np.log10(p.mean())-10; return float(-.691+10*np.log10(p[(-.691+10*np.log10(p)) > g].mean()))
def to100(x): return float(-.691+10*np.log10(khoi(np.pad(x, ((0, 0), (0, 4800))), 4800, 240).max()+1e-12))      # độ to K cao nhất trong cửa sổ 100 ms: thước đo cho tiếng ngắn
def pho(x):
    X = (np.abs(np.fft.rfft(x, axis=1))**2).sum(0); f = np.fft.rfftfreq(x.shape[1], 1/SR); s = X.sum(); c = np.cumsum(X)/s
    return dict(trong_tam_hz=round(float((f*X).sum()/s)), moc_85_hz=round(float(f[np.searchsorted(c, .85)])), pct_duoi_250=round(100*float(X[f < 250].sum()/s), 1), pct_250_2000=round(100*float(X[(f >= 250) & (f < 2000)].sum()/s), 1), pct_2000_8000=round(100*float(X[(f >= 2000) & (f < 8000)].sum()/s), 1), pct_tren_8000=round(100*float(X[f >= 8000].sum()/s), 1))
def mep(x, n_cat=0):
    """Mép nối bằng dự báo tuyến tính: AR(48) học trên thân tệp, đo sai số dự báo ở 48 mẫu ngay sau chỗ nối, chia cho cỡ sai số quanh đó (100 ms).
    Tiếng click là chỗ sóng gãy khỏi quy luật của chính nó nên sai số vọt lên. Trả (tỉ số lớn nhất, bách phân vị so với 3000 chỗ ngẫu nhiên trong thân tệp).
    n_cat>0: đối chứng, cắt lệch vòng ở n_cat chỗ rồi đo cùng cách."""
    P = 48; r = np.random.default_rng(7); kq = []
    for c in x:
        a = np.fft.irfft(np.abs(np.fft.rfft(c))**2)[:P+1]; h = solve_toeplitz(a[:P]*np.r_[1+1e-9, np.ones(P-1)], a[1:P+1]); fir = np.r_[1, -h]
        def ti(u, i): e = np.abs(np.convolve(u, fir, 'valid')); k = i-P; return e[k:k+P].max()/np.sqrt((np.r_[e[k-2400:k], e[k+P:k+P+2400]]**2).mean())
        n = c.size; than = np.sort([ti(c[i-3000:i+3000], 3000) for i in r.integers(3000, n-3000, 3000)])
        if n_cat: kq.append([ti(np.r_[c[j-3000:j], c[i:i+3000]], 3000) for i, j in zip(r.integers(3000, n//3, n_cat), r.integers(n//2, n-3000, n_cat))])
        else: v = ti(np.r_[c[-3000:], c[:3000]], 3000); kq.append([v, 100*float((than < v).mean()), np.percentile(than, 99.5)])
    kq = np.array(kq)
    if n_cat: return kq.max(0)
    q = 2400; e = lambda u: 10*np.log10((u**2).mean()); return dict(sai_so_du_bao=round(float(kq[:, 0].max()), 2), bach_phan_vi=round(float(kq[:, 1].max()), 2), nguong_p99_5=round(float(kq[:, 2].min()), 2), chenh_rms50_db=round(float(max(abs(e(c[:q])-e(c[-q:])) for c in x)), 2))
def anh_pho(x, cot, hang, tmax=None):
    m = x.mean(0) if x.ndim > 1 else x; w = 2048 if m.size > SR*3 else 512; ho = max(1, min(w//4, m.size//cot)); f, t, Z = stft(m, SR, nperseg=w, noverlap=w-ho, nfft=4096); P = np.abs(Z)**2
    fy = np.geomspace(16000, 50, hang); iy = np.clip(np.searchsorted(f, fy), 1, f.size-1); L = 10*np.log10(P[iy]*fy[:, None]+1e-14); ix = np.minimum((np.arange(cot)*P.shape[1]/cot).astype(int), P.shape[1]-1); return L[:, ix]
def khac(a, b):
    """(tương quan chéo lớn nhất, chênh phổ-thời gian trung bình dB) sau khi cân mức."""
    a, b = a[0], b[0]; r = float(np.abs(fftconvolve(a, b[::-1])).max()/np.sqrt((a**2).sum()*(b**2).sum())); A, B = [], []
    for x, o in ((a, A), (b, B)): _, _, Z = stft(np.pad(x/x.std(), (0, SR-x.size)), SR, nperseg=1024, noverlap=768); P = np.abs(Z)**2; e = np.geomspace(100, 16000, 19); f = np.fft.rfftfreq(1024, 1/SR); o.append(10*np.log10(np.stack([P[(f >= u) & (f < v)].mean(0) if ((f >= u) & (f < v)).any() else P[np.searchsorted(f, u)] for u, v in zip(e[:-1], e[1:])])+1e-7))
    A, B = A[0], B[0]; ok = np.maximum(A, B) > max(A.max(), B.max())-45; return r, float(np.abs(np.maximum(A, A.max()-60)-np.maximum(B, B.max()-60))[ok].mean())

# Độ to muốn có trong game (thước: LUFS cho nền, to100 cho tiếng ngắn). Chọn trên giấy, phải nghe rồi chỉnh.
DICH = dict(nen_song=-27, nen_gio=-31, nen_la=-32, nen_giot=-35, buoc_dat=-25, buoc_da=-23, buoc_co=-27, giap_xich=-30, vay=-35, kiem_vut_nhe=-20, kiem_vut_manh=-16.5, kiem_chong=-21, kiem_nhac=-25, nhay_len=-23, cham_dat=-18)
# Game làm nhỏ hơn mức đặt: đo trong am_tong.wav (do_nen.py, do_muc.py) thấy nền -3,1 dB, tiếng có vị trí -6,4 dB. Bù lại ở đây.
BU = dict(nen=10**(3.1/20), dong=10**(6.4/20))
# Khoảng trọng tâm phổ hợp lý, đặt trước khi đo theo tính chất vật lý của từng loại
KHOANG = dict(nen_song=(150, 2500), nen_gio=(100, 1200), nen_la=(2000, 6500), nen_giot=(700, 4500), buoc_dat=(80, 900), buoc_da=(700, 4500), buoc_co=(500, 4500), giap_xich=(1800, 7000), vay=(1000, 5000), kiem_vut_nhe=(700, 3500), kiem_vut_manh=(300, 2000), kiem_chong=(200, 3000), kiem_nhac=(700, 4500), nhay_len=(100, 2500), cham_dat=(80, 2000))

def chinh():
    ds = T.ds(); X = {}; muc = []; loi = []; doi = {}
    for ten, nhom, lap, _, mt in ds:
        x, tt = doc(ten); X[ten] = x; n = x.shape[1]; m = dict(ten=ten, tep=ten+'.wav', nhom=nhom, mo_ta=mt, lap=lap, kenh=tt[2], hz=tt[0], bit=tt[1], thoi_luong_s=round(n/SR, 4), dinh_dbfs=round(db(np.abs(x).max()), 2), dinh_that_dbtp=round(db(T.dinh_that(x)), 2), rms_dbfs=round(db(np.sqrt((x**2).mean())), 2))
        m['lufs'] = round(lufs(x), 2) if lap else None; m['do_to_100ms'] = round(to100(x), 2); m['dc'] = float('%.2e' % np.abs(x.mean(1)).max()); m['pho'] = pho(x)
        g = 10**((DICH[nhom]-(m['lufs'] if lap else m['do_to_100ms']))/20); g *= BU['nen' if lap else 'dong']; m['am_luong_goi_y'] = round(float(min(g, 2.5)), 3)
        if g > 2.5: loi.append("%s: cần âm lượng %.2f > 2,5" % (ten, g))
        e = np.sqrt(np.convolve((x[0]**2), np.ones(96)/96, 'same'))
        m['dinh_nang_luong_s'] = None if lap else round(float(e.argmax()/SR), 3); m['bat_dau_nghe_s'] = None if lap else round(float(np.argmax(np.abs(x[0]) > .05*np.abs(x[0]).max())/SR), 4)
        m['nguon'] = 'tự tổng hợp'; m['nguon_chi_tiet'] = 'audio/_nguon/tao_am.py, numpy và scipy; không dùng bản thu hay âm tải về'; m['quyen'] = 'thuộc dự án'; m['sha256'] = hashlib.sha256(open('%s/%s.wav' % (RA, ten), 'rb').read()).hexdigest()
        if tt != (48000, 16, 2 if lap else 1): loi.append(ten+': sai định dạng')
        if m['dinh_that_dbtp'] > -1 or m['dinh_dbfs'] > -1: loi.append(ten+': đỉnh quá -1')
        if m['dc'] > 3e-4: loi.append(ten+': DC %.1e' % m['dc'])
        if not KHOANG[nhom][0] <= m['pho']['trong_tam_hz'] <= KHOANG[nhom][1]: loi.append('%s: trọng tâm phổ %d ngoài %s' % (ten, m['pho']['trong_tam_hz'], KHOANG[nhom]))
        if lap:
            m['mep_noi'] = M = mep(x); q = mep(x, 100); nguong = M['nguong_p99_5']; doi[ten] = dict(so_cho_cat=100, trung_vi=round(float(np.median(q)), 2), so_bi_phat_hien=int((q > nguong).sum())); r = 20*np.log10(np.sqrt((x[:, :n-n % 144000]**2).sum(0).reshape(-1, 144000).mean(1)));  m['bien_thien_3s_db'] = round(float(np.ptp(r)), 1); m['tuong_quan_trai_phai'] = round(float(np.corrcoef(x)[0, 1]), 3)
            if M['bach_phan_vi'] > 99.5: loi.append('%s: nghi click ở mép nối %s' % (ten, M))
        else:
            if max(abs(x[0, 0]), abs(x[0, -1])) > 1e-4: loi.append(ten+': đầu hoặc cuối không về 0')
            if nhom.startswith('buoc') and m['bat_dau_nghe_s'] > .01: loi.append(ten+': tiếng vào trễ')
        muc.append(m)
    bt = {}
    for nhom in dict.fromkeys(m['nhom'] for m in muc):
        t = [m['ten'] for m in muc if m['nhom'] == nhom]
        if len(t) < 2: continue
        k = [khac(X[a], X[b]) for a, b in itertools.combinations(t, 2)]; bt[nhom] = dict(so=len(t), tuong_quan_cao_nhat=round(max(q[0] for q in k), 3), chenh_pho_db_nho_nhat=round(min(q[1] for q in k), 2), chenh_pho_db_lon_nhat=round(max(q[1] for q in k), 2))
        if bt[nhom]['tuong_quan_cao_nhat'] > .85 or bt[nhom]['chenh_pho_db_nho_nhat'] < 2: loi.append('biến thể quá giống: '+nhom)
    tb = lambda nh: np.mean([m['pho']['trong_tam_hz'] for m in muc if m['nhom'] == nh]); ss = {'trọng tâm đất < cỏ': tb('buoc_dat') < tb('buoc_co'), 'trọng tâm đất < đá': tb('buoc_dat') < tb('buoc_da'), 'vút mạnh trầm hơn vút nhẹ': tb('kiem_vut_manh') < tb('kiem_vut_nhe'), 'gió trầm hơn lá': tb('nen_gio') < tb('nen_la')}
    loi += ['sai thứ tự: '+k for k, v in ss.items() if not v]
    J = dict(_doc='Âm của demo Đảo Vọng Kiếm. am_luong_goi_y là hệ số tuyến tính, b7_am_thanh.py ghi vào SoundWave.Volume. Chất lượng nghe CHƯA được kiểm bằng tai.', dinh_dang='WAV 48 kHz 16 bit', nguon_chung='tự tổng hợp', do_to_muc_tieu=dict(_doc='LUFS cho nền; K-weighted cao nhất trong 100 ms cho tiếng ngắn', **DICH), am=muc)
    cu = '%s/audio.json' % RA
    if os.path.exists(cu):
        c = json.load(open(cu, encoding='utf-8'));  J.update({k: c[k] for k in ('vung',) if k in c})
    json.dump(J, open(cu, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(dict(so_tep=len(muc), loi=loi, bien_the=bt, thu_tu=ss and {k: bool(v) for k, v in ss.items()}, mep_noi={m['ten']: m['mep_noi'] for m in muc if m['lap']}, doi_chung_cat_lech=doi, khoang_trong_tam=KHOANG, chua_kiem='Chưa ai nghe; chưa nhập UE.'), open(BC+'/kiem_so.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(RA+'/audio_sources.csv', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(['tep', 'tai_nguyen_ue', 'nhom', 'mo_ta', 'nguon', 'cong_cu', 'dieu_kien_phan_phoi', 'mau_thu_ben_ngoai', 'sha256'])
        for m in muc: w.writerow([m['tep'], '/Game/DVK/V2/Audio/'+m['ten'], m['nhom'], m['mo_ta'], m['nguon'], 'audio/_nguon/tao_am.py (Python, numpy, scipy)', 'thuộc dự án, phân phối cùng demo được', 'không', m['sha256']])
    ve(muc, X)
    for m in muc: print('%-22s %6.2fs đỉnh %6.2f tp %6.2f rms %6.1f lufs %s to100 %6.1f vol %.3f dc %.0e tâm %5d 85%% %5d | %s' % (m['ten'], m['thoi_luong_s'], m['dinh_dbfs'], m['dinh_that_dbtp'], m['rms_dbfs'], m['lufs'], m['do_to_100ms'], m['am_luong_goi_y'], m['dc'], m['pho']['trong_tam_hz'], m['pho']['moc_85_hz'], ' '.join(str(v) for k, v in m['pho'].items() if k[:3] == 'pct')), m['dinh_nang_luong_s'] or m['mep_noi'])
    print('đối chứng cắt lệch:', *doi.items(), sep='\n  '); print(json.dumps(bt, ensure_ascii=False, indent=0)); print('LOI', len(loi), *loi, sep='\n  ')

def bang_mau():
    p = np.array([[0, 13, 17, 23], [.3, 24, 60, 84], [.55, 38, 128, 140], [.8, 150, 200, 160], [1, 250, 247, 215]], float); q = np.linspace(0, 1, 256); return np.stack([np.interp(q, p[:, 0], p[:, i]) for i in (1, 2, 3)], 1).astype(np.uint8)
def ve(muc, X):
    """Một tấm: 4 nền trên cùng, dưới là từng nhóm một hàng. Trục đứng 50 Hz-16 kHz (log), màu trải 60 dB tính từ mức cao nhất của từng ô."""
    M = bang_mau(); chu = lambda s, d=False: ImageFont.truetype('C:/Windows/Fonts/%s.ttf' % ('segoeuib' if d else 'segoeui'), s); nen, muc_, mo = (247, 248, 246), (28, 34, 38), (105, 115, 120)
    TEN = dict(buoc_dat='Bước: đất ẩm', buoc_da='Bước: đá', buoc_co='Bước: cỏ', giap_xich='Giáp và xích', vay='Váy', kiem_vut_nhe='Kiếm: vút nhẹ', kiem_vut_manh='Kiếm: vút mạnh', kiem_chong='Kiếm: chống', kiem_nhac='Kiếm: nhấc', nhay_len='Nhảy lên', cham_dat='Chạm đất'); hang = [['buoc_dat'], ['buoc_da'], ['buoc_co'], ['giap_xich'], ['vay', 'kiem_vut_manh'], ['kiem_vut_nhe', 'kiem_chong', 'kiem_nhac'], ['nhay_len', 'cham_dat']]
    W, Lx, ow, oh, gx, top = 2000, 70, 360, 150, 14, 96; Hh = oh+62; im = Image.new('RGB', (W, top+4*190+30+len(hang)*Hh+30), nen); d = ImageDraw.Draw(im); d.text((Lx, 16), 'Phổ toàn bộ âm tổng hợp A22', fill=muc_, font=chu(30, True)); d.text((Lx, 56), 'Trục đứng 50 Hz đến 16 kHz (log). Màu sáng = mạnh, trải 60 dB từ mức cao nhất của từng ô. Dải mỏng dưới mỗi ô là dạng sóng. Tiếng ngắn: ô rộng 1,0 s. Chưa kiểm bằng tai.', fill=mo, font=chu(18))
    def o(m, x0, y0, w, h, tyle):
        L = anh_pho(X[m['ten']], max(int(w*tyle), 2), h); q = np.clip((L-L.max()+60)/60, 0, 1); d.rectangle((x0, y0, x0+w-1, y0+h-1), fill=tuple(int(v) for v in M[0])); im.paste(Image.fromarray(M[(q*255).astype(int)]), (x0, y0)); s = X[m['ten']][0]; c = max(int(w*tyle), 2); i = np.linspace(0, s.size, c+1).astype(int); y1 = y0+h+13
        for k in range(c): z = s[i[k]:max(i[k+1], i[k]+1)]; d.line((x0+k, y1-z.max()*12, x0+k, y1-z.min()*12), fill=(38, 100, 118))
        for hz, t in ((100, '100'), (1000, '1k'), (10000, '10k')): yy = y0+h*np.log(16000/hz)/np.log(16000/50); d.line((x0-5, yy, x0-1, yy), fill=mo); (d.text((x0-9, yy), t, fill=mo, font=chu(13), anchor='rm') if x0 == Lx else None)
    y = top; B = {n: [m for m in muc if m['nhom'] == n] for n in dict.fromkeys(m['nhom'] for m in muc)}
    for m in [m for m in muc if m['lap']]: o(m, Lx, y+24, W-2*Lx, 126, 1); d.text((Lx, y), '%s   %.0f s, %.1f LUFS, trọng tâm %d Hz' % (m['ten'], m['thoi_luong_s'], m['lufs'], m['pho']['trong_tam_hz']), fill=muc_, font=chu(17, True)); y += 190
    y += 14
    for hg in hang:
        x0 = Lx
        for nh in hg:
            for i, m in enumerate(B[nh]): d.text((x0, y), (TEN[nh]+'  ' if i == 0 else '')+m['ten'][-2:], fill=muc_, font=chu(16, i == 0)); d.text((x0+ow, y+2), '%d Hz' % m['pho']['trong_tam_hz'], fill=mo, font=chu(14), anchor='ra'); o(m, x0, y+24, ow, oh-24+8, m['thoi_luong_s']/1.); x0 += ow+gx
        y += Hh
    im.save(BC+'/pho_tong_hop.png')
if __name__ == '__main__': chinh()
