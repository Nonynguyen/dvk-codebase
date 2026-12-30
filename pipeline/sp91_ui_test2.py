import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys,time,json;sys.path.insert(0,DVK+r'/pipeline')
import sp91
assert sp91.busy()['path'].endswith('MCP_probe.spp')
H='''
import substance_painter.ui as ui
from PySide2 import QtWidgets,QtCore,QtGui
w=ui.get_main_window()
A=lambda n,p=w,t=QtWidgets.QWidget:[x for x in p.findChildren(t) if x.objectName()==n]
'''
# 1 metallic / roughness through the line edits
print('edit',sp91.py(H+'''
tool=[d for d in w.findChildren(QtWidgets.QDockWidget) if d.objectName()=="Tool"][0]
res={}
for spv in A("SourceParametersView",tool):
    t=[l.text() for l in A("dropzone_title",spv)]
    if not t: continue
    k=t[0].replace("<b>","").replace("</b>","")
    if k in params["v"]:
        e=[x for x in A("value",spv,QtWidgets.QLineEdit)][0]
        e.setFocus(); e.setText(str(params["v"][k])); e.editingFinished.emit(); e.returnPressed.emit()
        res[k]=e.text()
result=res''',v={'Metallic':1,'Roughness':0.65}))
time.sleep(1.5)
print('mask btn',sp91.py(H+'''
m=A("addMask")[0].menu()
if m: m.aboutToShow.emit()
e=A("addEffect")[0].menu()
if e: e.aboutToShow.emit()
result={"mask":[(a.text(),a.isEnabled()) for a in m.actions()] if m else None,"eff":[(a.text(),a.isEnabled()) for a in e.actions()] if e else None}'''))
print(sp91.py(H+'''
QtCore.QTimer.singleShot(0,A("addPresetLayer")[0].click)
result=1'''));time.sleep(4)
r=sp91.py(H+'''
out=[]
for x in QtWidgets.QApplication.topLevelWidgets():
    if x.isVisible() and x is not w and x.objectName()!="LayersStackView":
        x.grab().save(params["d"]+"/ui_popup.png")
        out.append([x.metaObject().className(),x.objectName(),x.width(),x.height()])
        for c in x.findChildren(QtWidgets.QWidget):
            if c.isVisible(): out.append(["  "+c.metaObject().className(),c.objectName(),(c.text() if hasattr(c,"text") and callable(c.text) else "")[:40]])
        for v in x.findChildren(QtWidgets.QAbstractItemView):
            m=v.model()
            if m: out.append(["  MODEL",v.objectName(),v.metaObject().className(),m.rowCount(v.rootIndex()),[str(m.index(i,0,v.rootIndex()).data()) for i in range(min(8,m.rowCount(v.rootIndex())))]])
result=out[:80]''',d=DVK+'/kit/reports/A03/01')
for x in r:print('  ',x)
