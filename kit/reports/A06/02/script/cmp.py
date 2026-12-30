import numpy as np,collections
from lib import *
R,G=load('rig.npz');V,_=load('v004.npz');F,_=load('fbx.npz');F=F['F'];SK=R['SK'];PN=[str(x) for x in G['part_names']];S=G['shift'];print('shift',S)
print('SK',len(SK['co']),len(SK['lt']),(SK['lt']-2).sum(),'FBX',len(F['co']),len(F['lt']),(F['lt']-2).sum(),'mats',SK['mats'],F['mats'])
same=len(F['vi'])==len(SK['vi']) and (F['vi']==SK['vi']).all();print('vi same',same,'lt',(F['lt']==SK['lt']).all(),'mi',(F['mats'][F['mi']]==SK['mats'][SK['mi']]).all())
k=1 if F['co'][:,2].max()<10 else .01
print('co lech m',np.abs(F['co']*k-SK['co']).max(),'uv',np.abs(F['uv']-SK['uv']).max(),'normal',np.linalg.norm(F['n']-SK['n'],axis=1).max())
sl=slot(SK);pf=SK['part'][SK['vi'][SK['ls']]]
tot=collections.Counter()
for i,n in enumerate(PN):
    p=R['P:'+n];v=V.get('V:'+nm(n));m=pf==i;st=(SK['lt'][m]-2).sum();sv=(SK['part']==i).sum()
    a=(len(v['co']),len(v['lt']),(v['lt']-2).sum()) if v else (0,0,0)
    b=(sv,m.sum(),st);c=(len(p['co']),len(p['lt']),(p['lt']-2).sum())
    dv=np.abs(v['co']+S-p['co'][:len(v['co'])]).max()*1000 if v and len(v['co'])<=len(p['co']) else None
    same=v is not None and len(v['vi'])==len(p['vi']) and (v['vi']==p['vi']).all();du=np.abs(v['uv']-p['uv']).max() if same else None
    if a!=b or not same or dv>1e-3 or du>1e-6:print(n,'v004',a,'parts',c,'SK',b,'co mm',dv,'topo',same,'uv',du,'slots',set(sl[m]))
print('only v004',set(V)-{'V:'+nm(n) for n in PN})
for s,n in enumerate(ORDER):
    m=sl==s;vv=np.unique(SK['vi'][np.repeat(m,SK['lt'])]);print(n,'dinh',len(vv),'mat',m.sum(),'tam giac',(SK['lt'][m]-2).sum(), 'v004',sum((v['lt'][slot(v)==s]-2).sum() for v in V.values()),'dinh v004',sum(len(np.unique(v['vi'][np.repeat(slot(v)==s,v['lt'])])) for v in V.values()))
hs=set(np.unique(SK['vi'][np.repeat(sl==4,SK['lt'])]))&set(np.unique(SK['vi'][np.repeat(sl==5,SK['lt'])]));print('dinh chung Head/Body',len(hs))
