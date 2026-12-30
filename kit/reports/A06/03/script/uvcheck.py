"""bang UV: chong, tran, mat do texel, khe giua dao. N=2048 moi slot."""
import numpy as np,csv,json,collections,time
from lib import *
D,_=load('tang.npz');N=2048;TEX={'ArmorUpper':2048,'ArmorLower':2048,'Cloth':2048,'PK':2048,'Head':4096,'Body':4096,'Eye':1024}
def ras(uv,tri,N,ids):
    """dem lop + chi so tam giac; tam pixel nam trong tam giac"""
    c=np.zeros((N,N),'i2');tid=np.full((N,N),-1,'i4');P=np.stack([uv[:,0]*N,(1-uv[:,1])*N],1).astype('f8')
    for k,t in zip(ids,tri):
        p=P[t];a=np.floor(p.min(0)-.5).astype(int).clip(0,N);b=np.ceil(p.max(0)+.5).astype(int).clip(0,N)
        if (b<=a).any():continue
        d=(p[1,0]-p[0,0])*(p[2,1]-p[0,1])-(p[2,0]-p[0,0])*(p[1,1]-p[0,1])
        if abs(d)<1e-9:continue
        x=np.arange(a[0],b[0])+.5;y=(np.arange(a[1],b[1])+.5)[:,None];u=((x-p[0,0])*(p[2,1]-p[0,1])-(p[2,0]-p[0,0])*(y-p[0,1]))/d;v=((p[1,0]-p[0,0])*(y-p[0,1])-(x-p[0,0])*(p[1,1]-p[0,1]))/d
        m=(u>1e-6)&(v>1e-6)&(u+v<1-1e-6)
        if m.any():c[a[1]:b[1],a[0]:b[0]]+=m;q=tid[a[1]:b[1],a[0]:b[0]];q[m]=k
    return c,tid
def dao(d,tri):
    key=np.unique(np.round(np.c_[d['uv'],np.zeros(len(d['uv']))][:, :2],6),axis=0,return_inverse=True)[1].ravel();p=list(range(key.max()+1))
    def f(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for t in tri:
        a,b,c=key[t];p[f(a)]=f(b);p[f(b)]=f(c)
    return np.array([f(key[t[0]]) for t in tri])
if __name__=='__main__':
    t0=time.time();rows=[];Sm={};cnt={s:{} for s in ORDER};summ=[];lab={s:np.full((N,N),-1,'i4') for s in ORDER};base=0;chong=[]
    for k in sorted(D):
        if not k.startswith('N:'):continue
        d=D[k];n=k[2:];X=d['co'][d['vi'][d['tri']]];U=d['uv'][d['tri']];A3=np.linalg.norm(np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]),axis=1)/2;e=U[:,1]-U[:,0];f=U[:,2]-U[:,0];Au=(e[:,0]*f[:,1]-e[:,1]*f[:,0])/2
        for mi,m in enumerate(d['mats']):
            q=d['mi']==mi;s=str(m);tr=d['tri'][q];c,tid=ras(d['uv'],tr,N,np.arange(len(tr)));cnt[s][n]=c;il=dao(d,tr);u=d['uv'][tr.ravel()];z=tid>=0;lab[s][z]=base+il[tid[z]];base+=il.max()+1
            T=TEX[s];g=A3[q]>1e-12;r=np.sqrt(np.abs(Au[q][g])/A3[q][g])*T/100;w=A3[q][g];o=np.argsort(r);cw=np.cumsum(w[o])/w.sum();pc=[r[o][np.searchsorted(cw,x)] for x in(.05,.5,.95)];avg=np.sqrt(np.abs(Au[q]).sum()/A3[q].sum())*T/100
            over=int((c>1).sum());vm=np.maximum(-u,u-1).max()
            rows.append(dict(object=n,slot=s,dinh=len(np.unique(d['vi'][tr])),tam_giac=len(tr),dao_uv=len(set(il)),umin=u[:,0].min(),vmin=u[:,1].min(),umax=u[:,0].max(),vmax=u[:,1].max(),tran_px_2k=round(max(0,float(vm))*N,2),tu_chong_px=over,phu_px=int((c>0).sum()),tam_giac_uv_suy_bien=int((abs(Au[q])<1e-10).sum()),uv_nguoc=int((Au[q]<-1e-10).sum()),uv_xuoi=int((Au[q]>1e-10).sum()),texture=T,texel_cm_tb=round(float(avg),2),texel_cm_p5=round(float(pc[0]),2),texel_cm_p50=round(float(pc[1]),2),texel_cm_p95=round(float(pc[2]),2),A3=float(A3[q].sum()),Au=float(np.abs(Au[q]).sum())))
    for s in ORDER:
        ns=list(cnt[s]);tot=sum((cnt[s][n]>0).astype('i2') for n in ns);full=sum(cnt[s].values())>0
        for i in range(len(ns)):
            for j in range(i):
                a=cnt[s][ns[i]]>0;b=cnt[s][ns[j]]>0;x=int((a&b).sum())
                if x:chong.append(dict(slot=s,loai='giua hai mesh',a=ns[j],b=ns[i],px_chong=x,px_a=int(b.sum()),px_b=int(a.sum())))
        for n in ns:
            x=int((cnt[s][n]>1).sum())
            if x:chong.append(dict(slot=s,loai='trong cung mesh',a=n,b=n,px_chong=x,px_a=int((cnt[s][n]>0).sum()),px_b=''))
        # khe giua cac dao khac nhau: no dan nhan
        L=lab[s].copy();gap=collections.Counter()
        for k in range(1,9):
            M=L.copy()
            for ax,sh in((0,1),(0,-1),(1,1),(1,-1)):
                r=np.roll(L,sh,ax);z=(M<0)&(r>=0);M[z]=r[z]
            cl=0
            for ax in(0,1):
                r=np.roll(M,1,ax);cl+=int(((M>=0)&(r>=0)&(M!=r)).sum())
            gap[k]=cl;L=M
        g0=0
        for ax in(0,1):r=np.roll(lab[s],1,ax);g0+=int(((lab[s]>=0)&(r>=0)&(lab[s]!=r)).sum())
        R=[r for r in rows if r['slot']==s];av=np.sqrt(sum(r['Au'] for r in R)/sum(r['A3'] for r in R))*TEX[s]/100;summ.append(dict(slot=s,mesh=len(R),tam_giac=sum(r['tam_giac'] for r in R),texture=TEX[s],phu_uv=round(float(full.mean()),4),texel_cm_tb=round(float(av),2),texel_cm_min_mesh=min(r['texel_cm_tb'] for r in R if r['Au']>0),texel_cm_max_mesh=max(r['texel_cm_tb'] for r in R),tam_giac_uv_suy_bien=sum(r['tam_giac_uv_suy_bien'] for r in R),tran_px_2k=max(r['tran_px_2k'] for r in R),cham_0px=g0,**{f'khe_duoi_{2*k}px':gap[k] for k in(1,2,4,8)}))
        print(summ[-1],flush=True)
    json.dump(dict(rows=rows,summ=summ,chong=chong),open('uv.json','w'),default=float)
    np.savez_compressed('lab.npz',**lab)
    for c in chong:
        if c['slot']!='PK':print(c)
    print('PK chong',len([c for c in chong if c['slot']=='PK']),[ (c['a'],c['px_chong'],c['px_a']) for c in chong if c['slot']=='PK' and c['loai'][0]=='t'])
    for r in rows:print(r['object'],r['slot'],r['tam_giac'],'dao',r['dao_uv'],'tran',r['tran_px_2k'],'deg',r['tam_giac_uv_suy_bien'],'+-',r['uv_xuoi'],r['uv_nguoc'],'tex/cm',r['texel_cm_tb'],r['texel_cm_p5'],r['texel_cm_p95'])
    print(time.time()-t0)
