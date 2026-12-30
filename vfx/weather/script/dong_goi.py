# -*- coding: utf-8 -*-
"""Gói các lớp chụp từ Unreal (Luu_tu_nhap/thoi_tiet) thành ảnh cho mockup/du_lieu.   python dong_goi.py [canh...]
<canh>_hh.png : R,G = chiều sâu 16 bit (log), B = độ nhám.  <canh>_pn.png : R,G = pháp tuyến bát diện, B = mặt nạ: 0 vật khác, 42 khe giữa cỏ, 85 cỏ lá, 170 đất phẳng, 255 người
<canh>_tren.png : R,G = độ cao 16 bit nhìn từ trên xuống."""
import sys, os, json, struct, zlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
G = os.path.dirname(os.path.abspath(__file__))
D = G
while not os.path.exists(D+'/.dvk_root'): D = os.path.dirname(D)
V = D+'/Luu_tu_nhap/thoi_tiet/'; R = os.path.join(G, '../mockup/du_lieu/'); GAN, XA = 20., 200000.
def exr(p):
    """Đọc EXR scanline không nén hoặc ZIP/ZIPS (UE ghi dạng này). Trả dict kênh -> mảng float32."""
    b = open(p, 'rb').read(); assert struct.unpack('<I', b[:4])[0] == 20000630, p; i = 8; h = {}
    while b[i]:
        e = b.index(0, i); n = b[i:e].decode(); i = e+1; e = b.index(0, i); i = e+1; s, = struct.unpack('<i', b[i:i+4]); i += 4; h[n] = b[i:i+s]; i += s
    i += 1; x0, y0, x1, y1 = struct.unpack('<4i', h['dataWindow']); w, hh = x1-x0+1, y1-y0+1; ks = []; c = h['channels']; j = 0
    while c[j]: e = c.index(0, j); ks.append((c[j:e].decode(), struct.unpack('<i', c[e+1:e+5])[0])); j = e+17
    nen = h['compression'][0]; assert nen in (0, 2, 3), 'kieu nen %d' % nen; k = 16 if nen == 3 else 1; dt = {1: '<f2', 2: '<f4', 0: '<u4'}; co = {1: 2, 2: 4, 0: 4}
    ra = {n: np.zeros((hh, w), np.float32) for n, _ in ks}; n = (hh+k-1)//k; hang = w*sum(co[t] for _, t in ks)
    for o in struct.unpack('<%dQ' % n, b[i:i+8*n]):
        y, s = struct.unpack('<ii', b[o:o+8]); d = b[o+8:o+8+s]; y -= y0; m = min(k, hh-y)
        if nen and s < hang*m:
            a = np.frombuffer(zlib.decompress(d), np.uint8).astype(np.int64); a[1:] -= 128; a = (np.cumsum(a) & 255).astype(np.uint8)
            z = np.empty_like(a); q = (len(a)+1)//2; z[0::2] = a[:q]; z[1::2] = a[q:]; d = z.tobytes()
        p_ = 0
        for r in range(m):
            for nm, t in ks: ra[nm][y+r] = np.frombuffer(d, dt[t], w, p_); p_ += w*co[t]
    return ra
def hai(a): a = np.clip(a*65535+.5, 0, 65535).astype(np.uint16); return (a >> 8).astype(np.uint8), (a & 255).astype(np.uint8)
def goi(c):
    cam = json.load(open(V+c+'_cam.json')); d = exr(V+c+'_sau.exr')['R']; n = exr(V+c+'_phap.exr'); n = np.stack([n[k] for k in 'RGB'], -1); ng = exr(V+c+'_nguoi.exr')['R']
    H, W = d.shape; troi = (d > XA*.9) | (d <= 0); d = np.where(troi, XA, d); l = np.linalg.norm(n, axis=-1, keepdims=True); n = np.where(l > .2, n/np.maximum(l, 1e-6), [0, 0, 1])
    nham = np.asarray(Image.open(V+c+'_nham.png').convert('RGB').resize((W, H)))[..., 1].astype(np.float32)/255
    # vị trí thế giới
    p, y = np.radians(cam['pitch']), np.radians(cam['yaw']); f = np.array([np.cos(p)*np.cos(y), np.cos(p)*np.sin(y), np.sin(p)]); r = np.array([-np.sin(y), np.cos(y), 0]); u = np.cross(f, r); t = np.tan(np.radians(cam['fov']/2))
    X, Y = np.meshgrid((np.arange(W)+.5)/W*2-1, 1-(np.arange(H)+.5)/H*2); z = cam['vt'][2]+d*(f[2]+r[2]*X*t+u[2]*Y*t*H/W)
    nguoi = nd.binary_dilation((ng < d+6) & (ng > 0) & (ng < 5000), iterations=1)
    # đất phẳng: pháp tuyến trung bình hướng lên và độ cao ít gồ ghề so với lân cận; cỏ: lởm chởm, thấp
    k = 9; w = (~nguoi & ~troi).astype(np.float32); tb = lambda a, s=k: nd.uniform_filter(a*w, s)/np.maximum(nd.uniform_filter(w, s), .05)
    nz = tb(n[..., 2].astype(np.float32)); go = np.sqrt(np.maximum(tb(z*z)-tb(z)**2, 0)); go_ = go/np.maximum(d*t*2/W*k, .5)
    phang = (nz > .80) & (go_ < .55) & ~nguoi & ~troi; phang = nd.gaussian_filter(nd.binary_opening(phang, iterations=2).astype(np.float32), 1.5) > .5
    co = ~phang & ~nguoi & ~troi & (d < 9000) & (go_ > .28) & (z < cam['nguoi'][2]-10+d*.035)
    m = np.zeros((H, W), np.uint8); m[~phang & ~nguoi & ~troi & (d < 9000) & (z < cam['nguoi'][2]-10+d*.035)] = 42; m[co] = 85; m[phang] = 170; m[nguoi] = 255
    a = n/np.abs(n).sum(-1, keepdims=True); o = a[..., :2].copy(); am = a[..., 2] < 0; o[am] = ((1-np.abs(a[..., [1, 0]]))*np.where(a[..., :2] >= 0, 1, -1))[am]
    s = np.log(np.clip(d, GAN, XA)/GAN)/np.log(XA/GAN); h, lo = hai(s)
    Image.fromarray(np.dstack([h, lo, (nham*255).astype(np.uint8)])).save(R+c+'_hh.png'); Image.fromarray(np.dstack([((o+1)*127.5+.5).astype(np.uint8), m])).save(R+c+'_pn.png')
    tr = exr(V+c+'_tren.exr')['R']; tr = np.clip(tr, 0, 12000); h, lo = hai(tr/12000); Image.fromarray(np.dstack([h, lo, h*0])).resize((2048, 2048), 0).save(R+c+'_tren.png')
    tb_ = {}
    for l_ in ('nang', 'u', 'chop'):
        im = Image.open(V+c+'_'+l_+'.png').convert('RGB')
        if l_ == 'u' and c == 'rung': im = Image.fromarray((255*(1-np.exp(-4.5*(np.asarray(im)/255.)**2.2))**(1/2.2)).astype(np.uint8))      # game mở phơi sáng dần trong rừng tối; ảnh chụp lúc dừng hình thì chưa kịp
        im.save(R+c+'_'+l_+'.jpg', quality=91, subsampling=0); a = (np.asarray(im)/255.)**2.2; q = troi if troi.mean() > .01 else np.arange(H)[:, None]*np.ones((1, W)) < H*.25; tb_[l_] = [round(float(x), 5) for x in a[q].mean(0)]
    if c == 'rung': tb_ = dict(nang=[.105, .088, .066], u=[.058, .068, .078], chop=[.09, .11, .16])      # góc này không thấy trời: màu ánh sáng lọt qua tán, chọn bằng mắt
    cam.update(troi=tb_, sang={k_: float(((np.asarray(Image.open(V+c+'_'+k_+'.png').convert('RGB'))/255.)**2.2).mean()) for k_ in tb_}); print(c, 'troi %.2f nguoi %.3f phang %.2f co %.2f' % (troi.mean(), nguoi.mean(), phang.mean(), co.mean()), 'nham', np.percentile(nham, [2, 25, 50, 90]).round(2), 'cam', cam['vt'], cam['fov'], tb_)
    Image.fromarray(m).save(V+c+'_xem_matna.png'); json.dump(cam, open(R+c+'.json', 'w')); return c
if __name__ == '__main__':
    os.makedirs(R, exist_ok=True); [goi(c) for c in (sys.argv[1:] or [f[:-9] for f in os.listdir(V) if f.endswith('_cam.json')])]
