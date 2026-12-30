# mo phong cac tu the thu -> pose_*.pkl; -- <ra> <ten,ten>
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,runpy,pickle; a=sys.argv[sys.argv.index('--')+1:]; sys.argv=['x','--','none']; g=runpy.run_path(DVK+'/models/nhan-vat/script/a09_test.py',run_name='lib'); S,E3,AZ=g['S'],g['E3'],g['AZ']
def co(z): 
    def f(P): P.trunk(E3(),E3(),E3(2),E3(2),E3(4,0,28*z),E3(4,0,45*z),(0,0,-.004)); g['feet'](P,(.16,.055,AZ,0,0,0),(.16,.055,AZ,0,0,0)); g['down'](P)
    return f
g['POSES'].update(co_trai=co(1),co_phai=co(-1))
for n in a[1].split(','):
    D3,P3=g['pose_v3'](g['POSES'][n]); Dn,Pn,st=S.simulate(g['new'],*g['to_new'](*g['ramp'](D3,P3)),False,0,False); pickle.dump((g['new'].BN,Dn[-1],Pn[-1]),open(a[0]+'/pose_%s.pkl'%n,'wb')); print('TT',n,st,flush=True)
