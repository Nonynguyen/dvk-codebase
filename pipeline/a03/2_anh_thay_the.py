# -*- coding: utf-8 -*-
"""A03: ảnh THAY THẾ cho lần xuất của Painter (Painter đang giữ Knight.spp có thay đổi chưa lưu). Đúng tên, kênh và thư mục mà sp91.export sẽ ghi,
để thử nhập, nối kênh và nhập lại. Khi có Test.spp thì Painter xuất đè lên đúng ba tệp này.
python 2_anh_thay_the.py <độ nhám dải sơn> [thư mục ra]"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
RG = float(sys.argv[1]); OUT = sys.argv[2] if len(sys.argv) > 2 else DVK+'/models/moi-truong/textures/Test'; S = 1024
yy, xx = np.mgrid[0:S, 0:S]; v = 1-(yy+.5)/S; u = (xx+.5)/S
son = (v > .42) & (v < .60) & (u > .10)                  # dải sơn nằm ngang giữa mặt tường
def muot(x): return np.asarray(Image.fromarray((np.clip(x, 0, 1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(2.5)), float)/255
# vết nổi: ba đinh tròn ở trên, chữ F ở dưới (không đối xứng nên lộ ngay nếu bị lật gương)
h = np.zeros((S, S))
for cu in (.35, .55, .75):
    d = np.hypot(u-cu, v-.78)/.045; h = np.maximum(h, np.sqrt(np.clip(1-d*d, 0, 1)))
im = Image.new('L', (S, S)); ImageDraw.Draw(im).text((int(.47*S), int((1-.37)*S)), 'F', fill=255, font=ImageFont.truetype('arialbd.ttf', 230)); h = np.maximum(h, .5*np.asarray(im, float)/255); h = muot(h)*26
if OUT.endswith('models/moi-truong/nguon/Test'):      # chế độ mặt nạ cho Painter: dải sơn và vết nổi
    for n, a in (('m_son', son*1.), ('m_noi', h/26)): Image.fromarray((np.clip(a, 0, 1)*255).round().astype('u1')).save(f'{OUT}/{n}.png')
    sys.exit()
gy, gx = np.gradient(h); n = np.dstack([-gx, -gy, np.ones_like(h)])      # DirectX: G = -dh/d(hàng ảnh đi xuống)
n /= np.linalg.norm(n, axis=2, keepdims=True)
r = np.random.default_rng(3).normal(0, 1, (S, S)); r = np.asarray(Image.fromarray(((r-r.min())/np.ptp(r)*255).astype('u1')).filter(ImageFilter.GaussianBlur(3)), float); r = (r-r.mean())/r.std()
bc = np.where(son[..., None], np.array([120, 34, 26.]), np.array([150, 152, 156.])+r[..., None]*3)
orm = np.dstack([np.full((S, S), 255.), np.where(son, RG*255, (.38+.012*r)*255), np.where(son, 0, 255.)])
os.makedirs(OUT, exist_ok=True)
for ten, a in (('BC', bc), ('N', (n*.5+.5)*255), ('ORM', orm)):
    f = f'{OUT}/T_Test_{ten}.png'; Image.fromarray(np.clip(np.round(a), 0, 255).astype('u1'), 'RGB').save(f+'.tmp', 'PNG')
    if os.path.exists(f) and open(f, 'rb').read() == open(f+'.tmp', 'rb').read(): os.remove(f+'.tmp')      # không đổi thì không ghi, để chỉ ORM bị nhập lại
    elif os.environ.get('A03_GHI') == 'tai_cho': open(f, 'wb').write(open(f+'.tmp', 'rb').read()); os.remove(f+'.tmp'); print('ghi tai cho', f)
    else: os.replace(f+'.tmp', f); print('ghi', f)
g = np.asarray(Image.open(f'{OUT}/T_Test_ORM.png'))[..., 1]; print('G trong dai son %.3f' % (g[son].mean()/255), 'ngoai dai %.3f' % (g[~son].mean()/255))
