# cua_so_lua.ps1 <exe> <giay cho> <thu muc anh>: nhu cua_so.ps1, them bam Caps Lock va chem 4 don, chi bam khi game dang o tren cung; do cong mang; chup tung buoc
param([string]$Exe, [int]$Cho = 25, [string]$Anh)
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System; using System.Runtime.InteropServices;
public class W { [StructLayout(LayoutKind.Sequential)] public struct R { public int L, T, Ri, B; }
 [DllImport("user32.dll")] public static extern bool SetProcessDpiAwarenessContext(IntPtr v);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out R r);
 [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out R r);
 [DllImport("user32.dll")] public static extern uint GetDpiForWindow(IntPtr h);
 [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")] public static extern int GetSystemMetrics(int i);
 [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, UIntPtr e);
 [DllImport("user32.dll")] public static extern void mouse_event(uint f, int x, int y, uint d, UIntPtr e); }
'@
[void][W]::SetProcessDpiAwarenessContext([IntPtr](-4)); "man hinh that: $([W]::GetSystemMetrics(0))x$([W]::GetSystemMetrics(1))"
$goc = Split-Path $Exe; $t0 = Get-Date; if ($env:DVK_THEM) { Start-Process -FilePath $Exe -WorkingDirectory $goc -ArgumentList $env:DVK_THEM } else { Start-Process -FilePath $Exe -WorkingDirectory $goc }
$p = $null; for ($i = 0; $i -lt 60 -and -not $p; $i++) { Start-Sleep -Milliseconds 500; $p = Get-Process | Where-Object { $_.Path -like "$goc\DaoVongKiem\Binaries\*" -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1 }
if (-not $p) { "KHONG THAY CUA SO"; exit 1 }
"cua so hien sau $([math]::Round(((Get-Date)-$t0).TotalSeconds,1)) s, PID $($p.Id)"; Start-Sleep -Seconds $Cho; $p.Refresh(); if ($p.HasExited) { "GAME DA THOAT som, sau $([math]::Round(($p.ExitTime-$t0).TotalSeconds,1)) s"; exit 5 }; $h = $p.MainWindowHandle; $r = New-Object W+R; $c = New-Object W+R
[void][W]::GetWindowRect($h, [ref]$r); [void][W]::GetClientRect($h, [ref]$c)
"cua so: vi tri $($r.L),$($r.T) kich thuoc $($r.Ri-$r.L)x$($r.B-$r.T) | vung ve $($c.Ri)x$($c.B) | DPI $([W]::GetDpiForWindow($h)) | dang o tren cung: $([W]::GetForegroundWindow() -eq $h)"
$z = [UIntPtr]::Zero
function Test-Top { [W]::GetForegroundWindow() -eq $h }
function Save-Shot($n) { if (Test-Top) { $b = New-Object Drawing.Bitmap ($r.Ri-$r.L), ($r.B-$r.T); $g = [Drawing.Graphics]::FromImage($b); $g.CopyFromScreen($r.L, $r.T, 0, 0, $b.Size); $b.Save("$Anh\$n.png"); "chup $n" } else { "game khong o tren cung, bo $n" } }
function Send-Caps { if (Test-Top) { [W]::keybd_event(0x14, 0x3A, 0, $z); Start-Sleep -Milliseconds 80; [W]::keybd_event(0x14, 0x3A, 2, $z) } }
Save-Shot 1_mo; Send-Caps; Start-Sleep -Milliseconds 3000; Save-Shot 2_nung
for ($i = 0; $i -lt 9; $i++) { if (Test-Top) { [W]::mouse_event(2,0,0,0,$z); Start-Sleep -Milliseconds 70; [W]::mouse_event(4,0,0,0,$z) }; Start-Sleep -Milliseconds 90; if ($i % 2 -eq 1) { Save-Shot "3_chem_$i" } }
Start-Sleep 2; Send-Caps; Start-Sleep 1; Save-Shot 4_tat
$q = @(Get-Process | Where-Object { $_.Path -like "$goc\*" }); $co = @($q | ForEach-Object { Get-NetTCPConnection -State Listen -OwningProcess $_.Id -EA SilentlyContinue; Get-NetUDPEndpoint -OwningProcess $_.Id -EA SilentlyContinue }); "cong dang mo: $($co.Count)"
[void]$p.CloseMainWindow(); if (-not $p.WaitForExit(15000)) { "khong tu dong sau 15 s, tat dung PID $($p.Id)"; Stop-Process -Id $p.Id -Force } else { "dong sach, ma $($p.ExitCode)" }
