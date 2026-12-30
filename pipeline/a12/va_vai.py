"""Hau ky T_Cloth: doc ban Painter xuat (tham so 1), ghi ban da chinh (tham so 2). Chi doi vung vai phi kim.
1 giam bao hoa ve gan concept, 2 nhat vet toi to san trong nep, 3 xoa vet loi nho cua bake. Vang va ren giu nguyen."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,json,numpy as np
from PIL import Image
A,B=[a.rstrip('/')+'/' for a in sys.argv[1:3]];BH,NEP=.66,.42
S=DVK+'/models/nhan-vat/nguon/Armor/Cloth_%s.png';r=lambda p:np.asarray(Image.open(p).convert('RGB'),'f4')/255;g=lambda p:np.asarray(Image.open(p).convert('L').resize((2048,2048),Image.BOX),'f4')/255
def bl(a,s):   # mo hop (2s+1), lap bien
    for ax in(0,1):
        p=np.pad(a,[(s+1,s) if k==ax else (0,0) for k in range(a.ndim)],'edge').astype('f8').cumsum(ax);n=p.shape[ax];a=((p.take(range(2*s+1,n),ax)-p.take(range(0,n-2*s-1),ax))/(2*s+1)).astype('f4')
    return a
bc,n,orm=[r(A+'T_Cloth_%s.png'%k) for k in('BC','N','ORM')];gold=np.maximum(np.maximum(orm[:,:,2],g(S%'gold')),0);lace=np.clip(g(S%'lace2')*1.5,0,1);w=np.clip(1-gold*1.6,0,1)
# 3. vet loi: danh sach da nhin xac nhan tren anh loc tan so cao (x, y, ban kinh x, y; o 2048)
VET=[(507, 671, 32, 13), (254, 666, 37, 5), (567, 495, 13, 23), (535, 527, 21, 13), (288, 929, 8, 8), (295, 1021, 15, 11), (1173, 963, 21, 17), (1308, 681, 11, 15), (1354, 653, 7, 8), (1443, 663, 9, 18), (1529, 739, 10, 23), (1528, 854, 12, 11), (1703, 904, 7, 17), (1144, 855, 7, 7), (1082, 678, 6, 13), (1270, 392, 6, 11), (1929, 991, 10, 12), (550, 1817, 28, 12), (1495, 1844, 25, 16), (1206, 1809, 18, 16), (1212, 1888, 13, 18), (307, 1666, 21, 12), (808, 1799, 21, 17), (1482, 1903, 14, 8), (1384, 1901, 12, 10), (1320, 1895, 16, 11), (1723, 1728, 19, 30), (1376, 1961, 19, 17)]
yy,xx=np.mgrid[0:2048,0:2048];v=np.zeros((2048,2048),'f4')
for x,y,a_,b_ in VET:v=np.maximum(v,np.clip((1.45-np.sqrt(((xx-x)/a_)**2+((yy-y)/b_)**2))/.45,0,1))
v=(v*np.clip(1-lace*1.5,0,1)*(gold<.05)).astype('f4');ngoai=(gold>.15)|(lace>.1)
# chi giu dung pixel xuoc (bien thien rat nhanh cua normal), no 3 px; dai nep chay qua khong bi dung toi
cao=np.abs(n-bl(n,3)).max(2)>.012
for ax in(0,1):cao=np.max([np.roll(cao,k,ax) for k in range(-3,4)],0)
v=v*cao;vet=v>0;ds=VET
def lap(a):   # noi suy Laplace tu vien vao trong vet, theo dung do doc xung quanh; khong dung toi ren, vang
    a=a.copy();goc=a.copy()
    for x,y,a_,b_ in VET:
        m=int(max(a_,b_)*1.45)+10;y0,y1,x0,x1=max(y-m,1),min(y+m,2047),max(x-m,1),min(x+m,2047);t=a[y0:y1,x0:x1];z=(v[y0:y1,x0:x1]>0)&~ngoai[y0:y1,x0:x1]
        if not z.any():continue
        t[z]=t[~z&~ngoai[y0:y1,x0:x1]].mean(0)
        for _ in range(1500):
            p=np.pad(t,((1,1),(1,1),(0,0)),'edge');t[z]=((p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4)[z]
    return np.where((v>0)[:,:,None]&~ngoai[:,:,None],a,goc)
n2=lap(n);o2=orm.copy();o2=np.where((w>.99)[:,:,None],lap(orm),orm);b2=bc
# 2. nep to san: dao nguoc mot phan lop phu mau 1F3260
c=np.array([0x1F,0x32,0x60],'f4')/255;f=np.clip(g(S%'fold'),0,.8)*(1-lace)*w;b2=b2+(NEP*f/(1-.85*f))[:,:,None]*(b2-c)*(b2.mean(2)>.3)[:,:,None]
b2=lap(b2)
# 1. bao hoa
Y=(b2*np.array([.3,.59,.11],'f4')).sum(2,keepdims=True);b2=bc*(1-w[:,:,None])+(Y+(b2-Y)*BH+np.array([.012,0,-.004],'f4'))*w[:,:,None]
for k_,a in(('BC',b2),('N',n2),('ORM',o2)):Image.fromarray(np.clip(np.rint(a*255),0,255).astype('u1')).save(B+'T_Cloth_%s.png'%k_)
q=(gold>.63);R=lambda x:np.clip(np.rint(x*255),0,255);print('vet loi',len(ds),ds);print('doi tren vien vang: BC',int((R(b2)!=R(bc))[q].sum()),'N',int((R(n2)!=R(n))[q].sum()),'| N doi %.2f%% pixel'%((R(n2)!=R(n)).any(2).mean()*100))
Image.fromarray((np.clip(np.dstack([bc.mean(2),vet,vet]),0,1)*255).astype('u1')).resize((1000,1000)).save(B+'_vet.jpg')
