@echo off
rem Mo bang tien trinh (chi chay tren may nay)
call "%~dp0moi_truong.bat"
start "" pythonw "%~dp0pipeline\progress\server.py"
timeout /t 2 >nul
start "" http://127.0.0.1:8765/
