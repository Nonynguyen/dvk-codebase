# doc nhay.csv: do chim luc vao va luc cham dat, hong co nay khong; muc nang cua nut FloorLift theo tung clip; khung hinh o camera choi
import csv,sys,json,numpy as np
R=list(csv.DictReader(open(sys.argv[1]))); K=[]; F=lambda r,k: float(r[k])
for n in range(12):
    q=[r for r in R if int(r['lan'])==n]; i=next((i for i,r in enumerate(q) if F(r,'tu_luc_bam')>-1),None)
    if i is None: print(n,'khong bam duoc'); continue
    tr=q[max(0,i-48):i]; g={b:min(F(r,'ball_%s_z'%b) for r in tr) for b in 'lr'}; chim=lambda a,b: round(max(g[c]-F(r,'ball_%s_z'%c) for r in q if a<=F(r,'tu_luc_bam')<b for c in 'lr'),2)
    p=np.array([F(r,'pelvis_z') for r in q if -.1<=F(r,'tu_luc_bam')<1.4]); d=np.diff(p); o=dict(lan=n,che_do=q[0]['che_do'],pha=int(q[0]['pha']),chim_vao=chim(0,.35),chim_cham_dat=chim(.55,1.4),hong_cm_khung=round(float(abs(d).max()),1),hong_giat=round(float(abs(np.diff(d)).max()),1),nang_max=round(max(F(r,'nang') for r in q),2) if 'nang' in q[0] else None,toc_do=max(F(r,'toc_do') for r in tr)); K.append(o); print(o)
if K: print('CHIM LON NHAT: vao %.2f, cham dat %.2f cm'%(max(o['chim_vao'] for o in K),max(o['chim_cham_dat'] for o in K)))
C={}
for r in R:
    if r.get('clip'): C.setdefault(r['clip'],[]).append(r)
E={}
for c,q in C.items():
    T=max(F(r,'clip_t') for r in q); giua=[F(r,'nang') for r in q if .3<F(r,'clip_t')<T-.35]; E[c]=dict(khung=len(q),nang_max=round(max(F(r,'nang') for r in q),2),nang_max_ngoai_luc_tron=round(max(giua),2) if giua else None,mui_chan_thap_nhat=round(min(min(F(r,'ball_l_z'),F(r,'ball_r_z')) for r in q),2)); print(c,E[c])
q=[r for r in R if r['che_do']=='chem_manh' and F(r,'tu_luc_bam')>-1]; H={}
if q and 'cam_z' in q[0]:
    z=np.array([F(r,'cam_z') for r in q]); H=dict(dau_y=[min(F(r,'dau_y') for r in q),max(F(r,'dau_y') for r in q)],chan_y=[min(F(r,'chan_y') for r in q),max(F(r,'chan_y') for r in q)],cam_z=[float(z.min()),float(z.max())],cam_cm_khung=round(float(abs(np.diff(z)).max()),2),tam_z=[min(F(r,'tam_z') for r in q),max(F(r,'tam_z') for r in q)]); print('CHEM MANH camera choi',H)
json.dump(dict(nhay=K,clip=E,chem_manh_camera=H),open(sys.argv[2],'w'),indent=1)
