"""Đóng gói nền, mặt nạ nhân vật và đường lửa dựng trong không gian 3D: nen.js. python dong_goi2.py [nhanh]: chỉ tính lại đường lửa.
Mức lực đòn 4: dong_goi2.py 3:cu | 5:manh | 6:rat -> luc_<mức>_<góc>.js, chỉ chứa khung từ lúc vào đòn 4 (S0)"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import re,json,base64,io,sys,math
import numpy as np
from PIL import Image,ImageFilter,ImageChops
from concurrent.futures import ThreadPoolExecutor
D=DVK+'/kit/reports/FX_HEAVY/'; nhanh='nhanh' in sys.argv; BO,MUC=next((x.split(':') for x in sys.argv[1:] if ':' in x),('4','vua')); S0=505; cu=json.loads(open(D+'mockup_lua/nen.js').read()[len('window.NEN='):-1]) if nhanh else {}; out={}
def khung(v,i):
    im,tr=(Image.open(D+f'{k}_{TEN[v]}/khung/MovieFrame{i:05d}.png').convert('RGB') for k in ('Nen'+BO,'Trong'+BO)); d=ImageChops.difference(im,tr); r,g,b=d.split()
    m=ImageChops.lighter(ImageChops.lighter(r,g),b).point(lambda x:255 if x>16 else 0).filter(ImageFilter.MedianFilter(3)).resize((960,540),Image.BILINEAR)
    for f,n in ((ImageFilter.MaxFilter,5),(ImageFilter.MinFilter,8),(ImageFilter.MaxFilter,3)):
        for _ in range(n): m=m.filter(f(3))
    m=m.filter(ImageFilter.GaussianBlur(.9)); o=[]
    r,g,b=Image.open(D+f'Kiem{BO}_{TEN[v]}/khung/MovieFrame{i:05d}.png').convert('RGB').split(); k=ImageChops.subtract(g,ImageChops.lighter(r,b)).point(lambda x:max(0,min(255,int((x-14)*3.2)))).resize((960,540),Image.LANCZOS)
    for x,q in ((im.resize((960,540),Image.LANCZOS),80),(m,70),(k,82)): B=io.BytesIO(); x.save(B,'JPEG',quality=q); o.append(base64.b64encode(B.getvalue()).decode())
    return o
V3=lambda s:np.array([float(x) for x in s.split(',')])
def ma(rot):
    p,y,r=np.radians(rot); cp,sp,cy,sy,cr,sr=math.cos(p),math.sin(p),math.cos(y),math.sin(y),math.cos(r),math.sin(r)
    return np.array([[cp*cy,cp*sy,sp],[sr*sp*cy-cr*sy,sr*sp*sy+cr*cy,-sr*cp],[-(cr*sp*cy+sr*sy),cy*sr-cr*sp*sy,cr*cp]])
def chieu(P,c):  # -> x, y, sâu, xa
    q=c['M']@(P-c['O']); z=max(q[0],40.); f=640/math.tan(math.radians(c['fov'])/2); return 640+f*q[1]/z,360-f*q[2]/z,q[0],float(np.linalg.norm(P-c['O']))
def vong(W,C,F):
    """Đòn 2: vòng tròn quanh người, nghiêng: phía trước cao, phía sau thấp."""
    T=W[:,4:7]; d=T-C; a=np.unwrap(np.arctan2(d[:,1],d[:,0])); s=np.sign(a[-1]-a[0]); r=np.hypot(d[:,0],d[:,1])
    A0=a[0]; R=VONG['r']; tong=math.radians(VONG['goc']); P=[]
    fa=math.atan2(F[1],F[0]); 
    for u in np.linspace(0,1,41):
        g=A0+s*tong*u; h=np.array([math.cos(g),math.sin(g),0]); z=C[2]+VONG['cao']+VONG['nghieng']*math.cos(g-fa)
        t=C+h*R; t[2]=z; b=C+h*(R-VONG['day']); b[2]=z-VONG['nghieng']*math.cos(g-fa)*VONG['day']/R; P.append([u,*b,*t])
    return np.array(P)
VONG=dict(r=162.,goc=352.,cao=26.,nghieng=12.,day=80.)
DAM=dict(dai=720.,lui=6.,rong=17.)
TEN=dict(sau='ben',ben='sau')  # tên thư mục chụp bị ngược
F0=None  # hướng mặt nhân vật, lấy từ camera sau lưng
for v in ('sau','ben'):
    log=open(D+f'Nen{BO}_{TEN[v]}/log.txt',encoding='utf8',errors='ignore').read(); S={}; CAM={}; FW={}
    for m in re.finditer(r'FXCAM\|(\d+)\|(\S+)',log):
        q=m[2].split('|'); CAM[int(m[1])]=dict(O=V3(q[0]),M=ma(V3(q[1])),fov=float(q[2]),C=V3(q[3]),B=V3(q[4]),T=V3(q[5]))
    for m in re.finditer(r'FXW\|(\d+)\|(\w+)\|(\S+)',log): FW.setdefault(m[2],(int(m[1]),np.array([[float(x) for x in p.split(',')] for p in m[3].split(';') if p])))
    for m in re.finditer(r'FXPLATE\|(\d+)\|(\w+)\|([\d.]+)\|([\d.]+)\|(\S+)',log): S.setdefault(m[2],[]).append((int(m[1]),float(m[3]),float(m[4]),m[5]))
    a=min(x[0][0] for x in S.values())-22; b=max(x[-1][0] for x in S.values())+44; don=[]
    # kiểm phép chiếu với số của UE
    k,x=next(iter(S.items())); f0,W0=FW[k]; ue=[r for r in x if r[0]==f0][0][3].split(';')[0:-1]; e=max(math.hypot(chieu(w[4:7],CAM[f0])[0]-float(u.split(',')[3]),chieu(w[4:7],CAM[f0])[1]-float(u.split(',')[4])) for w,u in zip(W0,ue)); print(v,'lech chieu toi da %.2f px'%e)
    for ten,x in S.items():
        f0,W=FW[ten]; c=CAM[f0]; n=[r[1] for r in x]; kh=[]; dam=ten=='AS_Light4'
        tr=(c['T']-c['B']); 
        if v=='sau': F0=c['M'][0]*[1,1,0]; F0=F0/np.linalg.norm(F0)
        F=F0
        if ten=='AS_Light2': W=vong(W,c['C'],F)
        if dam:
            u0=tr/np.linalg.norm(tr); P=[]
            for u in np.linspace(0,1,25):
                p=c['B']+u0*(-DAM['lui']+DAM['dai']*u); sd=np.cross(u0,p-c['O']); sd/=np.linalg.norm(sd); w=DAM['rong']*(.35+.65*math.sin(math.pi*min(1,u**.6*.95+.05))**.8)
                P.append([u,*(p-sd*w),*(p+sd*w)])
            W=np.array(P); print(v,'huong kiem',u0.round(2),'truoc',F.round(2))
        for i,(fr,U,age,_) in enumerate(x):
            cc=CAM[fr]; P=[]; sau=(cc['M']@(cc['C']-cc['O']))[0]
            if dam: U=min(1.,((fr-x[0][0]+.4)/7.)**1.1)
            if ten=='AS_Light2': U=min(1.,U if U<.9 else .9+.1*(i-next(j for j,z in enumerate(n) if z>=.9))/3)
            Q=[(chieu(w[1:4],cc),chieu(w[4:7],cc)) for w in W]; mid=(W[:,1:4]+W[:,4:7])/2 if dam else W[:,4:7]
            for j,w in enumerate(W):
                B,T=Q[j]; j0,j1=max(0,j-1),min(len(W)-1,j+1); wl=np.linalg.norm(mid[j1]-mid[j0]) or 1; A,Z=chieu(mid[j0],cc),chieu(mid[j1],cc); m=chieu(mid[j],cc)
                fs=min(1.,math.hypot(Z[0]-A[0],Z[1]-A[1])/(wl*640/max(m[2],60)))
                P.append([round(float(w[0]),4),*(round(max(-2500,min(3800,q)),1) for q in (B[0],B[1],T[0],T[1])),round(max(m[3],110)),1 if m[2]>sau+(6 if not dam else -40) else 0,round(fs,2)])
            kh.append([fr,round(U,4),age,P])
        don.append(dict(ten=ten,kh=kh,**({'thang':1} if dam else {})))
    # máy quay và lưỡi kiếm từng khung (thế giới), để trang tự chiếu lửa bám kiếm: O3, M9, tiêu cự px, gốc lưỡi 3, mũi 3, tâm người 3
    cam=[[round(float(z),q) for z,q in [*((z,1) for z in c['O']),*((z,5) for z in c['M'].ravel()),(640/math.tan(math.radians(c['fov'])/2),1),*((z,1) for k in 'BTC' for z in c[k])]] for c in (CAM[i] for i in range(a-30,b+1))]
    if nhanh: fr,mn,mk=(cu[v][q] for q in ('fr','mn','mk'))
    else:
        with ThreadPoolExecutor(8) as X: Z=list(X.map(lambda i:khung(v,i),range(a if MUC=='vua' else S0,b+1)))
        fr,mn,mk=([z[q] for z in Z] for q in range(3))
    # khung nén lấy đà và khung khựng của đòn 4, để trang co giãn thời gian
    d4=next(d for d in don if d['ten']=='AS_Light4')['kh'][0][0]; yen=[i for i in range(d4+3,d4+20) if np.linalg.norm(CAM[i]['T']-CAM[i-1]['T'])<.05]; giu=[yen[0],next(i for i in range(yen[0],b) if i not in yen)]; nen=[d4-(6 if MUC=='cu' else 12),d4]; print(v,'nen',nen,'giu',giu,'nguoi di %.1f cm'%np.linalg.norm(CAM[620]['C']-CAM[S0]['C']))
    out[v]=dict(s=S0,nen=nen,giu=giu,a=a,b=b,don=don,cam=cam,ca=a-30,fr=fr,mn=mn,mk=mk); print(v,a,b,[(d['ten'],d['kh'][0][0]-a,len(d['kh'])) for d in don])
if MUC!='vua':
    for v in out: open(D+f'mockup_lua/luc_{MUC}_{v}.js','w').write('window.LUC4='+json.dumps(out[v],separators=(',',':'))+';')
else: open(D+'mockup_lua/nen.js','w').write('window.NEN='+json.dumps(out,separators=(',',':'))+';')
