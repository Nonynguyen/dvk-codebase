import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import numpy as np,collections
from lib import *
R,G=load('rig.npz');V,_=load('v004.npz');SK=R['SK'];PN=[str(x) for x in G['part_names']];S=G['shift']
# body: Subsurf cap 1?
t=R['M:body_tho'];b=R['P:body_low1'];E=len({tuple(sorted((a,c))) for i in range(len(t['lt'])) for f in [fv(t,i)] for a,c in zip(f,np.roll(f,-1))})
print('body_tho V,E,F',len(t['co']),E,len(t['lt']),'V+E+F',len(t['co'])+E+len(t['lt']),'goc',t['lt'].sum(),'-> min',len(b['co']),len(b['lt']),set(b['lt']))
st=slot(t);sb=slot(b)
for s in(4,5):print(ORDER[s],'tho mat',(st==s).sum(),'goc',t['lt'][st==s].sum(),'tri tho',(t['lt'][st==s]-2).sum(),'min mat',(sb==s).sum())
v=V['V:body_low1_low'];print('v004 body = body_tho?',(v['vi']==t['vi']).all(),np.abs(v['co']+S-t['co']).max(),np.abs(v['uv']-t['uv']).max())
pf=SK['part'][SK['vi'][SK['ls']]];sl=slot(SK);i=PN.index('body_low1');m=pf==i
for s in(4,5):print(ORDER[s],'body trong SK',(m&(sl==s)).sum(),'da xoa',(sb==s).sum()-(m&(sl==s)).sum())
import json;h=json.load(open(DVK+'/models/nhan-vat/script/a09_body_hidden.json'));print('hidden json',len(h['faces']),collections.Counter(ORDER[sb[f]] for f in h['faces']),'dinh bi bo',len(b['co'])-(SK['part']==i).sum())
def isl(d):
    p=list(range(len(d['co'])))
    def f(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for k in range(len(d['lt'])):
        q=fv(d,k)
        for a in q[1:]:p[f(a)]=f(q[0])
    c=collections.defaultdict(list)
    for a in range(len(p)):c[f(a)].append(a)
    return list(c.values())
print('dao than:',[(len(q),t['co'][q].mean(0).round(3).tolist()) for q in isl(t)])
print('khan v004 = rig?',(V['V:khan_low']['vi']==R['P:khan']['vi']).all(),'khan_cu',len(R['M:khan_cu']['co']),(R['M:khan_cu']['lt']-2).sum(),'moi',(R['P:khan']['lt']-2).sum())
print('v004 dup objects .001:',[(k,len(V[k]['co'])) for k in V if '.0' in k][:12])
# doi chieu tam giac theo UV: hai lop vai la hai dao UV khac nhau nen khong lan
for n in('mieng_vai_tay','armor_dress','dress'):
    g=R['M:'+n+'_goc'];p=R['P:'+n];w=V['V:'+n+'_low'];print('==',n,'goc=v004',(g['vi']==w['vi']).all(),'uv',np.abs(g['uv']-w['uv']).max(),'mat goc theo so canh',collections.Counter(g['lt'].tolist()),'moi',collections.Counter(p['lt'].tolist()),'dao luoi',len(isl(g)))
    T=g['tri'];U=g['uv'][T];P3=g['co'][g['vi'][T]];a=U[:,1]-U[:,0];c=U[:,2]-U[:,0];det=a[:,0]*c[:,1]-a[:,1]*c[:,0];print('  tam giac UV suy bien',(abs(det)<1e-10).sum(),'huong UV +/-',(det>0).sum(),(det<0).sum())
    nv=len(g['co']);W=[(1,0,0),(0,1,0),(0,0,1),(.5,.5,0),(0,.5,.5),(.5,0,.5),(1/3,1/3,1/3)];bad=[];nof=0;src=[];amb=0;dmaxv=0
    for ti,tt in enumerate(p['tri']):
        u=p['uv'][tt];q=p['co'][p['vi'][tt]];cen=u.mean(0);d=cen-U[:,0];x=(d[:,0]*c[:,1]-d[:,1]*c[:,0])/det;y=(a[:,0]*d[:,1]-a[:,1]*d[:,0])/det;mi=np.minimum(np.minimum(x,y),1-x-y);o=np.where(mi>=-1e-4)[0]
        fs=set(g['tp'][o]);
        if len(fs)>1:amb+=1
        if not len(o):nof+=1;o=[int(np.argmax(np.where(np.isfinite(mi),mi,-9)))]
        f=g['tp'][o[int(np.argmax(mi[o]))]];src.append(f);ks=np.where(g['tp']==f)[0];e=0
        for ww in W:
            uu=np.array(ww)@u;pp=np.array(ww)@q;best=None
            for kk in ks:
                d=uu-U[kk,0];X=(d[0]*c[kk,1]-d[1]*c[kk,0])/det[kk];Y=(a[kk,0]*d[1]-a[kk,1]*d[0])/det[kk];z=min(X,Y,1-X-Y);r=P3[kk,0]*(1-X-Y)+P3[kk,1]*X+P3[kk,2]*Y
                if best is None or z>best[0]:best=(z,np.linalg.norm(pp-r)*1000,r)
            e=max(e,best[1])
        # dinh cua tam giac moi thuoc mat nguon?
        bad.append(e)
    bad=np.array(bad);src=np.array(src);print('  tam giac',len(bad),'khong tim thay nguon',nof,'mo ho',amb,'lech mm p50/p95/max',np.percentile(bad,[50,95,100]).round(3),'>0.5mm',(bad>.5).sum())
    # dien tich UV + 3D theo tung mat nguon
    def au(d,t):q=d['uv'][t];return np.abs(np.cross(np.c_[q[:,1]-q[:,0],np.zeros(len(q))],np.c_[q[:,2]-q[:,0],np.zeros(len(q))])[:,2])/2
    A=np.bincount(g['tp'],au(g,g['tri']),len(g['lt']));B=np.bincount(src,au(p,p['tri']),len(g['lt']));print('  mat nguon khong duoc phu',int((B<=0).sum()),'lech dien tich UV toi da theo mat',float(np.abs(A-B).max()),'tuong doi',float((np.abs(A-B)/A).max()))
    np.savez('trim_%s.npz'%n,src=src,bad=bad)
