import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys;sys.path.insert(0,DVK+r'/pipeline')
import sp91
assert sp91.busy()['path'].endswith('MCP_probe.spp')
H=r'E:\Model\Ghostblade fix new\02_GEO\Bake\High\Armor\armor upper'
print(sp91.bake('blinn25',[H+r'\giap mu ban tay 001 high.fbx',H+r'\giap canh tay 01 high.fbx'],10,('Normal','AO'),timeout=80))
print(sp91.export(DVK+r'/models/moi-truong/textures/Test',['blinn25'],10))
print(sp91.py("import substance_painter.project as p\np.save(p.ProjectSaveMode.Full)\nresult=p.needs_saving()"))
