"""Anh cum bui 4x4 o cho dan gio: khoi nhieu 3D, chieu sang tu tren xuong. RGB = do sang, A = do dac. Chay: uv run --with numpy --with scipy --with pillow python p0_bui.py"""
import numpy as np, pathlib
from scipy.ndimage import zoom, gaussian_filter
from PIL import Image
N, D, g = 256, 64, np.random.default_rng(5); ra = np.zeros((N*4, N*4, 4), np.uint8)
z, y, x = np.mgrid[-1:1:D*1j, -1:1:N*1j, -1:1:N*1j].astype(np.float32); r = np.sqrt(x*x+y*y+z*z)
def nhieu(goc, tang=5):
    s = np.zeros((D, N, N), np.float32); b = 1.
    for k in range(tang):
        n = goc*2**k; m = max(3, n//4); s += b*zoom(g.standard_normal((m+1, n+1, n+1)).astype(np.float32), (D/(m+1), N/(n+1), N/(n+1)), order=1)[:D, :N, :N]; b *= .58
    return s/1.6
for i in range(16):
    n = nhieu(4); q = np.clip((.62-r+.26*n)*3.2, 0, 1)*np.clip((.97-r)*7, 0, 1); q *= np.clip(.65+.5*nhieu(12, 3), .1, 1.6)
    bong = np.exp(-np.cumsum(q, 1)*.045); a = 1-np.exp(-q*.16); tr = np.cumprod(1-a, 0); w = a*np.concatenate([np.ones_like(tr[:1]), tr[:-1]])   # nang tu tren, nhin doc truc z
    A = w.sum(0); L = (w*(.38+.62*bong)).sum(0)/np.maximum(A, 1e-3); L = np.where(A > .01, L, .8); o = np.dstack([L]*3+[A]); u, v = i//4*N, i%4*N; ra[u:u+N, v:v+N] = (o.clip(0, 1)*255).astype(np.uint8)
p = pathlib.Path(__file__).resolve().parents[2]/'vfx/phep/T_PhepBui.png'; Image.fromarray(ra).save(p); print(p, ra[..., 3].max(), ra[:, 0, 3].max())
