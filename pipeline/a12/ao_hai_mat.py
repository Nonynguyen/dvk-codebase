"""Sua kenh AO cho phan nhin thay duoc. Chay trong a06 (can den.py, tgn.npz). ao_hai_mat.py <BC/N/ORM vai da hau ky> <thu muc ra>
Vai mot lop (khan, dress, armor_dress): hai mat dung chung UV nen AO = max(mat ngoai cu, .9*AO mat trong tai vung gan den), san 0,35; ren va nep dang sang giu nguyen. mieng_vai_tay: chi thay cho den sai bang AO chuan. Cho khac khong doi."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,numpy as np
sys.path.insert(0,'../a12');from den import *
VAI,OUT=sys.argv[1:3];SAN=.35;K=DVK+'/models/nhan-vat/nguon/Armor/';T=E+'Knight/'
def bl(a,s):
    for ax in(0,1):p=np.pad(a,[(s+1,s) if k==ax else (0,0) for k in(0,1)],'edge').astype('f8').cumsum(ax);n=p.shape[ax];a=(p.take(range(2*s+1,n),ax)-p.take(range(0,n-2*s-1),ax))/(2*s+1)
    return a
def lay(h,s,m):   # AO chuan, loc nhieu trong dao, loang ra ngoai mep
    x=np.load('../a12/nhin/ao_%s_%s.npy'%(h,s)).astype('f8');c=((x>=0)&m).astype('f8');x=np.where(c>0,x,0);r=bl(x*c,3)/np.maximum(bl(c,3),1e-6);w=bl(c,3)>1e-3
    for k in(8,24):q=bl(np.where(w,r,0),k)/np.maximum(bl(w.astype('f8'),k),1e-6);r=np.where(w,r,q);w=w|(bl(w.astype('f8'),k)>1e-3)
    return r,w
def den(t,o,a,ten,s):
    k=ORDER.index(s);n=V[k].sum(0)*(o==PN.index(ten));return (n*(a<10)).sum()/n.sum()*100
if __name__=='__main__':
    ts=lambda n:next(i for i,x in enumerate(PN) if nm(x)==n);R=lambda p:np.asarray(Image.open(p).convert('RGB'))
    def kq(s,o,a,b):
        k=ORDER.index(s);n=V[k].sum(0)
        for p in np.unique(o[o>=0]):
            q=n*(o==p);u,v=[(q*(z<10)).sum()/max(1,q.sum())*100 for z in(a,b)]
            if u>.5 or u!=v:print('%-22s nhin thay den %.1f%% -> %.1f%%'%(nm(PN[p]),u,v))
        d=np.abs(a.astype(int)-b);print(s,'R doi: %.2f%% pixel, lech TB %.2f, max %d; trong dao %.2f%%'%((d>0).mean()*100,d.mean(),d.max(),(d[o>=0]>0).mean()*100))
    s='Cloth';o=O[s];im=R(VAI+'/T_Cloth_ORM.png').copy();a=im[:,:,0].copy();tr_,w=lay('trong',s,o>=0);tr_=np.minimum(np.where(w,tr_,0),.69)*np.clip((bl(np.maximum(a,0).astype('f8'),6)*-1+75)/50,0,1);b=np.maximum(np.maximum(a/255,np.where(w,.9*tr_,0)),SAN);b=np.rint(np.clip(b,0,1)*255).astype('u1');kq(s,o,a,b);im[:,:,0]=b;Image.fromarray(im).save(OUT+'/T_Cloth_ORM.png')
    up=lambda x:np.asarray(Image.fromarray(x.astype('f4')).resize((4096,4096),Image.BILINEAR));a4=np.asarray(Image.open('E:/Model/Ghostblade fix new/02_GEO/Bake/Map/Clothes/clothes_ao.png').convert('RGB'))[:,:,0];Image.fromarray(np.rint(np.clip(np.maximum(np.maximum(a4/255,up(np.where(w,.9*tr_,0))),SAN),0,1)*255).astype('u1')).save(K+'Cloth_ao_v2.png')
    s='ArmorUpper';o=O[s];im=R(DVK+'/Luu_tu_nhap/_truoc_A12/T_ArmorUpper_ORM.png').copy();a=im[:,:,0].copy();m=o==ts('mieng_vai_tay_low');n_,w=lay('ngoai',s,m);z=bl((m&(a<40)).astype('f8'),3)*m;z=np.clip(z*3,0,1);b=np.where(m,np.maximum(a,a*(1-z)+z*.9*n_*255),a);b=np.rint(np.clip(b,0,255)).astype('u1');kq(s,o,a,b);im[:,:,0]=b;Image.fromarray(im).save(OUT+'/T_ArmorUpper_ORM.png')
    a4=np.asarray(Image.open(K+'ArmorUpper_ao_chain_v2.png')).astype('f4');z4,n4,m4=up(z),up(n_),np.asarray(Image.fromarray(m).resize((4096,4096),0));Image.fromarray(np.rint(np.where(m4,np.maximum(a4,a4*(1-z4)+z4*.9*n4*255),a4)).clip(0,255).astype('u1')).save(K+'ArmorUpper_ao_chain_v3.png')
