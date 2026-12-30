# do troi mui chan tung lan cham dat tu khung.csv (moi khung, doc SAU khi khung tinh xong); tach khung khung lai
import csv,sys,numpy as np,json
R=list(csv.reader(open(sys.argv[1]))); h=R[0]; A=np.array(R[1:],float); c={n:i for i,n in enumerate(h)}; v=A[:,c['toc_do']]; t=A[:,c['t']]; dt=A[:,c['dt']]; out={}
for ten,lo,hi in (('di',178,182),('chay',318,322)):
    on=(v>lo)&(v<hi); idx=np.where(on)[0]; doan=np.split(idx,np.where(np.diff(idx)>1)[0]+1); doan=[d for d in doan if len(d) and t[d[-1]]-t[d[0]]>1.0]
    L=[]
    for d in doan:
        d=d[t[d]>t[d[0]]+.4]; san=min(A[d,c['ball_l_z']].min(),A[d,c['ball_r_z']].min())
        for b in 'lr':
            P=A[d][:,[c['ball_%s_%s'%(b,k)] for k in 'xyz']]; g=P[:,2]<san+1.0; i=0
            while i<len(d):
                if g[i]:
                    j=i
                    while j<len(d) and g[j]: j+=1
                    if i>0 and j<len(d): L.append(dict(chan=b,t=round(float(t[d[i]]),2),giay=round(float(t[d[j-1]]-t[d[i]]),3),khung=j-i,troi_cm=round(float(np.linalg.norm(P[i:j,:2]-P[i,:2],axis=1).max()),2),dt_max_ms=round(float(dt[d[i:j+1]].max())*1000,1)))
                    i=j
                else: i+=1
    q=np.array([x['troi_cm'] for x in L]); n=np.array([x['giay'] for x in L]); out[ten]=dict(buoc=len(L),trung_vi=round(float(np.median(q)),2) if len(q) else None,p90=round(float(np.percentile(q,90)),2) if len(q) else None,max=float(q.max()) if len(q) else None,dt_trung_vi_ms=round(float(np.median(dt[on]))*1000,1),dt_max_ms=round(float(dt[on].max())*1000,1) if on.any() else None,lan_cham=L)
    print(ten,{k:x for k,x in out[ten].items() if k!='lan_cham'}); [print('   ',x) for x in sorted(L,key=lambda x:-x['troi_cm'])[:6]]
json.dump(out,open(sys.argv[2],'w'),indent=1)
