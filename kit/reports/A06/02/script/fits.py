exec(open('tex.py',encoding='utf8').read().split('rows=[];MASK={}')[0])
O={}
for k in sorted(D):
    if not k.startswith('N:'):continue
    n=k[2:];d=D[k];q=find(n) if not n.startswith(('body','eye')) else None;T=(10,np.eye(3),np.array([-5e-05,.3062,.94973]))
    if q:
        g=low[q];_,t1=ras(d['uv'],d['tri'],1024*2,np.arange(len(d['tri'])));_,t0=ras(g['uv'],g['tri'],N,np.arange(len(g['tri'])));y,x,(P,)=attr(d,d['tri'],t1,[d['co'][d['vi']]]);yy,xx,(P0,)=attr(g,g['tri'],t0,[g['co'][g['vi']]]);J=np.full((N,N),-1);J[yy,xx]=np.arange(len(yy));j=J[y,x];ok=j>=0;a=P0[j[ok]];b=P[ok];w=np.ones(len(a),bool)
        for _ in range(4):K,R,t,_e=fit(a[w][::max(1,w.sum()//20000)],b[w][::max(1,w.sum()//20000)]);e=np.linalg.norm(K*(a@R.T)+t-b,axis=1);w=e<=max(np.percentile(e,60),1e-7)
        T=(K,R,t)
    v=d['co'] if not n.startswith('chains') and n!='chain_dress_3_low' else d['co'];s=max(1,len(v)//1500);O[n+'|q']=((v[::s]-T[2])@T[1])/T[0];O[n+'|low']=np.array(q or '')
np.savez('q.npz',**O)
