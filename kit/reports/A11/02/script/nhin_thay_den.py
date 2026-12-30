import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,os,numpy as np,csv
sys.path.insert(0,'../a06');from lib import *;from uvcheck import ras
from PIL import Image
N=2048;Z=np.load('tgn.npz');uv,vi,mi=Z['uv'],Z['vi'].reshape(-1,3),Z['mi'];R,G=load('rig.npz');PN=[str(x) for x in G['part_names']];pt=R['SK']['part'][vi[:,0]];tr=np.arange(len(uv)).reshape(-1,3)
f='../a12/own.npz'
if not os.path.exists(f):np.savez_compressed(f,**{s:ras(uv,tr[mi==k],N,pt[mi==k])[1] for k,s in enumerate(ORDER)})
O=np.load(f);V=np.load('../a12/nhin/nhin.npz')['V'];E=DVK+'/models/nhan-vat/textures/'
if __name__=='__main__':
    co=os.path.exists('../a12/nhin/ao_trong_Eye.npy') and os.path.getsize('../a12/nhin/ao_trong_Eye.npy')>0
    print('mesh | %UV den | %nhin thay (theo pixel man hinh) den: truoc, sau | so pixel nhin | AO chuan ngoai/trong tai cho den nhin thay')
    for k,s in enumerate(ORDER[:4]):
        a=np.asarray(Image.open(E+'Knight/T_%s_ORM.png'%s))[:,:,0];o=O[s]
        if co:x,y=[np.load('../a12/nhin/ao_%s_%s.npy'%(h,s)) for h in('ngoai','trong')]
        for p in np.unique(o[o>=0]):
            m=o==p;d=m&(a<10);t,q=V[k,0],V[k,1];nt,nq=t[m].sum(),q[m].sum();vt,vq=t[d].sum(),q[d].sum()
            if d.sum()/m.sum()<.02 and (vt+vq)<.005*(nt+nq):continue
            z=d&(t+q>0)
            print('%-32s %5.1f | %5.1f (%5.1f %5.1f) | %7d mat sau %4.1f%%'%(nm(PN[p]),d.sum()/m.sum()*100,(vt+vq)/max(1,nt+nq)*100,vt/max(1,nt)*100,vq/max(1,nq)*100,nt+nq,nq/max(1,nt+nq)*100),('| chuan %.2f / %.2f'%(x[z&(x>=0)].mean(),y[z&(y>=0)].mean()) if co and z.any() else ''))
