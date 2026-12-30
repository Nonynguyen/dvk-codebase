exec(open('tex.py',encoding='utf8').read().split('rows=[];MASK={}')[0])
R,G=load('rig.npz');W=img(M+'Clothes/clothes_normalobj.png')/127.5-1;B=img(M+'Clothes/clothes_normal.png')/127.5-1;PM=img(POS['Cloth']);X=np.load('posfit_Cloth.npz')['X']
Q=np.array([[1,0,0],[0,0,-1],[0,1,0]],float);ang=lambda a,b:np.degrees(np.arccos(np.clip((nr(a)*nr(b)).sum(1),-1,1)))
g=low['clothes low.fbx/khan'];S=np.array([-5e-05,.3062,.94973]);kc=R['M:khan_cu'];f=D['N:khan_low']
def ev(nm,co,vi,n,uv,tri):
    d=dict(uv=uv,tri=tri);_,ti=ras(uv,tri,N,np.arange(len(tri)));y,x,(P,nn)=attr(d,tri,ti,[co[vi],n]);tru=nr(W[y,x])@Q.T;e=ang(nn,tru);pe=np.linalg.norm(np.c_[PM[y,x],np.ones(len(y))]@X-P,axis=1)*1000;print(nm,'phap tuyen luoi so high p50/95',np.percentile(e,[50,95]).round(2),'vi tri so map position mm',np.percentile(pe,[50,95]).round(1))
    im=np.zeros((N,N,3),'f4');im[y,x]=nr(nn);ip=np.zeros((N,N,3),'f4');ip[y,x]=P;return im,ip,ti>=0
a=ev('low da bake',10*g['co']+S,g['vi'],g['n'],g['uv'],g['tri']);b=ev('khan_cu (v003)',kc['co'],kc['vi'],kc['n'],kc['uv'],kc['tri']);c=ev('khan_v2 (cuoi)',f['co'],f['vi'],f['n'],f['uv'],f['tri'])
m=a[2]&b[2]&c[2]
for nm,p,q in(('khan_cu - low bake',b,a),('khan_v2 - khan_cu',c,b),('khan_v2 - low bake',c,a)):print(nm,'mm',np.percentile(np.linalg.norm(p[1]-q[1],axis=2)[m]*1000,[50,95,100]).round(2),'do',np.percentile(ang(p[0][m],q[0][m]),[50,95]).round(2))
# phap tuyen hinh hoc cua khan_v2
co=f['co'];T=f['vi'][f['tri']];fn=np.cross(co[T[:,1]]-co[T[:,0]],co[T[:,2]]-co[T[:,0]]);vn=np.zeros_like(co);[np.add.at(vn,T[:,i],fn) for i in range(3)];ev('khan_v2, neu dung phap tuyen hinh hoc',f['co'],f['vi'],nr(vn)[f['vi']],f['uv'],f['tri'])
# thu: phap tuyen khan_v2 lay dung tu goc mat khan_cu theo UV (khong bake lai)
_,ti=ras(f['uv'],f['tri'],N,np.arange(len(f['tri'])));y,x,(P,n1,t1,sg)=attr(f,f['tri'],ti,[f['co'][f['vi']],f['n'],f['t'],f['s'][:,None]]);ok=b[2][y,x];y,x,P,n1,t1,sg=[v[ok] for v in(y,x,P,n1,t1,sg)];tru=nr(W[y,x])@Q.T
for nm,n in(('dang dung',n1),('phap tuyen noi suy tu khan_cu',b[0][y,x])):
    n=nr(n);t=nr(t1-n*(t1*n).sum(1)[:,None]);bb=np.cross(n,t)*np.sign(sg);T=B[y,x];e=ang(t*T[:,:1]+bb*T[:,1:2]+n*T[:,2:],tru);print('KHAN',nm,'lech huong that p50/95/99',np.percentile(e,[50,95,99]).round(2),'px >10 do %.2f%%'%((e>10).mean()*100))
