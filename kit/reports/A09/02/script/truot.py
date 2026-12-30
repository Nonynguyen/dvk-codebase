# mo phong lai dung phep do cua DVKTestDriver (nguong 1 cm quanh diem thap nhat cua ball_*) tren clip da giao
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import pickle,csv,numpy as np
G=DVK+'/'; 
for c,v,vc in (('Walk',180,161.8),('Run',320,254.7)):
    bn,D,P,_=pickle.load(open(G+'models/nhan-vat/fbx/Hair_xuong/Anim_v3/pkl/clip_AS_%s.pkl'%c,'rb')); n=len(P)-1; T=n/30
    for s in 'lr':
        q=P[:,bn.index('ball_'+s)]*100; z=q[:,2]; lo=min(P[:,bn.index('ball_l'),2].min(),P[:,bn.index('ball_r'),2].min())*100
        t=np.arange(0,T*vc/v*3,1/240); ph=(t*v/vc*30)%n; X=np.array([np.interp(ph,np.arange(n+1),q[:,k]) for k in range(3)]).T; X[:,1]-=v*t
        for th in (1.0,.5,.3):
            on=X[:,2]<lo+th; seg=[]; i=0
            while i<len(on):
                if on[i]:
                    j=i
                    while j<len(on) and on[j]: j+=1
                    seg.append((round(t[i]*v/vc*30%n,1),round((j-i)/240,3),round(float(np.linalg.norm(X[i:j,:2]-X[i,:2],axis=1).max()),1))); i=j
                else: i+=1
            print(c,s,'nguong',th,'thap nhat',round(lo,2),'doan (khung dau, giay, troi cm)',seg[1:5])
        print('  z tung khung',np.round(z-lo,1).tolist())
