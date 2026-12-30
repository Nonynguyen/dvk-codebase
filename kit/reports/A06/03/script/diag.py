"""do cach chia tu giac luc bake: giai ma normal theo hai duong cheo, so voi map normalobj. -> diag_<set>.npz"""
import numpy as np,sys,json
from PIL import Image
from lib import *
from uvcheck import ras
Image.MAX_IMAGE_PIXELS=None
s=sys.argv[1];N=4096;M='E:/Model/Ghostblade fix new/02_GEO/Bake/Map/';D,_=load('tang.npz');L,_=load('lowface.npz');nr=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
NO={'ArmorUpper':('Armor/Armor upper/armor_normalobj.png','Armor/Armor upper/armor_normal_normal.png'),'ArmorLower':('Armor/Armor downper/armor downper_normal_normalobj.png','Armor/Armor downper/armor downper_normal.png'),'Cloth':('Clothes/clothes_normalobj.png','Clothes/clothes_normal.png'),'PK':('PK/PK_normalobj.png','PK/PK_normal.png')}
FS={'ArmorUpper':['armor upper low.fbx','giap mu ban tay 001 fix.fbx'],'ArmorLower':['armor downper low.fbx','giap mui chan fix.fbx'],'Cloth':['clothes low.fbx'],'PK':['PK low.fbx']}
im=lambda p:np.asarray(Image.open(M+p).convert('RGB').resize((N,N)) if Image.open(M+p).size[0]!=N else Image.open(M+p).convert('RGB'),'f4')/127.5-1
W=im(NO[s][0]);B=im(NO[s][1]);Q=np.array([[1,0,0],[0,0,-1],[0,1,0]],float);out={};tot={}
for k in sorted(L):
    f,n=k[2:].split('/');base=n.rsplit('.',1)[0] if n[-4:-3]=='.' else n
    if f not in FS[s] or (n=='giap_mu_ban_tay_001' and 'fix' not in f) or n in('giap_mui_chan','giap_xich','giap_canh_chim_ngoai','giap_canh_chim_02') or (s=='PK' and base not in('hand_low','Extract1','day_vai_deo_tay')):continue
    g=L[k];q=np.where(g['lt']==4)[0];C=g['ls'][q][:,None]+np.arange(4);uv=g['uv'];
    # tangent theo tam giac UV (trung binh theo goc = mikk gan dung): dung tangent mikk tu tang.npz qua khoa (uv, vi tri)
    t=[v for a,v in D.items() if a.startswith('B:'+f+'/') and (a.split('/')[-1]==n or a.split('/')[-1].split('.')[0]==base) and len(v['co'])==len(g['co'])]
    t=t[0];key={}
    for a in range(len(t['uv'])):key[(int(t['vi'][a]),*np.round(t['uv'][a],5))]=a
    J=np.array([key.get((int(g['vi'][a]),*np.round(uv[a],5)),-1) for a in range(len(uv))]);assert (J>=0).all(),(n,(J<0).sum())
    T=t['t'][J];S=t['s'][J];E=[]
    for tri in((0,1,2,0,2,3),(0,1,3,1,2,3)):
        TR=C[:,tri].reshape(-1,3);_,ti=ras(uv,TR,N,np.arange(len(TR)));y,x=np.where(ti>=0);tt=ti[y,x];P=np.stack([uv[:,0]*N,(1-uv[:,1])*N],1).astype('f8')[TR[tt]];e=P[:,1]-P[:,0];h=P[:,2]-P[:,0];r=np.c_[x+.5,y+.5]-P[:,0];dt=e[:,0]*h[:,1]-e[:,1]*h[:,0];u=(r[:,0]*h[:,1]-r[:,1]*h[:,0])/dt;v=(e[:,0]*r[:,1]-e[:,1]*r[:,0])/dt;w=np.c_[1-u-v,u,v][:,:,None]
        nn=nr((w*g['n'][TR[tt]]).sum(1));tg=(w*T[TR[tt]]).sum(1);tg=nr(tg-nn*(tg*nn).sum(1)[:,None]);bt=np.cross(nn,tg)*np.sign(S[TR[tt][:,0]])[:,None];b=B[y,x];w0=nr(tg*b[:,:1]+bt*b[:,1:2]+nn*b[:,2:]);tr=nr(W[y,x])@Q.T;a=np.degrees(np.arccos(np.clip((w0*tr).sum(1),-1,1)));a=np.minimum(a,15);id=tt//2;c=np.bincount(id,minlength=len(q));E.append((np.bincount(id,a,len(q))/np.maximum(c,1),c))
    e0,e1=E[0][0],E[1][0];c=np.minimum(E[0][1],E[1][1]);d=(np.abs(e0-e1)>.25)&(c>40)&(np.minimum(e0,e1)<2.5);X=g['co'][g['vi'][C]];l3=lambda a,b:np.linalg.norm(X[:,a]-X[:,b],axis=1);U=uv[C];lu=lambda a,b:np.linalg.norm(U[:,a]-U[:,b],axis=1);t02=e0<e1
    H={'0-2':np.ones(len(q),bool),'ngan 3D':l3(0,2)<=l3(1,3),'ngan UV':lu(0,2)<=lu(1,3)};lo=np.zeros(len(q),bool)
    a02={(int(p),*sorted(map(int,(x[0],x[2])))) for p,x in zip(q,C)}
    bl=np.zeros(len(g['lt']),bool)
    for p,tr in zip(g['tp'],g['tri']):
        if g['lt'][p]==4:
            o=set((tr-g['ls'][p]).tolist())
            if o in({0,1,2},{0,2,3}):bl[p]=True
    H['Blender']=bl[q];
    print(n,'tu giac',len(q),'phan dinh duoc',d.sum(),{a:'%.0f%%'%((b[d]==t02[d]).mean()*100) if d.any() else '-' for a,b in H.items()},'sai so TB 02 %.2f 13 %.2f chon %.2f'%(e0[c>0].mean(),e1[c>0].mean(),np.minimum(e0,e1)[c>0].mean()),flush=True)
    for a,b in H.items():z=tot.setdefault(a,[0,0]);z[0]+=int((b[d]==t02[d]).sum());z[1]+=int(d.sum())
    out[n+'|q']=q;out[n+'|e0']=e0;out[n+'|e1']=e1;out[n+'|c']=c;out[n+'|uv']=U;out[n+'|co']=X
print('TONG',s,{a:'%d/%d'%tuple(b) for a,b in tot.items()});np.savez('diag_%s.npz'%s,**out)
