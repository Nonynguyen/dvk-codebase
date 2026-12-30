import numpy as np,collections,sys
from lib import *
R,G=load('rig.npz');SK=R['SK'];PN=[str(x) for x in G['part_names']];Z=np.load('tri_plan.npz');tr,n0=Z['tris'],Z['n'];co=SK['co'];sv=SK['vi']
def canon(vi,n):  # goc theo thu tu dinh tang, tam giac theo khoa
    o=np.argsort(vi,1);a=np.take_along_axis(vi,o,1);m=np.take_along_axis(n,o[:,:,None],1);q=np.lexsort((m[:,0,0],a[:,2],a[:,1],a[:,0]));return a[q],m[q]
a0,m0=canon(sv[tr],n0[tr]);rev=lambda t,n:((np.cross(co[t[:,1]]-co[t[:,0]],co[t[:,2]]-co[t[:,0]])*n.sum(1)).sum(1)<0)&(np.linalg.norm(np.cross(co[t[:,1]]-co[t[:,0]],co[t[:,2]]-co[t[:,0]]),axis=1)>1e-10)
C=lambda b,t:collections.Counter(PN[i] for i in SK['part'][t[b,0]]).most_common(8)
for f in sys.argv[1:]:
    X=np.load(f);v=X['vi'].reshape(-1,3);n=X['n'].reshape(-1,3,3);a,m=canon(v,n);assert (a==a0).all();e=np.linalg.norm(m-m0,axis=2);print(f,'lech max',e.max(),{k:int((e>k).sum()) for k in(.001,.01,.02,.1)},C((e>.02).any(1),a));b=rev(v,n);print(' nguoc phap tuyen',b.sum(),C(b,v))
t=SK['tri'];b=rev(sv[t],SK['n'][t]);print('ban cu, chia kieu Blender: nguoc',b.sum(),C(b,sv[t]))
