import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,time;sys.path.insert(0,DVK+r'/pipeline')
import sp91,sp91_layers as L,glob
G='C9973F';V={'Cloth':'v3','ArmorUpper':'v3','ArmorLower':'v3','PK':''}  # V: suffix of the imported mask resources, raise it whenever mask files change
SPEC={
'Cloth':[('Voan xanh','6895CB',0,.34,None),('Voan dam o tren','4A79B8',0,.36,'top'),('Voan tim o gau','8D84C2',0,.32,'lilac'),('Vay tren cham dam','262F52',0,.38,'upper'),('Vay tren nhat dan','7F90BA',0,.35,'uppale'),('Loang nhe','93B9E2',0,.30,'soft'),('Ranh nep','1F3260',0,.5,'fold'),('Ren chim','B4C6E6',0,.27,'lace2'),('Vien vang',G,1,.32,'gold'),('Vang toi trong ranh','5A3E18',.7,.6,'goldrec'),('Vang sang o go','F0D28E',1,.22,'goldhi')],
'ArmorUpper':[('Thep nen','5E6073',1,.36,None),('Loang lam tim','474A68',1,.44,'var2'),('Nham nho','757890',1,.27,'fine2'),('Giap xich','3A3C46',1,.42,'chain'),('Xuoc','9FA2AE',1,.25,'scratch'),('Ban trong ranh','1A1920',.4,.7,'dirt2'),('Co ao anh vang','A8925E',1,.30,'collar'),('Canh sang bac','C6C9D2',1,.22,'edge'),('Vong co tay trai','8FAAC6',0,.48,'wrist'),('Vang cham',G,1,.30,'gold'),('Vang toi trong ranh','5A3E18',.7,.6,'goldrec'),('Vang sang o go','F0D28E',1,.2,'goldhi')],
'ArmorLower':[('Thep nen anh tim','68678C',1,.34,None),('Loang tim','6B5A8A',1,.40,'var2'),('Nham nho','8083A4',1,.25,'fine2'),('Xuoc','A3A6B6',1,.25,'scratch'),('Ban trong ranh','1A1920',.4,.7,'dirt2'),('Vay hong toi','1D1C24',.8,.55,'scaledark'),('Vay hong bac','B4B6C1',1,.25,'scale'),('Canh sang bac','C8CAD6',1,.22,'edge'),('Vang cham',G,1,.30,'gold'),('Vang toi trong ranh','5A3E18',.7,.6,'goldrec'),('Vang sang o go','F0D28E',1,.2,'goldhi')],
'PK':[('Bac toi','8A8C94',1,.32,None),('Bac xin','62646C',1,.44,'var2'),('Bac sang','A9ABB3',1,.26,'fine2'),('Gang da thep toi','2E3038',.35,.48,'glove'),('Ban trong ranh','19191D',.4,.7,'dirt'),('Canh sang','D2D4DA',1,.22,'edge'),('Da quy xanh','0E5C8F',0,.08,'gem')]}
if __name__=='__main__':
    assert sp91.busy()['path'].endswith('Knight.spp')
    T=DVK+'/models/nhan-vat/nguon/Armor/';need=sorted({f'{s}_{l[4]}' for s,v in SPEC.items() for l in v if l[4]})
    have=set(sp91.py("import substance_painter.resource as r\nresult=[x.identifier().name for x in r.search('m_')]"))
    f=[T+n+'.png' for n in need if 'm_'+n+V[n.split('_')[0]] not in have]
    sp91.py("import substance_painter.resource as r\nfor p in params['f']: r.import_project_resource(p,r.Usage.TEXTURE,name='m_'+p.split('/')[-1][:-4]+params['v'][p.split('/')[-1].split('_')[0]])",f=f,v=V);L.edition()
    rebuild='rebuild' in sys.argv;sys.argv=[a for a in sys.argv if a!='rebuild']
    for s in (sys.argv[1:] or SPEC):
        L.use_set(s);mine={n for n,*_ in SPEC[s]}|{'Voan tim nhat o gau','Vay tren cham xam'}
        while rebuild and len(L.layers(s))>1:  # only layers this script made; anything else stops it
            assert L.selected()['name'] in mine,L.selected()['name']
            k=len(L.layers(s));L.fire('later(A("deleteLayer")[0].click)');L.wait(lambda:len(L.layers(s))<k);L.idle()
        for n,c,m,r,k in SPEC[s]:
            old=[x for x in L.layers(s) if x['name']==n]
            if old and (not k or old[0]['hasMask']):continue
            if old:
                assert L.selected()['uid']==old[0]['uid'],'half-built layer is not the selected one'
                L.fire('later(A("deleteLayer")[0].click)');L.idle()
            t=time.time();L.layer(n,c,m,r,f'm_{s}_{k}{V[s]}' if k else None);print(s,n,round(time.time()-t,1),flush=True)
    sp91.py("import substance_painter.project as p\np.save(p.ProjectSaveMode.Full)");
    bad=[(s,n) for s,v in SPEC.items() if not sys.argv[1:] or s in sys.argv[1:] for n,_,_,_,k in v if not any(x['name']==n and (not k or x['hasMask']) for x in L.layers(s))]
    print('DONE missing',bad);sys.exit(bool(bad))
