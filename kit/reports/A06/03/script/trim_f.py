import numpy as np
def ptri(p,T):  # gan nhat tren moi tam giac: khoang cach + trong so
    a,b,c=T[:,0],T[:,1],T[:,2];ab=b-a;ac=c-a;ap=p-a;d1=(ab*ap).sum(1);d2=(ac*ap).sum(1);bp=p-b;d3=(ab*bp).sum(1);d4=(ac*bp).sum(1);cp=p-c;d5=(ab*cp).sum(1);d6=(ac*cp).sum(1)
    va=d3*d6-d5*d4;vb=d5*d2-d1*d6;vc=d1*d4-d3*d2;s=va+vb+vc;s=np.where(abs(s)<1e-30,1e-30,s);v=vb/s;w=vc/s
    def seg(o,e,q):return np.clip(((q-o)*e).sum(1)/np.maximum((e*e).sum(1),1e-30),0,1)
    C=[np.c_[1-v-w,v,w]];t=seg(a,ab,p);C.append(np.c_[1-t,t,0*t]);t=seg(a,ac,p);C.append(np.c_[1-t,0*t,t]);t=seg(b,c-b,p);C.append(np.c_[0*t,1-t,t])
    D=[np.where((k>=-1e-9).all(1),np.linalg.norm((k[:,:,None]*T).sum(1)-p,axis=1),9e9) for k in C];j=np.argmin(D,0);K=np.stack(C,1)[np.arange(len(T)),j];return np.min(D,0),K
