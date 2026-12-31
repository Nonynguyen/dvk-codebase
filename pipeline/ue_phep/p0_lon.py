"""Tai nguyen cho hai chieu lon: audio/phep/SFX_Loc_01, SFX_SetLon_Tu_01, SFX_SetLon_Ban_01..02 va vfx/phep/T_PhepNhieu.png (nhieu 128x128x128, 16x8 o).
uv run --with numpy --with scipy --with pillow python pipeline/ue_phep/p0_lon.py"""
import os,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from PIL import Image
D=os.path.abspath(__file__)
while not os.path.exists(D+'/.dvk_root'): D=os.path.dirname(D)
SR=48000; A=D+'/audio/phep/'
L=lambda x,a,k='lowpass',n=2: sosfilt(butter(n,a,k,fs=SR,output='sos'),x)
E=lambda t,k,a=.0004: np.exp(-t*k)*np.minimum(1,t/a)
quet=lambda t,f0,f1,k: np.sin(2*np.pi*(f1*t+(f0-f1)*(1-np.exp(-k*t))/k))
def ret(g,n,bd,dai,f0,lo,hi,rung=.35):      # rẹt: tia ho quang dong ngat khong deu
    y=np.zeros(n); T=bd
    while T<bd+dai:
        i=int(T*SR); m=int(g.uniform(.0016,.0045)*SR)
        if i+m>=n: break
        q=np.arange(m)/m; y[i:i+m]+=g.standard_normal(m)*np.exp(-q*4.5)*g.uniform(.45,1)*(1-.55*(T-bd)/dai); T+=max(.0018,g.normal(1,rung)/f0)
    return L(L(y,lo,'highpass'),hi)
def vang(x,g,muc,tre,cat,hp,duoi):          # vang: tieng doi mo dan + duoi ngan, hai kenh
    n=len(x); o=[]
    for k in(0,1):
        z=x.copy()
        for j,d in enumerate(tre): m=int((d+.008*k)*SR); z[m:]+=muc*.62**j*L(x,cat/(1+.35*j))[:-m]
        tt=np.arange(int(duoi*SR))/SR; z+=muc*.7*fftconvolve(x,L(g.standard_normal(len(tt))*np.exp(-tt*5/duoi),cat))[:n]/np.sqrt(len(tt))*5; o.append(z)
    return sosfilt(butter(2,hp,'highpass',fs=SR,output='sos'),np.stack(o,1),axis=0)
def ghi(ten,x,rms):
    m=int(.08*SR); x[-m:]*=np.linspace(1,0,m)[:,None]; e=np.sqrt(np.convolve((x**2).mean(1),np.ones(2400)/2400,'same').max()); x=x/max(e/rms,np.abs(x).max()/.95); assert np.isfinite(x).all()
    wavfile.write(A+ten+'.wav',SR,(x*32767).astype(np.int16)); print(ten,round(len(x)/SR,2),'s dinh',round(float(np.abs(x).max()),2))
def ho(g,t,f,lo,hi): p=(np.cumsum(f+9*np.interp(t,np.linspace(0,t[-1],int(t[-1]*60)+2),g.standard_normal(int(t[-1]*60)+2)))/SR)%1; return np.exp(-p*14)*L(g.standard_normal(len(t)),(lo,hi),'bandpass')
# set lon: cung ho voi "am 5", to hon, keo dai theo tia 0,75 s, no kho o cuoi, khong ren nhu sam
for s in(1,2):
    g=np.random.default_rng(40+s); t=np.arange(int(2.3*SR))/SR; n=len(t); w=g.standard_normal(n); giu=np.where(t<.75,1,np.exp(-(t-.75)*16))*np.minimum(1,t/.002)
    x=2.4*(1.5*L(w,2200,'highpass')*E(t,60)+.9*quet(t,6500,500,60)*E(t,40))+2.4*ho(g,t,np.full(n,96.),380,4200)*giu*(.75+.25*np.sin(2*np.pi*13*t))+1.7*ret(g,n,.0,.8,150,500,7000,.5)+1.0*ret(g,n,.85,.55,70,900,7000,.8)*np.exp(-np.maximum(0,t-.85)*4)
    x+=2.6*L(g.standard_normal(n),(110,900),'bandpass')*E(t,15,.002)+1.1*quet(t,210,62,30)*E(t,13)
    ghi('SFX_SetLon_Ban_%02d'%s,vang(np.tanh(1.7*x),g,.40,(.12,.26,.43,.66),2800,75,.7),.27)
g=np.random.default_rng(50); t=np.arange(int(1.05*SR))/SR; n=len(t); u=np.clip(t/.89,0,1); k=u**1.4*np.where(t<.89,1,np.exp(-(t-.89)*40))
ghi('SFX_SetLon_Tu_01',vang(np.tanh(1.6*(1.5*ho(g,t,70+80*u,500,5000)*k+sum(ret(g,n,b,.10,150+150*b,900,8000,.6)*(.4+b) for b in(.05,.2,.33,.45,.56,.66,.75,.82)))),g,.25,(.09,.17),3500,150,.25),.15)
# loc: gam gio day, xoay ~1,1 vong/giay; tu 0,94 s, giu toi 4,9 s, tan toi 6,4 s
g=np.random.default_rng(60); t=np.arange(int(6.5*SR))/SR; n=len(t); o=[]
bao=np.interp(t,[0,.3,.90,.98,1.5,4.9,6.4],[0,.16,.30,1,.86,.80,0]); xoay=2*np.pi*np.cumsum(np.interp(t,[0,.9,1.4,5,6.5],[.7,1.6,1.25,1.1,.5]))/SR; luon=1+.35*np.interp(t,np.linspace(0,6.5,26),g.standard_normal(26))
W=[g.standard_normal(n) for _ in range(5)]
for c in(0,1):
    q=xoay+c*1.5; x=2.6*L(W[0]*.8+W[1+c]*.6,(45,190),'bandpass')*(1+.25*np.sin(q))+2.2*L(W[0]*.6+W[1+c]*.8,(190,620),'bandpass')*(.75+.5*np.sin(q+.5))*luon+1.25*L(W[3+c],(620,1900),'bandpass')*(.55+.5*np.sin(q+1.1))**2+.45*L(W[1+c],3200,'highpass')*(.4+.5*np.sin(q+1.4))**2
    x+=2.2*np.where(t>.92,L(W[3],(90,1500),'bandpass')*np.exp(-np.maximum(0,t-.94)*7),0); o.append(np.tanh(.8*x*bao))
ghi('SFX_Loc_01',np.stack(o,1),.22)
# loc set: van tieng gio do, them ho quang re lien tuc va cac dot ret ngau nhien; game tu tat dan
g=np.random.default_rng(70); t=np.arange(int(8.2*SR))/SR; n=len(t); q=2*np.pi*1.15*t; W=[g.standard_normal(n) for _ in range(4)]; o=[]; bao=np.minimum(1,t/.15)*np.interp(t,[0,6.6,8.2],[1,1,0])
dien=1.5*ho(g,t,np.full(n,88.),420,4200)*np.clip(.45+.55*np.interp(t,np.linspace(0,8.2,50),g.standard_normal(50)),.08,1.3)+2.2*np.where(t<.8,1,0)*ho(g,t,np.full(n,100.),400,5000)*np.exp(-t*3)
for b in np.cumsum(g.uniform(.12,.42,40)):
    if b<7.4: dien+=g.uniform(.8,1.9)*ret(g,n,b,g.uniform(.05,.2),g.uniform(130,230),700,8000,.5)
dien=vang(np.tanh(1.2*dien),g,.38,(.11,.24,.40),3000,120,.5)
for c in(0,1): x=1.9*L(W[0]*.8+W[1+c]*.6,(50,200),'bandpass')*(1+.25*np.sin(q+c*1.5))+1.7*L(W[0]*.6+W[1+c]*.8,(200,650),'bandpass')*(.75+.5*np.sin(q+.5+c*1.5)); o.append((np.tanh(.8*x)*.55+dien[:,c]*.8)*bao)
ghi('SFX_LocSet_01',np.stack(o,1),.24)
# nhieu lap 3 chieu: R = 4 bac, G = 2 bac; 8 o co ban moi canh
N=128; rng=np.random.default_rng(9)
def perlin(c):
    G=rng.standard_normal((c,c,c,3)); G/=np.linalg.norm(G,axis=-1,keepdims=True); p=(np.arange(N)+.5)*c/N; i=p.astype(int); f=p-i; s=f*f*f*(f*(f*6-15)+10); out=np.zeros((N,N,N),np.float32)
    for a in(0,1):
        for b in(0,1):
            for d in(0,1):
                q=G[np.ix_((i+a)%c,(i+b)%c,(i+d)%c)]; v=q[...,0]*(f-a)[:,None,None]+q[...,1]*(f-b)[None,:,None]+q[...,2]*(f-d)[None,None,:]
                out+=v*(s if a else 1-s)[:,None,None]*(s if b else 1-s)[None,:,None]*(s if d else 1-s)[None,None,:]
    return out
P=[perlin(c) for c in(8,16,32,64)]; chuan=lambda x: np.clip(.5+(x-x.mean())/x.std()*.125,0,1)
R=chuan(sum(p*.6**i for i,p in enumerate(P))); Gx=chuan(P[0]+.5*P[1]); im=np.zeros((N*8,N*16,3),np.uint8)
for z in range(N): y,x=z//16*N,z%16*N; im[y:y+N,x:x+N,0]=R[z]*255; im[y:y+N,x:x+N,1]=Gx[z]*255
Image.fromarray(im).save(D+'/vfx/phep/T_PhepNhieu.png'); print('nhieu',im.shape,'lech mep',round(float(np.abs(R[0]-R[-1]).mean()),3),'trong',round(float(np.abs(R[1]-R[0]).mean()),3))
