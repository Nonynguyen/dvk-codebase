import numpy as np,collections,csv
from lib import *
R,G=load('rig.npz');SK=R['SK'];PN=[str(x) for x in G['part_names']]
def ptri(p,T):  # gan nhat tren moi tam giac: khoang cach + trong so
    a,b,c=T[:,0],T[:,1],T[:,2];ab=b-a;ac=c-a;ap=p-a;d1=(ab*ap).sum(1);d2=(ac*ap).sum(1);bp=p-b;d3=(ab*bp).sum(1);d4=(ac*bp).sum(1);cp=p-c;d5=(ab*cp).sum(1);d6=(ac*cp).sum(1)
    va=d3*d6-d5*d4;vb=d5*d2-d1*d6;vc=d1*d4-d3*d2;s=va+vb+vc;s=np.where(abs(s)<1e-30,1e-30,s);v=vb/s;w=vc/s
    def seg(o,e,q):return np.clip(((q-o)*e).sum(1)/np.maximum((e*e).sum(1),1e-30),0,1)
    C=[np.c_[1-v-w,v,w]];t=seg(a,ab,p);C.append(np.c_[1-t,t,0*t]);t=seg(a,ac,p);C.append(np.c_[1-t,0*t,t]);t=seg(b,c-b,p);C.append(np.c_[0*t,1-t,t])
    D=[np.where((k>=-1e-9).all(1),np.linalg.norm((k[:,:,None]*T).sum(1)-p,axis=1),9e9) for k in C];j=np.argmin(D,0);K=np.stack(C,1)[np.arange(len(T)),j];return np.min(D,0),K
pf=SK['part'][SK['vi'][SK['ls']]];out=[]
for n in('mieng_vai_tay','armor_dress','dress'):
    g=R['M:'+n+'_goc'];p=R['P:'+n];T3=g['co'][g['vi'][g['tri']]];TU=g['uv'][g['tri']];P=p['co'][p['vi'][p['tri']]];U=p['uv'][p['tri']]
    cr=lambda q:(q[:,1,0]-q[:,0,0])*(q[:,2,1]-q[:,0,1])-(q[:,1,1]-q[:,0,1])*(q[:,2,0]-q[:,0,0]);deg0=abs(cr(TU))<1e-10;deg=abs(cr(U))<1e-10
    base=np.where(pf==PN.index(n))[0];assert (SK['vi'][SK['ls'][base[0]]:SK['ls'][base[0]]+4] - fv(p,0)[:4]).std()==0
    N=np.cross(T3[:,1]-T3[:,0],T3[:,2]-T3[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    U3=np.dstack([TU,np.zeros(TU.shape[:2])]);W=[(1,0,0),(0,1,0),(0,0,1),(.5,.5,0),(0,.5,.5),(.5,0,.5),(1/3,1/3,1/3)];cnt=collections.Counter();rows=[]
    for i in range(len(P)):
        cu=np.r_[U[i].mean(0),0];d,_=ptri(P[i].mean(0),T3)
        if deg[i]:
            c=np.where(deg0)[0];e=sum(ptri(q,T3[c])[0] for q in P[i]);k=c[int(np.argmin(e))]
        else:du,_=ptri(cu,U3);du[deg0]=9;k=int(np.argmin(du));assert du[k]<1e-5
        f=g['tp'][k];ks=np.where(g['tp']==f)[0];e=0;px=0
        for w in W:
            w=np.array(w);pp=w@P[i];uu=np.r_[w@U[i],0]
            if deg[i]:dd,K=ptri(pp,T3[ks]);e=max(e,dd.min()*1000)
            else:
                dd,K=ptri(uu,U3[ks]);j=int(np.argmin(dd));e=max(e,np.linalg.norm(K[j]@T3[ks[j]]-pp)*1000)
        j=int(np.argmin(d));dd,K=ptri(P[i].mean(0),T3[j:j+1]);jump=np.linalg.norm(K[0]@TU[j]-U[i].mean(0))*2048;gan=g['tp'][j]
        cnt[(jump>1,gan==f)]+=1;rows.append((i,base[p['tp'][i]],int(f),int(gan),round(float(e),3),round(float(jump),1),round(float(d[j]*1000),3),bool(deg[i]),float(N[k]@(np.cross(P[i][1]-P[i][0],P[i][2]-P[i][0])/ (np.linalg.norm(np.cross(P[i][1]-P[i][0],P[i][2]-P[i][0]))+1e-12)))))
    e=np.array([r[4] for r in rows]);jm=np.array([r[5] for r in rows]);print('==',n,len(P),'lech that p50/95/max',np.percentile(e,[50,95,100]).round(3),'>0.5mm:',(e>.5).sum(),'UV suy bien goc/moi',deg0.sum(),deg.sum(),'| kieu cu: nhay UV >1px',(jm>1).sum(),'>20px',(jm>20).sum(),'>100px',(jm>100).sum(),'goc phap tuyen min',min(r[8] for r in rows))
    x=[r for r in rows if r[5]>20]
    for r in x[:40]:print('   ',r)
    np.save('rows_%s.npy'%n,np.array(rows,dtype='f8'))
