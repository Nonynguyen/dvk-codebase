"""1) huong normal sau khi giai ma tren luoi cuoi so voi huong that cua high (map normalobj). 2) vi tri tuyet doi tung mesh so voi low da bake. 3) canh chim."""
import numpy as np,json
exec(open('tex.py',encoding='utf8').read().split("rows=[];MASK={}")[0])
NO={'ArmorUpper':(M+'Armor/Armor upper/armor_normalobj.png',M+'Armor/Armor upper/armor_normal_normal.png'),'ArmorLower':(M+'Armor/Armor downper/armor downper_normal_normalobj.png',M+'Armor/Armor downper/armor downper_normal.png'),'Cloth':(M+'Clothes/clothes_normalobj.png',M+'Clothes/clothes_normal.png'),'PK':(M+'PK/PK_normalobj.png',M+'PK/PK_normal.png'),'Head':(M+'Body/body_head_normalobj.png',M+'Body/body_head_normal.png'),'Body':(M+'Body/body_body1_normalobj.png',M+'Body/body_body1_normal.png')}
out={};ang=lambda a,b:np.degrees(np.arccos(np.clip((nr(a)*nr(b)).sum(1),-1,1)))
def dec(n,t,sg,T,det=1):n=nr(n);t=nr(t-n*(t*n).sum(1)[:,None]);b=np.cross(n,t)*np.sign(sg)*det;return nr(t*T[:,:1]+b*T[:,1:2]+n*T[:,2:])
G0=None
for s in('ArmorUpper','ArmorLower','Cloth','PK','Head','Body'):
    W=img(NO[s][0])/127.5-1;B=img(NO[s][1])/127.5-1;TN=img((KN if s not in('Head','Body') else SKN)+'T_%s_N.png'%s)/127.5-1;TN[...,1]*=-1;acc=[]
    for k in sorted(D):
        if not k.startswith('N:') or s not in D[k]['mats']:continue
        d=D[k];n=k[2:];tr=d['tri'][d['mi']==list(d['mats']).index(s)];_,tid=ras(d['uv'],tr,N,np.arange(len(tr)))
        if not (tid>=0).any():continue
        y,x,(P,n1,t1,sg)=attr(d,tr,tid,[d['co'][d['vi']],d['n'],d['t'],d['s'][:,None]]);q=find(n) if s not in('Head','Body') else None;Rr=np.eye(3)
        if q:
            g=low[q];_,tg=ras(g['uv'],g['tri'],N,np.arange(len(g['tri'])));yy,xx,(P0,n0,t0,s0)=attr(g,g['tri'],tg,[g['co'][g['vi']],g['n'],g['t'],g['s'][:,None]]);id0=np.full((N,N),-1);id0[yy,xx]=np.arange(len(yy));j=id0[y,x];ok=j>=0;y,x,P,n1,t1,sg=[v[ok] for v in(y,x,P,n1,t1,sg)];j=j[ok];a=P0[j];w=np.ones(len(a),bool)
            for _ in range(4):K,Rr,tt,_e=fit(a[w][::max(1,w.sum()//20000)],P[w][::max(1,w.sum()//20000)]);e=np.linalg.norm(K*(a@Rr.T)+tt-P,axis=1);w=e<=max(np.percentile(e,60),1e-7)
            c=P[w].mean(0);c0=a[w].mean(0);base=dec(n0[j]@Rr.T,t0[j]@Rr.T,s0[j],B[y,x],np.linalg.det(Rr))
        else:c=c0=None;base=None
        acc.append((n,y,x,dec(n1,t1,sg,B[y,x]),dec(n1,t1,sg,TN[y,x]),base,Rr,c,c0,W[y,x]))
    # truc cua normalobj: xoay tu he low (truoc khi guong/doi)
    if s in('Head','Body'):A=np.vstack([z[3][::9] for z in acc]);C=np.vstack([z[9][::9] for z in acc])
    else:A=np.vstack([(z[5]@z[6])[::9] for z in acc if not z[0].startswith('chain') and z[0] not in('giap_canh_chim_ngoai_low','giap_xich_low')]);C=np.vstack([z[9][::9] for z in acc if not z[0].startswith('chain') and z[0] not in('giap_canh_chim_ngoai_low','giap_xich_low')])
    U,_,V=np.linalg.svd(nr(A).T@nr(C));Q=U@V;print('=====',s,'truc normalobj',Q.round(2).tolist())
    for n,y,x,fin,tex,base,Rr,c,c0,Wv in acc:
        tru=nr(Wv)@Q.T@Rr.T;e=ang(fin,tru);r=dict(object=n,slot=s,huong_that_p50=round(float(np.median(e)),2),huong_that_p95=round(float(np.percentile(e,95)),2),tex_dung_p50=round(float(np.median(ang(tex,tru))),2),tex_dung_p95=round(float(np.percentile(ang(tex,tru),95)),2))
        if base is not None:b=ang(base,tru);r['low_goc_p50'],r['low_goc_p95']=round(float(np.median(b)),2),round(float(np.percentile(b,95)),2);r['dat']=(c-10*c0@np.eye(3)).round(5).tolist()
        r['N_bake_phang_pct']=round(float((np.abs(B[y,x][:,:2]).max(1)<.03).mean()*100),1);r['N_xuat_phang_pct']=round(float((np.abs(TN[y,x][:,:2]).max(1)<.03).mean()*100),1)
        out[n+'|'+s]=r;print(r)
        if n in('khan_low','dress_low','armor_dress_low'):im=np.zeros((N,N),'f4');im[y,x]=e;np.save('tr_%s.npy'%n,im);im=np.zeros((N,N),'f4');im[y,x]=b;np.save('tr0_%s.npy'%n,im)
json.dump(out,open('tex2.json','w'),default=float)
# canh chim: ngoai co cung hinh voi trong khong (khop theo UV tung nua)
t=D['N:giap_canh_chim__trong_low'];o=D['N:giap_canh_chim_ngoai_low'];_,tt_=ras(t['uv'],t['tri'],N,np.arange(len(t['tri'])));y,x,(Pt,)=attr(t,t['tri'],tt_,[t['co'][t['vi']]]);I=np.full((N,N),-1);I[y,x]=np.arange(len(y));e1=o['uv'][o['tri']];Au=(e1[:,1,0]-e1[:,0,0])*(e1[:,2,1]-e1[:,0,1])-(e1[:,1,1]-e1[:,0,1])*(e1[:,2,0]-e1[:,0,0]);xt=t['co'][t['vi'][t['tri']]].mean(1)[:,0]
print('trong: tam giac x<0 / x>0',(xt<0).sum(),(xt>0).sum())
for sg in(1,-1):
    tr=o['tri'][np.sign(Au)==sg];_,ti=ras(o['uv'],tr,N,np.arange(len(tr)));yy,xx,(Po,)=attr(o,tr,ti,[o['co'][o['vi']]]);j=I[yy,xx];ok=j>=0;K,Rr,tv,mx=fit(Pt[j[ok]],Po[ok]);e=np.linalg.norm(K*(Pt[j[ok]]@Rr.T)+tv-Po[ok],axis=1)*1000;print('ngoai nua',sg,'x tb %.3f'%Po[:,0].mean(),'px trung trong',ok.mean(),'ti le %.3f guong %d'%(K,np.linalg.det(Rr)<0),'lech mm p50/95/max',np.percentile(e,[50,95,100]).round(2),'trong tuong ung x tb %.3f'%Pt[j[ok]][:,0].mean())
