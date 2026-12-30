import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,glob,os,json,numpy as np
from mathutils.kdtree import KDTree
sys.path.insert(0,DVK+'/models/nhan-vat/script');import a06_fbxpts as F
W,which=sys.argv[sys.argv.index('--')+1:];B='E:/Model/Ghostblade fix new/02_GEO/Bake/';Z=np.load(W+'/q.npz');qs={k[:-2]:np.c_[Z[k][:,0],Z[k][:,2],-Z[k][:,1]] for k in Z.files if k.endswith('|q')}
fs=[f for f in glob.glob(B+'High/**/*.fbx',recursive=True)];fs=[f for f in fs if (os.path.basename(f) in('body.fbx',))==(which=='body') and os.path.basename(f) not in('body high.fbx','nail.fbx')];out=[]
for f in fs:
    for n,c,v in F.read(f,400000 if which!='body' else 1500000):
        lo,hi=v.min(0),v.max(0);kd=None;nmf=os.path.relpath(f,B+'High').replace('\\','/')
        for k,q in qs.items():
            if (which=='body')!=k.startswith('body'):continue
            m=np.median(q,0);far=(m>hi+.002).any() or (m<lo-.002).any()
            if far and not('canh_chim' in k and 'canh chim' in f):continue
            if kd is None:
                kd=KDTree(len(v));[kd.insert(p,i) for i,p in enumerate(v)];kd.balance()
            d=np.array([kd.find(p)[2] for p in q])*1e4;out.append((k,nmf,n,int(c),float(np.median(d)),float(np.percentile(d,95))))
        print(nmf,n,c,flush=True)
json.dump(out,open(W+'/pairs_%s.json'%which,'w'))
