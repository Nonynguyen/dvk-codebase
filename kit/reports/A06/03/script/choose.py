"""danh sach tam giac (chi so loop cua SK) + phap tuyen moi goc. -> tri_plan.npz"""
import numpy as np,collections
from lib import *
R,G=load('rig.npz');L,_=load('lowface.npz');SK=R['SK'];PN=[str(x) for x in G['part_names']];sl=slot(SK);pf=SK['part'][SK['vi'][SK['ls']]];n=SK['n'].copy();n0=n.copy()
FS={'ArmorUpper':['armor upper low.fbx','giap mu ban tay 001 fix.fbx'],'ArmorLower':['armor downper low.fbx','giap mui chan fix.fbx'],'Cloth':['clothes low.fbx'],'PK':['PK low.fbx','vien ngoc fix.fbx']}
kk=lambda u:tuple(sorted(map(tuple,np.rint(np.asarray(u,'f4').astype('f8')*1e4).astype(int).tolist())))
def pick(X):return np.linalg.norm(X[0]-X[2])<=np.linalg.norm(X[1]-X[3])*(1+1e-6)
LOW={}
for s,fs in FS.items():
    d={}
    for k,g in L.items():
        f,nm_=k[2:].split('/')
        if f not in fs or (nm_=='giap_mu_ban_tay_001' and 'fix' not in f) or nm_=='giap_mui_chan' or 'uv' not in g:continue
        for i in np.where(g['lt']==4)[0]:
            u=fuv(g,i).astype('f8');X=g['co'][fv(g,i)];a=pick(X);d[kk(u)]=(np.round(u[[0,2]] if a else u[[1,3]],4),X)
    LOW[s]=d
# mat nguon cua cac mesh da cat vien / khan min
SRC={}
from trim_f import ptri
def parent(name,src):
    g=R[src];p=R['P:'+name];T=g['uv'][g['tri']];T=np.dstack([T,np.zeros(T.shape[:2])]);out=[]
    for i in range(len(p['lt'])):
        c=np.r_[fuv(p,i).mean(0),0];m=(T[:,:,:2].min(1)<=c[:2]+1e-6).all(1)&(T[:,:,:2].max(1)>=c[:2]-1e-6).all(1);j=np.where(m)[0]
        if not len(j):j=np.arange(len(T))
        out.append(g['tp'][j[int(np.argmin(ptri(c,T[j])[0]))]])
    return g,np.array(out)
for nme,src in(('dress','M:dress_goc'),('armor_dress','M:armor_dress_goc'),('mieng_vai_tay','M:mieng_vai_tay_goc'),('khan','M:khan_cu')):SRC[PN.index(nme)]=parent(nme,src)
first={i:np.where(pf==i)[0][0] for i in range(len(PN))};bt=collections.defaultdict(list)
for t,p in zip(SK['tri'],SK['tp']):bt[p].append(t)
PT=collections.defaultdict(collections.Counter);tris=[];src=[];how=collections.Counter()
for p in range(len(SK['lt'])):
    a=SK['ls'][p];k=SK['lt'][p];s=ORDER[sl[p]]
    if k==3:tris.append((a,a+1,a+2));src.append(p);how[s,'san la tam giac']+=1;continue
    if k>4 or s in('Head','Body'):
        for t in bt[p]:tris.append(tuple(t));src.append(p)
        how[s,'Blender (da: A12 doi normal theo cach nay)' if k==4 else 'Blender (hon 4 canh)']+=1;continue
    X=SK['co'][SK['vi'][a:a+4]];u=SK['uv'][a:a+4];ch=None;pt=pf[p]
    if pt in SRC:
        g,par=SRC[pt];q=par[p-first[pt]]
        if g['lt'][q]==4:
            e=LOW[s].get(kk(fuv(g,q)))
            if e is not None:
                v=e[0][1]-e[0][0];d0=u[2]-u[0];d1=u[3]-u[1];nn=np.linalg.norm
                if nn(v)>1e-7 and nn(d0)>1e-7 and nn(d1)>1e-7:ch=abs(d0@v)/nn(d0)>=abs(d1@v)/nn(d1);w='theo duong cheo mat nguon'
                # mat khong bi cat: trung dung
                if kk(u)==kk(fuv(g,q)):r=np.round(u,4);ch=any(np.allclose(r[0],z,atol=2e-4) for z in e[0]) and any(np.allclose(r[2],z,atol=2e-4) for z in e[0]);w='cheo ngan 3D tren low da bake'
    else:
        e=LOW.get(s,{}).get(kk(u))
        if e is not None:
            r=u;A=[min(np.abs(r[i]-z).max() for z in e[0])<2e-4 for i in range(4)]
            if A[0] and A[2] and not(A[1] and A[3]):ch=True
            elif A[1] and A[3] and not(A[0] and A[2]):ch=False
            w='cheo ngan 3D tren low da bake'
    if ch is None:ch=pick(X);w='cheo ngan 3D tren luoi cuoi'
    # khong lat mat: hai tam giac phai cung chieu
    def ok(c):
        T=((0,1,2),(0,2,3)) if c else ((0,1,3),(1,2,3));N=[np.cross(X[t[1]]-X[t[0]],X[t[2]]-X[t[0]]) for t in T];return N[0]@N[1]>0
    if not ok(ch) and ok(not ch):ch=not ch;w+=' -> doi vi lom'
    for t in(((0,1,2),(0,2,3)) if ch else ((0,1,3),(1,2,3))):tris.append(tuple(a+i for i in t));src.append(p)
    how[s,w]+=1;PT[PN[pt]][w]+=1
tris=np.array(tris);src=np.array(src);[print(k,v) for k,v in sorted(how.items())]
# khan: phap tuyen noi suy tu khan cu theo tam giac cheo ngan
g=R['M:khan_cu'];TT=[]
for i in range(len(g['lt'])):
    a=g['ls'][i]
    if g['lt'][i]==4:e=LOW['Cloth'].get(kk(fuv(g,i)));X=e[1] if e is not None else g['co'][fv(g,i)];X=g['co'][fv(g,i)];TT+=[(a,a+1,a+2),(a,a+2,a+3)] if pick(X) else [(a,a+1,a+3),(a+1,a+2,a+3)]
    else:TT.append((a,a+1,a+2))
TT=np.array(TT);U=np.dstack([g['uv'][TT],np.zeros((len(TT),3))]);ki=PN.index('khan');lp=np.where(np.repeat(pf==ki,SK['lt']))[0];mx=0
for l in lp:
    c=np.r_[SK['uv'][l],0];d,K=ptri(c,U);j=int(np.argmin(d));mx=max(mx,d[j]);v=K[j]@g['n'][TT[j]];n[l]=v/np.linalg.norm(v)
print('khan: UV xa nhat ngoai khan cu px2k %.3f'%(mx*2048),'doi phap tuyen do p50/95',np.degrees(np.arccos(np.clip((n[lp]*n0[lp]).sum(1),-1,1))).__array__().__class__.__name__,np.percentile(np.degrees(np.arccos(np.clip((n[lp]*n0[lp]).sum(1),-1,1))),[50,95]).round(1))
A=np.cross(SK['co'][SK['vi'][tris[:,1]]]-SK['co'][SK['vi'][tris[:,0]]],SK['co'][SK['vi'][tris[:,2]]]-SK['co'][SK['vi'][tris[:,0]]]);print('tam giac',len(tris),{o:int((sl[src]==i).sum()) for i,o in enumerate(ORDER)},'dien tich 0:',(np.linalg.norm(A,axis=1)<1e-12).sum())
np.savez('tri_plan.npz',tris=tris.astype('i4'),src=src.astype('i4'),n=n.astype('f4'))

for a,b in PT.items():
    if any('luoi cuoi' in w or 'nguon' in w or 'lom' in w for w in b):print(a,dict(b))
