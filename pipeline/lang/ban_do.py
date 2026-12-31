# -*- coding: utf-8 -*-
"""Bản đồ đảo. python pipeline/lang/ban_do.py
Ra: models/moi-truong/textures/BanDo/T_BanDo.png (mini map trong game) và pipeline/lang/tien_do/duong.{png,html} (bản đồ chỉ đường)."""
import sys, os, re, json, io, csv, base64, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
from PIL import Image, ImageDraw, ImageFont
N = 2048; R = lambda f: [(float(r['ue_x_cm'])/100, float(r['ue_y_cm'])/100, r) for r in csv.DictReader(open(L.DVK+'/kit/reference/'+f, encoding='utf-8-sig'))]
px = lambda p: ((p[1]+300)/600*N, (300-p[0])/600*N)
def duong(d, ps, mau, day):
    q = [px(p) for p in ps]; d.line(q, fill=mau, width=day, joint='curve'); [d.ellipse((x-day/2, y-day/2, x+day/2, y+day/2), fill=mau) for x, y in q]
def lau_dai(d, tu):
    """Nền lâu đài theo pipeline/lau-dai/bo_cuc.py (nạp theo đường dẫn vì trùng tên bo_cuc): hai cánh, thân cao, phòng ngai, lối từ cổng vào cửa."""
    import importlib.util as iu; k = iu.spec_from_file_location('bo_cuc_lau_dai', L.DVK+'/pipeline/lau-dai/bo_cuc.py'); C = iu.module_from_spec(k); k.loader.exec_module(C); D = (24, 22, 18)
    o = lambda u0, v0, u1, v1: [px(C.dao(u, v)[:2]) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
    for q in ([(-22, 0, 22, 28)], [p[4:] for p in C.PHONG if p[2] == 0]): [d.polygon(o(*h), fill=(150, 146, 136), outline=D, width=2) for h in q]
    d.polygon(o(-8, 0, 8, 28), fill=(196, 190, 174), outline=D, width=3); d.polygon(o(-12, 0, -8, 8), fill=(196, 190, 174), outline=D, width=2); d.line([p for p in o(-22, 0, 22, 28)]+[o(-22, 0, 22, 28)[0]], fill=D, width=5)
    duong(d, [tu, C.dao(0, 0)[:2]], D, 15); duong(d, [tu, C.dao(0, 0)[:2]], (214, 205, 180), 8); d.line([px(C.dao(0, v)[:2]) for v in (1, C.THAM[2])], fill=(170, 40, 34), width=8); x, y = px(C.dao(*C.NGAI[:2])[:2]); d.ellipse((x-8, y-8, x+8, y+8), fill=(255, 196, 70), outline=D, width=2)
def ve():
    s = open(L.DVK+'/docs/lang/ke_hoach_lang.html', encoding='utf-8').read(); b = re.search(r'"?img"?\s*:\s*"([A-Za-z0-9+/=]{1000,})"', s).group(1)
    im = Image.open(io.BytesIO(base64.b64decode(b))).convert('RGB').resize((N, N), Image.LANCZOS); d = ImageDraw.Draw(im)
    P = R('route.csv'); V = R('route_lang.csv'); ma = lambda c: [v for v in V if v[2]['id'][0] == c]
    lang = P[:14]+ma('V'); bien = [v for v in ma('V') if v[2]['id'] == 'V03']+ma('G')[:1]+ma('D')+ma('T')
    for q, m in ((P[13:], (214, 205, 180)), (bien, (150, 190, 205)), (lang, (255, 196, 70))): duong(d, q, (24, 22, 18), 15); duong(d, q, m, 8)
    t = json.load(open(L.BT+'de-xuat/placements_lang_tran.json', encoding='utf-8')); t = t if isinstance(t, list) else next(v for v in t.values() if isinstance(v, list))
    for p in t: x, y = px((p['x']/100, p['y']/100)); d.ellipse((x-6, y-6, x+6, y+6), fill=(205, 84, 60), outline=(24, 22, 18))
    for h in L.NHA:
        b = L.nha(h[0]); g = [px(b['tam']+b['t']*b['w']/2*i+b['f']*b['d']/2*j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; d.polygon(g, fill=(176, 74, 52), outline=(24, 22, 18))
    lau_dai(d, P[-1][:2]); return im, P, V
def trang(im, P, V):
    k = 2; o = im.crop((330, 640, 2048, 1700)); W, H = o.size; d = ImageDraw.Draw(o); f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 34); g = {r['id']: (x, y) for x, y, r in P+V}
    def nhan(p, t, dx, dy, so=None):
        x, y = px(p); x -= 330; y -= 640
        if so: d.ellipse((x-24, y-24, x+24, y+24), fill=(255, 196, 70), outline=(24, 22, 18), width=4); d.text((x, y), so, font=f, fill=(24, 22, 18), anchor='mm')
        if t: d.text((x+dx, y+dy), t, font=f, fill=(255, 250, 235), stroke_width=5, stroke_fill=(24, 22, 18), anchor='mm' if dx == 0 else 'lm' if dx > 0 else 'rm')
    nhan(g['P01'], 'Bắt đầu', 38, 0, '1'); nhan(g['P04'], 'Vào rừng', -10, 46, '2'); nhan(g['P06'], 'Rừng già', -38, 6, '3'); nhan(g['P10'], 'Bìa rừng', -38, -14, '4'); nhan(g['P14'], 'Ngã ba', -40, -14, '5'); nhan(g['V03'], 'LÀNG', 44, 40, '6')
    nhan(g['P18'], 'Lâu đài', 0, -45); nhan((-5, 195), 'CHIẾN TRƯỜNG', 0, -58); nhan(g['T02'], 'Cầu tàu', -30, -45); nhan((78, 50), 'Hiệp hội, lò rèn', 60, 0); nhan((93, -10), 'Nhà nguyện', -60, 0)
    d.polygon([(60, 40), (40, 96), (60, 84), (80, 96)], fill=(255, 250, 235)); d.text((60, 118), 'Bắc', font=f, fill=(255, 250, 235), anchor='mm'); o.save(L.DVK+'/pipeline/lang/tien_do/duong.png')
    D = L.DVK+'/pipeline/lang/tien_do/anh/'
    for n in ('P01', 'P06', 'P10', 'P14'): q = Image.open(L.DVK+'/kit/reports/LANG/L12/di_cu/%s.png' % n).convert('RGB'); q.thumbnail((900, 900)); q.save(D+'duong_%s.jpg' % n, quality=84)
    q = Image.open(L.DVK+'/kit/reports/LANG/L12/sau_P14_lang.png').convert('RGB'); q.thumbnail((900, 900)); q.save(D+'duong_lang.jpg', quality=84)
if __name__ == '__main__':
    im, P, V = ve(); o = L.DVK+'/models/moi-truong/textures/BanDo'; os.makedirs(o, exist_ok=True); im.save(o+'/T_BanDo.png'); trang(im, P, V); print('xong')
