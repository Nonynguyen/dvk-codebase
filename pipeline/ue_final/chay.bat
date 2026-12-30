@echo off
call "%~dp0..\..\moi_truong.bat"
rem Nhap bo hoan thien vao UE. Dung editor day du khong cua so (UnrealEditor-Cmd), khong phai commandlet.
rem   chay.bat                kiem truoc roi chay b1..b6, dung ngay khi mot nhom co loi
rem   chay.bat b3             mot nhom:  b1 b2 b3 b4 b5 b6
rem   set DVK_CHO_PHEP_UE=1   BAT BUOC, chi khi chu du an da dong y cho chay UE
rem   set DVK_FORCE=1         nhap lai tat ca, ke ca tep khong doi
rem   set DVK_CHI=SM_Tree_A   chi nhap vai mau (nhom b3)
rem   set DVK_NHAN_VAT=models/nhan-vat/fbx/Hair_xuong   dung ban nhan vat khac
setlocal
set "O=%~dp0"
set "UE=%DVK_UE%\Engine\Binaries\Win64\UnrealEditor-Cmd.exe"
set "DA=%~dp0..\..\game\DaoVongKiem\DaoVongKiem.uproject"
if not defined DVK_PY set "DVK_PY=python"
if not exist "%DVK_PY%" set "DVK_PY=python"
set PYTHONDONTWRITEBYTECODE=1
if not exist "%UE%" echo KHONG THAY %UE% & exit /b 2
if not exist "%O%ket_qua" mkdir "%O%ket_qua"
rem --- Chot 1: chu du an phai cho phep ro rang cho tung lan chay
if not "%DVK_CHO_PHEP_UE%"=="1" echo CHUA DUOC PHEP. Chi khi chu du an dong y chay UE moi go: set DVK_CHO_PHEP_UE=1 & exit /b 4
rem --- Chot 2: khong co UnrealEditor nao dang chay. Goi tasklist va find bang duong dan day du; khong kiem duoc cung dung.
set "S32=%SystemRoot%\System32"
"%S32%\tasklist.exe" /fo csv /nh > "%O%ket_qua\tien_trinh.txt" 2>nul
if errorlevel 1 echo KHONG KIEM DUOC TIEN TRINH, dung. & exit /b 3
"%S32%\find.exe" /i "tasklist.exe" "%O%ket_qua\tien_trinh.txt" >nul 2>nul
if errorlevel 1 echo KHONG KIEM DUOC TIEN TRINH, dung. & exit /b 3
"%S32%\find.exe" /i "UnrealEditor" "%O%ket_qua\tien_trinh.txt" >nul 2>nul
if not errorlevel 1 echo UnrealEditor dang mo. Dong lai roi chay, hai tien trinh cung ghi Content se hong luu. & exit /b 3
"%DVK_PY%" "%O%kiem_truoc.py"
if errorlevel 1 echo KIEM TRUOC CO LOI, xem ket_qua\kiem_truoc.txt & exit /b 1
if not "%~1"=="" goto mot
for %%s in (b1_texture b2_vat_lieu b2_troi b3_luoi b4_nhan_vat b5_canh b6_kiem_sau) do (
  call :nhom %%s
  if errorlevel 1 exit /b 1
)
echo XONG. Doc ket_qua\b6_kiem_sau.json va danh sach kiem trong HUONG_DAN.md
exit /b 0
:mot
set "TIM="
for %%s in (b1_texture b2_vat_lieu b2_troi b3_luoi b4_nhan_vat b5_canh b6_kiem_sau) do (
  echo %%s| "%S32%\findstr.exe" /b /i /c:"%~1" >nul && set "TIM=%%s"
)
if not defined TIM echo Khong co nhom %~1 & exit /b 2
call :nhom %TIM%
exit /b %errorlevel%
:nhom
echo == %1  %time%
if exist "%O%ket_qua\%1.OK" del "%O%ket_qua\%1.OK"
"%UE%" "%DA%" -ExecutePythonScript="%DVK%/pipeline/ue_final/%1.py" -unattended -nosplash -nosound -RenderOffscreen -stdout -LogCmds="LogPython Log" > "%O%ket_qua\%1_ue.log" 2>&1
if exist "%O%ket_qua\%1.OK" echo    dat, %time% & exit /b 0
echo    HONG: xem ket_qua\%1.log va ket_qua\%1_ue.log
exit /b 1
