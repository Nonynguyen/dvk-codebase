"""Ảnh cho nét chém theo video slash-effect. T_FX_Net: R nét chính, G mép sáng. T_FX_Nhieu: R đốm, G vệt kéo dài (lặp được cả hai chiều)."""
import numpy as np
from PIL import Image
def gaussian_filter(a,sg,mode=None):
    fy,fx=np.meshgrid(np.fft.fftfreq(a.shape[0]),np.fft.fftfreq(a.shape[1]),indexing='ij'); return np.fft.ifft2(np.fft.fft2(a)*np.exp(-2*np.pi**2*((fy*sg[0])**2+(fx*sg[1])**2))).real
def gaussian_filter1d(a,s,mode=None): return np.fft.ifft(np.fft.fft(a)*np.exp(-2*np.pi**2*(np.fft.fftfreq(a.size)*s)**2)).real
import os
D=os.path.dirname(os.path.abspath(__file__)); r=np.random.default_rng(7); W=512
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
u,v=np.meshgrid((np.arange(W)+.5)/W,(np.arange(W)+.5)/W)          # u: đuôi 0 -> lưỡi 1; v: trong 0 -> mép ngoài 1
def bien(seed,b):                                                   # đường biên gồ ghề theo u
    q=np.random.default_rng(seed); n=gaussian_filter1d(q.normal(size=W),9,mode='nearest'); m=gaussian_filter1d(q.normal(size=W),28,mode='nearest'); return b*(n/n.std()*.35+m/m.std()*.65)
x=u[0]; trong=np.clip(.97-.97*x**.75+bien(3,.045)*np.sin(np.pi*x),0,1)
chinh=ss(-.012,.012,v-trong[None])*(1-ss(.90,1.,u))*ss(0,.05,u)*(1-ss(.965,1.,v))
t2=np.clip(1.02-.80*ss(.30,1.,x)+bien(11,.035)*np.sin(np.pi*x),0,1.1)
mep=ss(-.015,.03,v-t2[None])*(1-ss(.93,1.,u))*ss(.2,.42,u)*(1-ss(.965,1.,v))
Image.fromarray((np.dstack([chinh,mep,chinh*0])*255).astype('uint8')).save(D+'/T_FX_Net.png')
def deu(a): o=a.ravel().argsort().argsort().reshape(a.shape); return o/(a.size-1)     # trải đều 0..1 để ngưỡng = tỉ lệ diện tích mất
n=lambda sv,su:(lambda a:a/a.std())(gaussian_filter(r.normal(size=(W,W)),(sv,su),mode='wrap'))
dom=deu(n(7,34)+.45*n(3,16)); vet=deu(n(4,75)+.35*n(2,40))
Image.fromarray((np.dstack([dom,vet,dom*0])*255).astype('uint8')).save(D+'/T_FX_Nhieu.png')
k=np.hstack([chinh*(dom>e) for e in (0,.3,.5,.75)]+[mep*(dom>.3),(vet>.45)*1.]); Image.fromarray((k*255).astype('uint8')).resize((1536,256)).save(D+'/xem.png')
