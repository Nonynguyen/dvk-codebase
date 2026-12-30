"""giai ma normal bake (2048) tren luoi cuoi, so huong that cua high. moi mesh x ben: canh truc bang Kabsch. args slot"""
import numpy as np,sys,time
from PIL import Image
from lib import *
from uvcheck import ras
Image.MAX_IMAGE_PIXELS=None;M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/'
NO={'ArmorUpper':('Armor/Armor upper/armor_normalobj.png','Armor/Armor upper/armor_normal_normal.png'),'ArmorLower':('Armor/Armor downper/armor downper_normal_normalobj.png','Armor/Armor downper/armor downper_normal.png'),'Cloth':('Clothes/clothes_normalobj.png','Clothes/clothes_normal.png')}
s=sys.argv[1];N=2048;im=lambda p:np.asarray(Image.open(M+p).convert('RGB').resize((N,N),Image.BOX),'f8')/127.5-1;nr=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
W=im(NO[s][0]);B=im(NO[s][1]);Q=np.array([[1,0,0],[0,0,-1],[0,1,0]],float);R,G=load('rig.npz');SK=R['SK'];PN=[str(x) for x in G['part_names']];Z=np.load('tgn.npz');X={k:Z[k] for k in Z.files};P=np.load('tri_plan.npz');src=P['src'];sl=ORDER.index(s)
# goc moi -> (mat goc, dinh): file moi giu thu tu mat theo src
vi=X['vi'].reshape(-1,3);okv=(np.sort(vi,1)==np.sort(SK['vi'][P['tris']],1)).all(1);print('thu tu tam giac trong file = ke hoach:',okv.mean())
L=np.empty(len(SK['vi']),'i8');F=np.repeat(np.arange(len(SK['lt'])),SK['lt']);key=F.astype('i8')*100000+SK['vi'];o=np.argsort(key);kn=np.repeat(src,3).astype('i8')*100000+X['vi'];lo=o[np.searchsorted(key[o],kn)];assert (key[lo]==kn).all()
T=np.zeros((len(SK['vi']),3));S=np.zeros(len(SK['vi']));np.add.at(T,lo,X['t']);S[lo]=X['s'];T=nr(T);nm=np.empty_like(T);nm[lo]=X['n']
par=SK['part'][vi[:,0]];q=X['mi']==sl;res={}
sets={'V3 dang dung (chia Blender, phap tuyen cu)':(SK['tri'],SK['tp'],SK['n'],T,S),'ban moi':(np.arange(len(X['vi'])).reshape(-1,3),src,X['n'],X['t'],X['s'])}
for nme,(tr,tp,n,t,sg) in sets.items():
    vv=SK['vi'] if tr is SK['tri'] else X['vi'];uv=SK['uv'] if tr is SK['tri'] else X['uv'];m=slot(SK)[tp]==sl;tr=tr[m];pt=SK['part'][vv[tr[:,0]]];sd=SK['co'][vv[tr]][:,:,0].mean(1)>0;al={}
    for p in np.unique(pt):
        for side in(0,1):
            k=(pt==p)&(sd==side)
            if k.sum()<8:continue
            TR=tr[k];_,ti=ras(uv,TR,N,np.arange(len(TR)));y,x=np.where(ti>=0)
            if len(y)<50:continue
            tt=TR[ti[y,x]];Pp=np.stack([uv[:,0]*N,(1-uv[:,1])*N],1)[tt];e=Pp[:,1]-Pp[:,0];h=Pp[:,2]-Pp[:,0];r=np.c_[x+.5,y+.5]-Pp[:,0];d=e[:,0]*h[:,1]-e[:,1]*h[:,0];a=(r[:,0]*h[:,1]-r[:,1]*h[:,0])/d;b=(e[:,0]*r[:,1]-e[:,1]*r[:,0])/d;w=np.c_[1-a-b,a,b][:,:,None]
            nn=nr((w*n[tt]).sum(1));tg=(w*t[tt]).sum(1);bt=np.cross(nn,tg)*sg[tt[:,0]][:,None];c=B[y,x];g=nr(tg*c[:,:1]+bt*c[:,1:2]+nn*c[:,2:]);tru=nr(W[y,x])@Q.T;U,_,V=np.linalg.svd(g.T@tru);Ro=U@V;al.setdefault(PN[p],[]).append(np.degrees(np.arccos(np.clip((g@Ro*tru).sum(1),-1,1))))
    al={k:np.concatenate(v) for k,v in al.items()};res[nme]=al;z=np.concatenate(list(al.values()));print(s,nme,'p50/95/99',np.percentile(z,[50,95,99]).round(2),flush=True)
a,b=res.values()
for k in a:print('  ',k,np.percentile(a[k],[50,95,99]).round(2),'->',np.percentile(b[k],[50,95,99]).round(2))
