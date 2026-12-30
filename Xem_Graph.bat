@echo off
rem Cap nhat graph code roi mo graph view
cd /d "%~dp0"
where graphify >nul 2>nul || (echo Can cai graphify truoc. Xem docs\CAI_DAT.md & pause & exit /b 1)
graphify update . || (pause & exit /b 1)
python pipeline\graphify-fx\build.py || (pause & exit /b 1)
start "" "%~dp0graphify-out\graph_fx.html"
