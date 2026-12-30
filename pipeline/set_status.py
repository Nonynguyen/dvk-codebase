"""set_status.py A01 PASS "summary" evidence... (keeps a .bak of status.json)"""
import json,sys,shutil,pathlib
p=pathlib.Path(__file__).resolve().parents[1]/'kit/state/status.json'
k,s,m,*ev=sys.argv[1:];d=json.loads(p.read_text('utf8'));assert k in d and len(d)==26
shutil.copy(p,str(p)+'.bak');d[k]={'status':s,'summary':m,'evidence':ev};p.write_text(json.dumps(d,ensure_ascii=False,indent=2),'utf8')
