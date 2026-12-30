import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,time,json,inspect
sys.path.insert(0,DVK+r'/pipeline')
import sp91
print(sp91.py("import substance_painter.project as p,inspect\nresult=[str(inspect.signature(p.create)),str(inspect.signature(p.Settings)),str(inspect.signature(p.save_as))]"))
if not sp91.busy()['open']: print('create',sp91.create(DVK+r'/models/moi-truong/fbx/Test/armor_upper_low.fbx',1024))
for _ in range(20):
    time.sleep(1.5); b=sp91.busy()
    if b['edit'] and not b['busy']: break
print(b); print(sp91.sets())
print('save',sp91.save_as(DVK+r'/models/chung/painter/MCP_probe.spp'))
