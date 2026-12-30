"""Lam diu soc doc quanh moi trong T_Head_N: chi loc thanh phan bien thien nhanh theo phuong ngang (soc doc), trong mat na mem quanh moi, chua mep khe mieng. diu_moi.py <vao> <ra> [giu=.3]"""
import sys,numpy as np
from PIL import Image
A,B=sys.argv[1:3];GIU=float(sys.argv[3]) if len(sys.argv)>3 else .3
im=np.asarray(Image.open(A).convert('RGB'));x0,x1,y0,y1=1780,2360,2220,2650;n=im[y0:y1,x0:x1].astype('f4');g=n/127.5-1
yy,xx=np.mgrid[y0:y1,x0:x1];m=np.clip((1.12-np.sqrt(((xx-2070)/265)**2+((yy-2440)/200)**2))/.22,0,1)
khe=(np.abs(g[:,:,:2]).max(2)>.42)|((np.abs(xx-2070)/222+np.abs(yy-2463)/128)<.93)                       # khe mieng va vien khe
def no(a,k):
    for ax in(0,1):a=np.max([np.roll(a,s,ax) for s in range(-k,k+1)],0)
    return a
khe=no(khe.astype('f4'),4)
def hb(a,s):p=np.pad(a,((0,0),(s+1,s)),'edge').astype('f8').cumsum(1);return (p[:,2*s+1:]-p[:,:-2*s-1])/(2*s+1)
c=1-khe;w=np.maximum(hb(hb(c,9),7),1e-3);m=m*(1-no(khe,2));m=hb(hb(m,3),3)*(khe<.5);o=g.copy()
for k in(0,1):
    v=hb(hb(g[:,:,k]*c,9),7)/w;cao=g[:,:,k]-v
    # chi phan cao tan keo dai theo chieu doc moi la soc; lo chan long (dom tron) giu lai
    doc=np.stack([np.roll(cao*c,s,0) for s in range(-6,7)]).mean(0)/np.maximum(np.stack([np.roll(c,s,0) for s in range(-6,7)]).mean(0),1e-3);o[:,:,k]=g[:,:,k]-m*(1-GIU)*doc
o[:,:,2]=np.sqrt(np.clip(1-(o[:,:,:2]**2).sum(2),.01,1));z=m>0;r=im.copy();q=np.clip(np.rint((o+1)*127.5),0,255).astype('u1');r[y0:y1,x0:x1][z]=q[z]
Image.fromarray(r).save(B);d=np.abs(r.astype(int)-im);print('doi %.3f%% anh, max %d, soc (do lech chuan theo ngang) truoc/sau'%((d.any(2)).mean()*100,d.max()),end=' ')
f=lambda t:float((t-hb(t,9))[(m>.8)].std());print(round(f(g[:,:,0]),4),round(f(o[:,:,0]),4))
