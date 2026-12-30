import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,sys,json
from PIL import Image
sys.path.insert(0,'../a06');from lib import *;from uvcheck import ras
Image.MAX_IMAGE_PIXELS=None;N=4096;M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/';T=DVK+'/models/nhan-vat/nguon/Armor/'
Z=np.load('tgn.npz');uv,vi,mi=Z['uv'],Z['vi'].reshape(-1,3),Z['mi'];R,G=load('rig.npz');PN=[str(x) for x in G['part_names']];pt=R['SK']['part'][vi[:,0]];tr=np.arange(len(uv)).reshape(-1,3)
J={'ArmorUpper':(T+'ArmorUpper_ao_chain.png',T+'ArmorUpper_ao_chain_v2.png',['giap_mu_ban_tay_00%d'%i for i in(1,2,3,4)]),'ArmorLower':(M+'Armor/Armor downper/armor downper_normal_ao.png',T+'ArmorLower_ao_v2.png',['giap_mui_chan1','phan_V']),'PK':(M+'PK/PK_ao.png',T+'PK_ao_v2.png',['vong_tay_da'])}
for s,(src,dst,ns) in J.items():
    a=np.asarray(Image.open(src).convert('RGB'))[:,:,0];b=a.copy();q=mi==ORDER.index(s);_,own=ras(uv,tr[q],N,pt[q]);khac=(own>=0)&~np.isin(own,[PN.index(n) for n in ns]);val=np.full((N,N),np.nan,'f4')
    for n in ns:
        z=np.load('../a12/ao4k/%s.npz'%n)['ao'];m=np.isfinite(z)&~khac;val[m]=z[m]
    lab=np.where(np.isfinite(val),1,np.where(khac,2,0)).astype('i1')
    for k in range(48):
        L=lab.copy();V=val.copy()
        for ax,sh in((0,1),(0,-1),(1,1),(1,-1)):
            r=np.roll(lab,sh,ax);z=(L==0)&(r>0);L[z]=r[z];V[z]=np.roll(val,sh,ax)[z]
        lab,val=L,V
    w=lab==1;b[w]=np.clip(np.rint(val[w]*255),0,255);Image.fromarray(b,'L').save(dst)
    r=np.asarray(Image.open(DVK+'/models/nhan-vat/textures/Knight/T_%s_ORM.png'%s))[:,:,0].astype(float);h=np.asarray(Image.open(dst).resize((2048,2048),Image.BOX)).astype(float);print(s,dst,'doi',int((a!=b).sum()),'doi trong mesh khac',int(((a!=b)&khac).sum()),'lech TB so ORM.R dang dung',abs(h-r).mean().round(2),'p99',np.percentile(abs(h-r),99))
