---
name: ue-dong-goi
description: Dùng khi đóng gói game Unreal thành thư mục hoặc zip chạy được trên máy khác bằng dòng lệnh, chọn map và nội dung cần cook, loại plugin chỉ dành cho Editor, làm bản Development và Shipping, và kiểm gói (log, cổng mạng, giải nén chỗ khác). Từ khóa - RunUAT, BuildCookRun, cook, stage, iostore, TargetAllowList, DirectoriesToAlwaysCook, Shipping.
tools: Unreal Engine 5.9.0 (changelist 61469031), RunUAT và UnrealBuildTool, VS 2022 BuildTools, Git Bash, PowerShell, Windows 11
---

# Đóng gói bản Windows bằng dòng lệnh và kiểm gói trước khi gửi

## Dùng khi nào

- Dự án đã chạy được trong editor, cần bản chơi độc lập, lặp lại nhiều lần trong ngày.
- Cần gửi bản chơi cho người khác mà không kèm công cụ, cổng mạng hay token.

## Tóm tắt

- Thứ gì C++ nạp bằng **chuỗi đường dẫn** thì cook không tự thấy. Ghi vào `DirectoriesToAlwaysCook`, nếu không bản gói thiếu nhân vật mà editor vẫn đủ.
- UE 5.9 bật sẵn vài plugin công cụ, trong đó `ModelContextProtocol` mở máy chủ cổng 8000 **cả trong game**. Khóa bằng `"TargetAllowList": ["Editor"]`.
- Cook dùng **DLL editor**, bản game dùng mã biên dịch riêng. Hai thứ phải cùng nguồn: biên dịch editor trước, rồi đóng gói.
- Cả chuỗi nhanh hơn dự đoán: biên dịch 67–169 s, cook và đóng gói 83 s lần đầu, 31–54 s các lần sau (776 gói; bản Development 994 MB; cache shader đã ấm).
- Đừng chạy thử trong thư mục bản dựng: game ghi `Saved/` vào đó. Chép ra chỗ khác rồi chạy.
- Đọc log và danh sách tệp trong pak, đừng tin mã thoát. Game thoát mã 43 khi chạy kèm CSV profiler vẫn bình thường.
- Gửi bản **Shipping**. Development mở một cổng TCP cho công cụ đo và còn mọi phím thử.
- Lưu giá trị băm của nguồn trước và sau lượt cook. Khác nhau nghĩa là có người sửa giữa chừng, bỏ bản đó.

## Quy trình

Ví dụ ở `<gốc repo>` (viết tắt `<DA>`), script ở `<DA>\pipeline\dong_goi`.

1. **Ghi cấu hình bằng script chạy lại được** (`cau_hinh.py`, không có `--ghi` thì chỉ in khác biệt). Script sao lưu trước khi ghi và ẩn dòng có token khi in diff.
2. **Kiểm editor còn mở được** sau khi đổi `.uproject` (`thu_editor.sh`: một lượt `-game` ngắn, 0 lỗi).
3. **Biên dịch DLL editor** nếu C++ vừa đổi (`pipeline/ue_build.bat`).
4. **Chốt trước khi cook:** ổ đĩa còn ≥ 12 GB, có tệp cho phép `DUOC_COOK`, không editor hay game nào của dự án đang chạy, DLL editor mới hơn mọi `.cpp`, `.h`.
5. **Đóng gói:** `bash pipeline/dong_goi/dong_goi.sh Development` hoặc `Shipping`. Ra `Build/<build_id>/Windows` và `build_manifest.json` (cấu hình, băm nguồn, băm từng tệp).
6. **Kiểm gói** (`chay_thu.sh`): chép ra thư mục tạm, chạy ẩn hai lần, thử điều khiển, đọc log, dò cổng, đọc danh sách trong pak.
7. **Mở một lần có cửa sổ thật** (`cua_so.ps1`), vì chạy ẩn không lộ lỗi DPI và toàn màn hình.
8. **Nén, giải nén ra chỗ khác, chạy lại từ đó,** rồi mới gửi.

### Lệnh lõi

Biên dịch bản game (`pipeline/dong_goi/ubt_game.bat`, `%1` là Development hoặc Shipping):

```bat
call "%DVK_UE%\Engine\Build\BatchFiles\Build.bat" DaoVongKiem Win64 %1 -Project="%~dp0..\..\game\DaoVongKiem\DaoVongKiem.uproject" -WaitMutex -NoHotReloadFromIDE -MaxParallelActions=6
```

Cook, stage, nén (`pipeline/dong_goi/dong_goi.sh`; `uat.bat` chỉ gọi `RunUAT.bat` với tham số nguyên văn):

```bash
C="-cook -cookincremental"; [ "$COOK_SACH" = 1 ] && C="-cook -clean"; [ "$BO_COOK" = 1 ] && C="-skipcook"
cmd /c "pipeline/dong_goi/uat.bat" BuildCookRun -project=$PJ/DaoVongKiem.uproject -noP4 -utf8output -unattended -platform=Win64 -clientconfig=$CH -skipbuild -skipbuildeditor $C -stage -pak -iostore -compressed -prereqs -nodebuginfo -package -archive -archivedirectory=$W/Build/$ID > $L/dong_goi.log 2>&1; r=$?; t3=$(gio)
```

| Tham số | Vì sao |
|---|---|
| `-skipbuild -skipbuildeditor` | đã biên dịch riêng ở bước trước, lỗi biên dịch tách khỏi lỗi cook |
| `-cookincremental` | lần đầu cook 769 gói, lần sau chỉ 10 gói. Đổi cấu hình chung thì tự cook lại hết |
| `-pak -iostore -compressed` | ra `.pak`, `.utoc`, `.ucas` |
| `-prereqs` | kèm `vc_redist` |
| `-nodebuginfo` | không kèm `.pdb` |
| `COOK_SACH=1`, `BO_COOK=1` | cook lại từ đầu; dùng lại bản cook cũ |

## Cấu hình

`Config/DefaultGame.ini` (nguyên từ dự án):

```ini
[/Script/UnrealEd.ProjectPackagingSettings]
BuildConfiguration=PPBC_Development
+MapsToCook=(FilePath="/Game/DVK/V2/Maps/LV_DaoVongKiem_V2")
+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/Character")
+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/Anim")
+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/Audio")
+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/FX")
+DirectoriesToNeverCook=(Path="/Game/DVK/Test")
+DirectoriesToNeverCook=(Path="/Game/DVK/Maps")
+DirectoriesToNeverCook=(Path="/ToolsetRegistry")
bSkipEditorContent=True
+IniSectionDenylist=/Script/AndroidFileServerEditor.AndroidFileServerRuntimeSettings

[Staging]
+DisallowedConfigFiles=DaoVongKiem/Config/DefaultRemoteControl.ini
```

- `GameDefaultMap` nằm ở `DefaultEngine.ini`, mục `[/Script/EngineSettings.GameMapsSettings]`. Kiểm nó trỏ map thật, không phải map thử cũ.
- `DirectoriesToNeverCook` cho map cũ là cần: trong map mới còn sót chuỗi tên map cũ, kéo theo 56 gói tạm.
- `IniSectionDenylist` và `DisallowedConfigFiles` chặn mục cấu hình có token và cấu hình điều khiển từ xa lọt vào gói. **Đừng chép giá trị token vào đâu khác.**

Plugin chỉ cho Editor trong `.uproject`, cùng một dạng cho PythonScriptPlugin, EditorScriptingUtilities, RemoteControl, ModelContextProtocol, AllToolsets, AIAssistant, Fab:

```json
{ "Name": "ModelContextProtocol", "Enabled": true, "TargetAllowList": [ "Editor" ] }
```

Bốn cái cuối là, hoặc kéo theo, plugin có cờ `NoRedist` (không được phân phối), nên không chỉ là chuyện cổng mạng. PythonScriptPlugin và EditorScriptingUtilities vẫn còn tệp `.uplugin` trong gói vì ControlRig, Niagara, Interchange kéo lại; không có python dll. Bỏ hẳn phải tắt 38 plugin engine, nên chấp nhận.

## Development và Shipping

| | Development | Shipping |
|---|---|---|
| Biên dịch, cook và đóng gói (lượt đo) | 67–169 s và 31–83 s | 126 s và 54 s |
| Cổng mạng | 1 cổng TCP 33547, là UE Trace `Control listening` | 0 |
| Console, CSV profiler, `-csvExecCmds` | có | không |
| Máy thử trong mã (`#if !UE_BUILD_SHIPPING`) | có | không |
| Dùng để | đo FPS, thử tự động | gửi người chơi |

Vậy nên **đo và thử trên Development**, rồi dựng Shipping từ đúng nguồn đó (so băm trong hai `build_manifest.json`).

## Kiểm gói

Tham số chạy ẩn, từ bản chép (`pipeline/dong_goi/game.sh`, hàm `choi`):

```
-RenderOffscreen -windowed -ResX=1920 -ResY=1080 -unattended -nosplash -DVKNoAuto -nosound
-DisablePlugins=XInputDevice,GameInput,GameInputWindows -abslog=<tệp log>
```

`-DVKNoAuto` là cờ riêng của game này để tắt tự chỉnh đồ họa. Chỉ tắt tiến trình theo **đường dẫn hoặc PID của bản chép**, đừng tắt theo tên: người dùng có thể đang chơi.

Dò cổng của đúng tiến trình đó (`pipeline/dong_goi/nghe_cong.ps1`):

```powershell
while ((Get-Date) -lt $het) {
  $p = @(Get-Process | Where-Object { $_.Path -like $Mau })
  if ($p.Count) { $lan++; foreach ($q in $p) { $pids["$($q.Id) $($q.ProcessName)"] = 1
      Get-NetTCPConnection -State Listen -OwningProcess $q.Id -ErrorAction SilentlyContinue | ForEach-Object { $co["TCP $($_.LocalAddress):$($_.LocalPort) $($q.ProcessName)"] = 1 }
      Get-NetUDPEndpoint -OwningProcess $q.Id -ErrorAction SilentlyContinue | ForEach-Object { $co["UDP $($_.LocalAddress):$($_.LocalPort) $($q.ProcessName)"] = 1 } } }
  elseif ($lan -gt 0) { break }
  Start-Sleep -Seconds 2 }
$d = @("so lan lay mau: $lan", "tien trinh: $($pids.Keys -join ', ')", "cong: $($co.Count)") + @($co.Keys | Sort-Object)
```

Đọc danh sách tệp trong gói (`pipeline/dong_goi/kiem_plugin.py`, `UE` là thư mục `Engine`):

```python
    B = os.path.join(sys.argv[2], 'Windows'); ds = [os.path.relpath(os.path.join(t, f), B).replace('\\', '/') for t, _, fs in os.walk(B) for f in fs]; trong = []
    for f in ds:
        if f.endswith('.pak') or f.endswith('.utoc'):
            r = subprocess.run([UE+'/Binaries/Win64/UnrealPak.exe', os.path.join(B, f), '-List'], capture_output=True, text=True, encoding='utf-8', errors='replace'); d = re.findall(r'"([^"]+)"', r.stdout); trong += d; print(f, 'tep trong goi:', len(d), 'ma', r.returncode)
```

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Cook | `BUILD SUCCESSFUL`, 0 `Error:` | `log/dong_goi.log` | hai cảnh báo cvar `Value remains '-0.5'` là vô hại |
| Nguồn không đổi giữa chừng | `nguon_doi_luc_cook` = false | băm Config, Content, Source, uproject | |
| Đúng nội dung | đúng map, 1 nhân vật, 1 kiếm, 38/38 âm thanh, tóc có xương, 0 nội dung ngoài thư mục game | `kiem_log.py`, `kiem_plugin.py ban` | game phải tự ghi các dòng này vào log |
| Không có công cụ | 0 plugin cấm, 0 python dll, log không có `RemoteControl`, `LogPython`, `LogHttpListener` | như trên | `.uplugin` mô tả còn lại là vô hại |
| Cổng mạng | Shipping 0 | `nghe_cong.ps1` lấy mẫu 2 s một lần tới khi thoát | bản khác cùng chạy sẽ bị đếm nếu lọc theo tên |
| Điều khiển trên bản gói | chuỗi 5 đòn (bộ cũ), chống kiếm, Esc đều đạt | `kiem_dieu_khien.py` trên bản Development | |
| Thoát sạch | log có `LogExit: Exiting` | log | mã thoát 43 khi có `-ExitAfterCsvProfiling`; 124 là do `timeout` cắt |
| Khung hình thật | bằng màn hình | `cua_so.ps1` | xem [ue-anh-sang-va-hieu-nang](ue-anh-sang-va-hieu-nang.md) |
| Zip | giải nén chỗ khác, chạy 45 s, không văng, 0 cổng | chạy bản vừa giải nén, không phải bản gốc | cùng máy nên thiếu thư viện sẽ không lộ ra |
| Không lộ thông tin | 0 tên người, email, token trong exe và tệp chữ | tìm chuỗi trong thư mục gói | |

## Cảnh báo giả

| Dòng hoặc hiện tượng | Thật ra |
|---|---|
| `FShaderMaterializationTableRegistry: Canonical table chunk not found` | mức Display, không phải lỗi. Từng làm script kiểm báo "KHÔNG ĐẠT" |
| `No default SoundConcurrencyObject specified (or failed to load)` | mức Display, chỉ hiện khi bật tiếng. `kiem_log.py` đếm nhầm thành lỗi |
| Không nạp được `aqProf.dll`, `VtuneApi*.dll`, `WinPixGpuCapturer.dll` | công cụ đo không cài trên máy, engine luôn thử nạp |
| `... was ignored as it is lower priority ... Value remains` | cvar của dự án thắng mức đồ họa, đúng ý |
| `DefaultEditorScriptingUtilities.ini` có trong gói | tệp mô tả, không có mã |

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Đoán cook 5–20 phút rồi xếp lịch theo đó | thật ra 83 s | cache shader đã ấm từ editor | máy mới hoặc đổi vật liệu hàng loạt thì đoán lại |
| Để nguyên plugin UE bật sẵn | cổng 8000, plugin NoRedist trong game | không được phân phối | không nên |
| Chỉ dựa `MapsToCook` | map cũ và 10 tài nguyên ToolsetRegistry vẫn vào gói bản đầu | chuỗi sót và plugin kéo theo | thêm NeverCook; bản sau còn 0 |
| Đo thời gian mở game khi có bản khác đang nạp | khung đầu 46,8 s, lượt bị cắt mã 124 | hai bản cùng dựng shader | đo lại một mình; `mo_game.sh` chưa chạy |
| `-clearPSODriverCache` để giả lập máy mới | không chạy | xóa cache shader NVIDIA của mọi ứng dụng trên máy | chỉ trên máy thử riêng |

## Game văng do card đồ họa: cách tách nguyên nhân

**Cập nhật 01-01-2027, đã có cách tránh:** `r.Lumen.DiffuseIndirect.AsyncCompute=0` trong `DefaultEngine.ini`. Cả 3 báo cáo ngày 25-12 và 2 báo cáo đầu của ngày 01-01 chứa cùng một shader (hash `1436734275071385212`, tìm trong tệp `.nv-gpudmp`): đọc địa chỉ 0 ngay sau khi mở map, lúc Lumen chạy async song song với tính bóng Nanite. Vậy không do lâu đài hay lửa.

| Bản, cửa sổ thật | Lần mở | Văng |
|---|---|---|
| `dvk_laudai_0101c_deve`, chưa tắt | 8 | 4 |
| `dvk_laudai_0101d_deve`, đã tắt | 7 | 0 |

Giá phải trả: P14 từ 90 xuống 82 hình/giây (đo liền nhau, mỗi bản một lượt). Có báo cáo gần giống trên diễn đàn Unreal cho bản 5.8 (chủ đề 2857439, 2874052, 2836649); Epic chưa trả lời. Khi lên engine hoặc driver mới thì thử bật lại. Lượt thử ẩn (`-RenderOffscreen`) chưa lần nào gặp lỗi này, nên phải thử bằng cửa sổ thật.

Phần dưới là ghi chép ngày 25-12.

Ngày 25-12-2026 bản Shipping `dvk_20261225_1557_ship` văng 2 lần (`GPUCrash`, 16:01 và 16:05). Windows ghi `nvlddmkm` mã 153 cùng lúc. **Nguyên nhân chưa tìm ra.**

1. Tìm báo cáo ở `%LOCALAPPDATA%\DaoVongKiem\Saved\Crashes` (Shipping) và sự kiện `nvlddmkm` trong Event Viewer, mục System. Shipping không có log nên đây là hai nguồn duy nhất.
2. Đừng kết luận từ một nhóm lượt chạy liền nhau: lỗi dồn theo từng lúc. Chạy **xen kẽ** bản cũ và bản mới, mỗi lần đổi một thứ (`Luu_tu_nhap/mo_that.sh`).
3. Đếm riêng "card báo lỗi" và "game văng". Phần lớn lượt có lỗi 153 game vẫn chạy.

| Trường hợp (cửa sổ thật, mở như lần đầu, 16 giây) | Lượt có lỗi 153 | Văng |
|---|---|---|
| Bản 15:57, lúc 16:08 | 3/3 | 0 |
| Bản 15:57, chạy lại lúc 16:17 | 0/3 | 0 |
| Bản 15:57, tắt hiệu ứng (`-DVKKhongFX`) | 0/3 | 0 |
| Bản 15:57, tắt tự chỉnh (`-DVKNoAuto`) | 1/3 | 0 |
| Bản 24-12, chưa có lửa | 1/6 | 0 |
| Bản 16:17 (đang giao) | 0/3 | 0 |

Đọc được: lửa và bước tự chỉnh đều không phải nguyên nhân duy nhất. Số lượt quá ít để nói bản 16:17 đã hết lỗi. Nghi driver hoặc card quá tải vì chương trình khác dùng chung (VRAM lên 9,0/10 GB) **(chưa chứng minh)**.

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Bản gói thiếu nhân vật, âm thanh | nạp bằng chuỗi | `DirectoriesToAlwaysCook` |
| Thư mục nội dung mới biến mất khỏi gói | `cau_hinh.py --ghi` ghi lại danh sách cook, xóa dòng thêm tay trong `.ini` | thêm thư mục vào chính `cau_hinh.py` |
| Kiểm cửa sổ báo 0 cổng nhưng không có ảnh | game đã thoát trước lúc đo | script phải kiểm `HasExited` (`cua_so_lua.ps1`) |
| Bản gói chạy mã cũ | DLL editor hoặc bản game cũ hơn nguồn | biên dịch cả hai, so băm nguồn |
| "Tệp lạ" khi kiểm bản dựng | game ghi `Saved/` khi chạy ngay trong thư mục bản dựng | chạy từ bản chép |
| Lượt UE khác chạy cùng lúc cook (phòng trước) | tranh tệp Content và DLL, bản dựng lẫn hai trạng thái | khóa chung cho mọi lượt UE, build ưu tiên trước |
| Tham số `K:\...` bị đổi khi gọi từ Git Bash | MSYS | `export MSYS_NO_PATHCONV=1`, gọi qua `cmd /c` |
| Mở game thấy vật hiện dần | PSO precache hoãn vẽ vật chưa có shader (`r.PSOPrecache.ProxyCreationStrategy=1`) **(suy ra từ mã nguồn)** | báo trước cho người chơi; không phải thiếu nội dung |

## Gửi máy khác

- Gửi **cả thư mục `Windows`**, không chỉ tệp `.exe`. Bản Shipping mẫu: thư mục 783 MB, zip 620 MB.
- Máy nhận cần Windows 10/11 64-bit, card DirectX 12 có Shader Model 6. Thiếu thư viện thì chạy `Engine\Extras\Redist\en-us\vc_redist.x64.exe` trong gói.
- SmartScreen sẽ cảnh báo vì tệp chưa ký số: chọn More info, Run anyway. Bản Development có thể hỏi tường lửa, thêm một lý do để gửi Shipping.
- Kèm tệp hướng dẫn chữ thường (`HUONG_DAN_CHOI.txt`): cách mở, phím, lần đầu có thể giật.
- Trước khi đăng công khai, kiểm quyền dùng model, concept, animation, âm thanh.
- Gửi mã nguồn thì lọc token và `DefaultRemoteControl.ini` (`gom_ban_giao.py`).

## Chưa giải quyết

- Chưa thử trên máy nào khác. Mọi số trên đều từ một máy đã có cache shader.
- Bản Shipping dùng CPU cao suốt 45 s đầu (khoảng 13 luồng), đoán là dựng shader, chưa rõ lúc nào hạ **(chưa kiểm)**.
- Lỗi card đồ họa ở mục trên: chưa rõ nguyên nhân. Module `DVKFire` thì đã chạy đúng trong bản gói 25-12-2026.
- Chưa đo thời gian mở game nguội và chưa thử nâng cấp đè lên bản cũ.

## Bài học từ làng chợ cháy (31-12-2026)
- **Bài thử đọc CSV ngoài `Content` sẽ báo 0 lỗi mà không đi mét nào trong bản đóng gói.** Tổng kết ghi kẹt 0, rơi 0 vì quãng đường là 0. Luôn kiểm `quang=` trước khi tin.
- Cách chạy: chép `kit/reference/thu_lang.csv` vào `Build/<mã bản>/kit/reference/`. Chỗ này nằm ngoài `Windows/` nên không lọt vào bản gửi đi.
- Tài nguyên nạp bằng đường dẫn chuỗi (ảnh mini map) đặt trong thư mục có `DirectoriesToAlwaysCook`, như `/Game/DVK/V2/FX`.

## Bài học từ lâu đài đổ nát (01-01-2027)

- **Sửa C++ xong phải biên dịch editor trước khi đóng gói.** `dong_goi.sh` chờ DLL khớp mã nguồn; có lần nó đứng im 27 phút. Giờ nó in `DANG CHO`. Việc chạy nền quá gấp đôi thời gian thường lệ thì mở log ra xem.
- **Thêm thư mục nạp bằng chuỗi thì thêm vào `DirectoriesToAlwaysCook` ngay.** Chế độ phép (`/Game/DVK/Phep`) suýt mất hết hình và tiếng trong bản gói.
- **Mang tệp lộ trình theo bản gói khi thử đi bộ:** chép `kit/reference/*.csv` vào cạnh `Windows/`, rồi kiểm `quang=` khác 0.
- **Thử mở bằng cửa sổ thật nhiều lần**, không chỉ chạy ẩn. Lỗi treo card chưa từng hiện ở lượt chạy ẩn.

## Nguồn

- Script: `<DA>\pipeline\dong_goi\` gồm `dong_goi.sh`, `cau_hinh.py`, `ubt_game.bat`, `uat.bat`, `ban_ke.py`, `game.sh`, `chay_thu.sh`, `kiem_log.py`, `kiem_plugin.py`, `kiem_dieu_khien.py`, `nghe_cong.ps1`, `cua_so.ps1`, `mo_game.sh`, `thu_editor.sh`, `gom_ban_giao.py`, `HUONG_DAN_CHOI.txt`.
- Kết quả: `<DA>\kit\reports\A23\01\chay_thu.txt`, `dong_goi_tom_tat.txt`, `dong_goi_tom_tat_0104.txt`, `<DA>\Build\dvk_20261224_0134_ship\build_manifest.json`.
- Cấu hình: `<DA>\Unreal\DaoVongKiem\Config\DefaultGame.ini`, `<DA>\Unreal\DaoVongKiem\DaoVongKiem.uproject`.
