# nghe_cong.ps1 <mau duong dan> <giay> <tep ra>: ghi moi cong TCP Listen va UDP cua tien trinh co duong dan khop mau
param([string]$Mau, [int]$Giay, [string]$Ra)
$het = (Get-Date).AddSeconds($Giay); $lan = 0; $co = @{}; $pids = @{}
while ((Get-Date) -lt $het) {
  $p = @(Get-Process | Where-Object { $_.Path -like $Mau })
  if ($p.Count) { $lan++; foreach ($q in $p) { $pids["$($q.Id) $($q.ProcessName)"] = 1
      Get-NetTCPConnection -State Listen -OwningProcess $q.Id -ErrorAction SilentlyContinue | ForEach-Object { $co["TCP $($_.LocalAddress):$($_.LocalPort) $($q.ProcessName)"] = 1 }
      Get-NetUDPEndpoint -OwningProcess $q.Id -ErrorAction SilentlyContinue | ForEach-Object { $co["UDP $($_.LocalAddress):$($_.LocalPort) $($q.ProcessName)"] = 1 } } }
  elseif ($lan -gt 0) { break }
  Start-Sleep -Seconds 2 }
$d = @("so lan lay mau: $lan", "tien trinh: $($pids.Keys -join ', ')", "cong: $($co.Count)") + @($co.Keys | Sort-Object)
$d | Out-File -Encoding utf8 $Ra
