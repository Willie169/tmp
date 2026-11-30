## Install Office with Office Tool and Activate Office with Ohook or KMS Host

### Install Office

1. Download the latest Office Tool with runtime of your architecture with runtime from [https://github.com/YerongAI/Office-Tool](https://github.com/YerongAI/Office-Tool)'s latest release.
2. Extract it.
3. Open the `Office Tool Plus.exe`.
4. Go to `Toolbox` from the sidebar.
5. Click `Office tools > Remove Office > Remove` and click `Yes`.
6. Go to `Deploy` from the sidebar.
7. Configure `Deploy Office > Deployment mode` to `Install`.
8. Configure `Deploy Office > Architecture` to your architecture.
9. Configure `Deploy Office > Update channel` to latest `Office <year> Perpetual Enterprise`.
10. Configure `Deploy Office > Installation module` to `Office Deployment Tool`.
11. Toggle on `Deploy Office > Create desktop shortcuts` if you want.
12. Click `Deploy > Products > Add product`, and select the product you want, latest `Office LTSC Professional Plus <year> - Volume License` is recommended.
13. Under `Deploy > Products > Applications`, toggle on the applications you want.
14. Click `Deploy > Languages > Add languages`, and select the languages you want.
15. Click `Deploy Office > Start deploy`.
16. Wait for the deployment to end.
17. Go to `Activate` from the sidebar.
18. Pull down the `Licenses management`, click `Install licenses > Install`, and select the product you selected in `Deploy > Products > Add product`.

### Activate with Ohook

1. Click the Start Menu, type PowerShell, and open it.
2. Copy and paste the code below and press Enter:
    ```
    irm https://get.activated.win | iex
    ```
    The `irm` command in PowerShell downloads a script from a specified URL, and the `iex` command executes it.
3. In the menu that appears, type the number corresponding to one of the Green options.

The content of <https://get.activated.win> is as below as of December 1, 2026.
```
# This script is hosted on <b>https://get.activated.win</b> for <b>https://massgrave.dev</b><br><br>
# Having trouble launching this script? Check <a href="https://massgrave.dev">https://massgrave.dev</a> for help.<hr><pre>

if (-not $args) {
    Write-Host
    Write-Host 'Need help? Check our homepage: ' -NoNewline
    Write-Host 'https://massgrave.dev' -ForegroundColor Green
    Write-Host
}

& {
    $psv = (Get-Host).Version.Major
    $troubleshoot = 'https://massgrave.dev/troubleshoot'

    if ($ExecutionContext.SessionState.LanguageMode.value__ -ne 0) {
        $ExecutionContext.SessionState.LanguageMode
        Write-Host "PowerShell is not running in Full Language Mode."
        Write-Host "Help - https://massgrave.dev/fix_powershell" -ForegroundColor White -BackgroundColor Blue
        return
    }

    try {
        [void][System.AppDomain]::CurrentDomain.GetAssemblies(); [void][System.Math]::Sqrt(144)
    }
    catch {
        Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host "Powershell failed to load .NET command."
        Write-Host "Help - https://massgrave.dev/in-place_repair_upgrade" -ForegroundColor White -BackgroundColor Blue
        return
    }

    function Check3rdAV {
        $cmd = if ($psv -ge 3) { 'Get-CimInstance' } else { 'Get-WmiObject' }
        $avList = & $cmd -Namespace root\SecurityCenter2 -Class AntiVirusProduct | Where-Object { $_.displayName -notlike '*windows*' } | Select-Object -ExpandProperty displayName

        if ($avList) {
            Write-Host '3rd party Antivirus might be blocking the script - ' -ForegroundColor White -BackgroundColor Blue -NoNewline
            Write-Host " $($avList -join ', ')" -ForegroundColor DarkRed -BackgroundColor White
        }
    }

    function CheckFile {
        param ([string]$FilePath)
        if (-not (Test-Path $FilePath)) {
            Check3rdAV
            Write-Host "Failed to create MAS file in temp folder, aborting!"
            Write-Host "Help - $troubleshoot" -ForegroundColor White -BackgroundColor Blue
            throw
        }
    }

    try { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12 } catch {}

    $URLs = @(
        'https://raw.githubusercontent.com/massgravel/Microsoft-Activation-Scripts/6cfd6f455ffb4983ce567231d800f08c44c39f00/MAS/All-In-One-Version-KL/MAS_AIO.cmd',
        'https://dev.azure.com/massgrave/Microsoft-Activation-Scripts/_apis/git/repositories/Microsoft-Activation-Scripts/items?path=/MAS/All-In-One-Version-KL/MAS_AIO.cmd&versionType=Commit&version=6cfd6f455ffb4983ce567231d800f08c44c39f00',
        'https://git.activated.win/Microsoft-Activation-Scripts/plain/MAS/All-In-One-Version-KL/MAS_AIO.cmd?id=6cfd6f455ffb4983ce567231d800f08c44c39f00'
    )
    Write-Progress -Activity "Downloading..." -Status "Please wait"
    $errors = @()
    foreach ($URL in $URLs | Sort-Object { Get-Random }) {
        try {
            if ($psv -ge 3) {
                $response = Invoke-RestMethod $URL
            }
            else {
                $w = New-Object Net.WebClient
                $response = $w.DownloadString($URL)
            }
            break
        }
        catch {
            $errors += $_
        }
    }
    Write-Progress -Activity "Downloading..." -Status "Done" -Completed

    if (-not $response) {
        Check3rdAV
        foreach ($err in $errors) {
            Write-Host "Error: $($err.Exception.Message)" -ForegroundColor Red
        }
        Write-Host "Failed to retrieve MAS from any of the available repositories, aborting!"
        Write-Host "Check if antivirus or firewall is blocking the connection."
        Write-Host "Help - $troubleshoot" -ForegroundColor White -BackgroundColor Blue
        return
    }

    # Verify script integrity
    $releaseHash = 'FDB7D70AE8A9577C5C6B0B2947ED93E664AC4E2C7A58BBF3DB9ABE9D2F6B9F01'
    $stream = New-Object IO.MemoryStream
    $writer = New-Object IO.StreamWriter $stream
    $writer.Write($response)
    $writer.Flush()
    $stream.Position = 0
    $hash = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($stream)) -replace '-'
    if ($hash -ne $releaseHash) {
        Write-Warning "Hash ($hash) mismatch, aborting!`nReport this issue at $troubleshoot"
        $response = $null
        return
    }

    # Check for AutoRun registry which may create issues with CMD
    $paths = "HKCU:\SOFTWARE\Microsoft\Command Processor", "HKLM:\SOFTWARE\Microsoft\Command Processor"
    foreach ($path in $paths) { 
        if (Get-ItemProperty -Path $path -Name "Autorun" -ErrorAction SilentlyContinue) { 
            Write-Warning "Autorun registry found, CMD may crash! `nManually copy-paste the below command to fix...`nRemove-ItemProperty -Path '$path' -Name 'Autorun'"
        } 
    }

    $rand = [Guid]::NewGuid().Guid
    $isAdmin = [bool]([Security.Principal.WindowsIdentity]::GetCurrent().Groups -match 'S-1-5-32-544')
    $FilePath = if ($isAdmin) { "$env:SystemRoot\Temp\MAS_$rand.cmd" } else { "$env:USERPROFILE\AppData\Local\Temp\MAS_$rand.cmd" }
    Set-Content -Path $FilePath -Value "@::: $rand `r`n$response"
    CheckFile $FilePath

    $env:ComSpec = "$env:SystemRoot\system32\cmd.exe"
    $chkcmd = & $env:ComSpec /c "echo CMD is working"
    if ($chkcmd -notcontains "CMD is working") {
        Write-Warning "cmd.exe is not working.`nReport this issue at $troubleshoot"
    }

    if ($psv -lt 3) {
        if (Test-Path "$env:SystemRoot\Sysnative") {
            Write-Warning "Command is running with x86 Powershell, run it with x64 Powershell instead..."
            return
        }
        $p = Start-Process -FilePath $env:ComSpec -ArgumentList "/c """"$FilePath"" -el -qedit $args""" -Verb RunAs -PassThru
        $p.WaitForExit()
    }
    else {
        Start-Process -FilePath $env:ComSpec -ArgumentList "/c """"$FilePath"" -el $args""" -Wait -Verb RunAs
    }	
	
    CheckFile $FilePath
    Remove-Item -Path $FilePath
} @args
```

### Activate with KMS Host

1. Visit [https://monitor.yerong.org/kms](https://monitor.yerong.org/kms) in a browser, copy a `KMS Host` with higher success rate and lower average time.
2. Go back to `Office Tool Plus.exe`'s `Activate` tab.
3. Paste the link you copied to the blank in `KMS management > KMS host`.
4. Click `KMS management > Set host`.
5. Click `Licenses management > Activate`.
6. If `Product activation successful`, congratulations; otherwise, choose another `KMS Host` and repeat the steps.

The content of <https://monitor.yerong.org/kms> is as below as of March 26, 2026.

<table class="table table-striped table-hover table-bordered" id="kmsTableTemplate" style="display: table;">
                <thead>
                    <tr>
                        <th data-i18n="table_host">KMS Host</th>
                        <th data-i18n="table_rate">Success Rate</th>
                        <th data-i18n="table_recent">Recent</th>
                        <th data-i18n="table_success">Success</th>
                        <th data-i18n="table_fail">Failed</th>
                        <th data-i18n="table_time">Average Time</th>
                        <th data-i18n="table_date">Date</th>
                    </tr>
                </thead>
                <tbody id="kmsTableBody"><tr class=""><td><a href="https://kms.loli.beer" target="_blank">kms.loli.beer</a></td><td>100%</td><td title="Result: Success. Server: 23.102.232.100:1688. Latency: 503ms
Result: Success. Server: 23.102.232.100:1688. Latency: 382ms
Result: Success. Server: 23.102.232.100:1688. Latency: 379ms
Result: Success. Server: 23.102.232.100:1688. Latency: 741ms
Result: Success. Server: 23.102.232.100:1688. Latency: 401ms
Result: Success. Server: 23.102.232.100:1688. Latency: 389ms
Result: Success. Server: 23.102.232.100:1688. Latency: 1384ms
Result: Success. Server: 23.102.232.100:1688. Latency: 401ms
Result: Success. Server: 23.102.232.100:1688. Latency: 414ms
Result: Success. Server: 23.102.232.100:1688. Latency: 416ms
">100%</td><td>676</td><td>0</td><td>541ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://moe.best/kms.html" target="_blank">kms.loli.best</a></td><td>99%</td><td title="Result: Success. Server: 106.55.134.25:1688. Latency: 146ms
Result: Success. Server: 106.55.134.25:1688. Latency: 153ms
Result: Success. Server: 106.55.134.25:1688. Latency: 153ms
Result: Success. Server: 106.55.134.25:1688. Latency: 179ms
Result: Success. Server: 106.55.134.25:1688. Latency: 157ms
Result: Success. Server: 106.55.134.25:1688. Latency: 140ms
Result: Success. Server: 106.55.134.25:1688. Latency: 132ms
Result: Success. Server: 106.55.134.25:1688. Latency: 185ms
Result: Success. Server: 106.55.134.25:1688. Latency: 1220ms
Result: Success. Server: 106.55.134.25:1688. Latency: 143ms
">100%</td><td>673</td><td>3</td><td>260ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://blog.03k.org/post/kms.html" target="_blank">kms.03k.org</a></td><td>99%</td><td title="Result: Success. Server: 1.12.54.119:1688. Latency: 139ms
Result: Success. Server: 1.12.54.119:1688. Latency: 125ms
Result: Success. Server: 1.12.54.119:1688. Latency: 136ms
Result: Success. Server: 1.12.54.119:1688. Latency: 179ms
Result: Success. Server: 1.12.54.119:1688. Latency: 140ms
Result: Success. Server: 1.12.54.119:1688. Latency: 121ms
Result: Success. Server: 1.12.54.119:1688. Latency: 143ms
Result: Success. Server: 1.12.54.119:1688. Latency: 148ms
Result: Success. Server: 1.12.54.119:1688. Latency: 129ms
Result: Success. Server: 1.12.54.119:1688. Latency: 142ms
">100%</td><td>675</td><td>1</td><td>140ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://luodaoyi.com/posts/kms/" target="_blank">kms.luody.info</a></td><td>100%</td><td title="Result: Success. Server: 124.90.25.61:1688. Latency: 211ms
Result: Success. Server: 124.90.25.61:1688. Latency: 241ms
Result: Success. Server: 124.90.25.61:1688. Latency: 146ms
Result: Success. Server: 124.90.25.61:1688. Latency: 145ms
Result: Success. Server: 124.90.25.61:1688. Latency: 177ms
Result: Success. Server: 124.90.25.61:1688. Latency: 171ms
Result: Success. Server: 124.90.25.61:1688. Latency: 212ms
Result: Success. Server: 124.90.25.61:1688. Latency: 160ms
Result: Success. Server: 124.90.25.61:1688. Latency: 145ms
Result: Success. Server: 124.90.25.61:1688. Latency: 242ms
">100%</td><td>676</td><td>0</td><td>185ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://www.sixyin.com/506.html" target="_blank">kms.sixyin.com</a></td><td>100%</td><td title="Result: Success. Server: 121.4.72.85:1688. Latency: 223ms
Result: Success. Server: 121.4.72.85:1688. Latency: 297ms
Result: Success. Server: 121.4.72.85:1688. Latency: 136ms
Result: Success. Server: 121.4.72.85:1688. Latency: 371ms
Result: Success. Server: 121.4.72.85:1688. Latency: 256ms
Result: Success. Server: 121.4.72.85:1688. Latency: 233ms
Result: Success. Server: 121.4.72.85:1688. Latency: 210ms
Result: Success. Server: 121.4.72.85:1688. Latency: 157ms
Result: Success. Server: 121.4.72.85:1688. Latency: 175ms
Result: Success. Server: 121.4.72.85:1688. Latency: 234ms
">100%</td><td>676</td><td>0</td><td>229ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://www.cgtsoft.com/archives/8/" target="_blank">kms.cgtsoft.com</a></td><td>99%</td><td title="Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 2619ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 2589ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 2528ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 964ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 1589ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 1009ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 6248ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 808ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 767ms
Result: Success. Server: [2400:f880:1b:b794:fce0:4b12:6918:bf0b]:1688. Latency: 2367ms
">100%</td><td>672</td><td>4</td><td>2148ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://blog.moeyuuko.top/2018/11/10/675/" target="_blank">kms.moeyuuko.com</a></td><td>99%</td><td title="Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 5234ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 888ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 819ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 889ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 911ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 8116ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 1124ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 999ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 990ms
Result: Success. Server: [2603:c024:450f:9a00:69d1:5b15:e2f4:f6a7]:1688. Latency: 931ms
">100%</td><td>673</td><td>3</td><td>2090ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://kms.cangshui.net/" target="_blank">kms-default.cangshui.net</a></td><td>99%</td><td title="Result: Success. Server: 185.213.174.199:1688. Latency: 1105ms
Result: Success. Server: 185.213.174.199:1688. Latency: 876ms
Result: Success. Server: 185.213.174.199:1688. Latency: 4373ms
Result: Success. Server: 185.213.174.199:1688. Latency: 7516ms
Result: Success. Server: 185.213.174.199:1688. Latency: 1175ms
Result: Success. Server: 185.213.174.199:1688. Latency: 1039ms
Result: Success. Server: 185.213.174.199:1688. Latency: 1028ms
Result: Success. Server: 185.213.174.199:1688. Latency: 942ms
Result: Success. Server: 185.213.174.199:1688. Latency: 1621ms
Result: Success. Server: 185.213.174.199:1688. Latency: 965ms
">100%</td><td>672</td><td>4</td><td>2064ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://www.moerats.com/kms/" target="_blank">kms.moerats.com</a></td><td>100%</td><td title="Result: Success. Server: 70.37.61.117:1688. Latency: 938ms
Result: Success. Server: 70.37.61.117:1688. Latency: 971ms
Result: Success. Server: 70.37.61.117:1688. Latency: 976ms
Result: Success. Server: 70.37.61.117:1688. Latency: 1198ms
Result: Success. Server: 70.37.61.117:1688. Latency: 1146ms
Result: Success. Server: 70.37.61.117:1688. Latency: 16302ms
Result: Success. Server: 70.37.61.117:1688. Latency: 954ms
Result: Success. Server: 70.37.61.117:1688. Latency: 822ms
Result: Success. Server: 70.37.61.117:1688. Latency: 937ms
Result: Success. Server: 70.37.61.117:1688. Latency: 927ms
">100%</td><td>676</td><td>0</td><td>2517ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://www.ben-zhu.top/kms" target="_blank">kms.ben-zhu.top</a></td><td>99%</td><td title="Result: Success. Server: 111.119.235.233:1688. Latency: 616ms
Result: Success. Server: 111.119.235.233:1688. Latency: 602ms
Result: Success. Server: 111.119.235.233:1688. Latency: 580ms
Result: Success. Server: 111.119.235.233:1688. Latency: 618ms
Result: Success. Server: 111.119.235.233:1688. Latency: 636ms
Result: Success. Server: 111.119.235.233:1688. Latency: 561ms
Result: Success. Server: 111.119.235.233:1688. Latency: 691ms
Result: Success. Server: 111.119.235.233:1688. Latency: 589ms
Result: Success. Server: 111.119.235.233:1688. Latency: 589ms
Result: Success. Server: 111.119.235.233:1688. Latency: 617ms
">100%</td><td>674</td><td>2</td><td>609ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://kms.cx/" target="_blank">s1.kms.cx</a></td><td>100%</td><td title="Result: Success. Server: 39.105.161.14:1688. Latency: 287ms
Result: Success. Server: 39.105.161.14:1688. Latency: 254ms
Result: Success. Server: 39.105.161.14:1688. Latency: 162ms
Result: Success. Server: 39.105.161.14:1688. Latency: 175ms
Result: Success. Server: 39.105.161.14:1688. Latency: 295ms
Result: Success. Server: 39.105.161.14:1688. Latency: 241ms
Result: Success. Server: 39.105.161.14:1688. Latency: 391ms
Result: Success. Server: 39.105.161.14:1688. Latency: 172ms
Result: Success. Server: 39.105.161.14:1688. Latency: 160ms
Result: Success. Server: 39.105.161.14:1688. Latency: 268ms
">100%</td><td>676</td><td>0</td><td>240ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://kms.xdym11235.com/" target="_blank">win.xdym11235.com</a></td><td>100%</td><td title="Result: Success. Server: 162.14.106.167:1688. Latency: 136ms
Result: Success. Server: 162.14.106.167:1688. Latency: 127ms
Result: Success. Server: 162.14.106.167:1688. Latency: 133ms
Result: Success. Server: 162.14.106.167:1688. Latency: 147ms
Result: Success. Server: 162.14.106.167:1688. Latency: 135ms
Result: Success. Server: 162.14.106.167:1688. Latency: 138ms
Result: Success. Server: 162.14.106.167:1688. Latency: 141ms
Result: Success. Server: 162.14.106.167:1688. Latency: 138ms
Result: Success. Server: 162.14.106.167:1688. Latency: 125ms
Result: Success. Server: 162.14.106.167:1688. Latency: 140ms
">100%</td><td>676</td><td>0</td><td>136ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://akams.cn/kms/" target="_blank">kms.akams.cn</a></td><td>99%</td><td title="Result: Success. Server: 106.75.215.203:1688. Latency: 1258ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1236ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1178ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1191ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1311ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1317ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1248ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1195ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1217ms
Result: Success. Server: 106.75.215.203:1688. Latency: 1274ms
">100%</td><td>675</td><td>1</td><td>1242ms</td><td>03/26/2026</td></tr><tr class=""><td><a href="https://kms-project.msguides.com/" target="_blank">kms8.msguides.com</a></td><td>70%</td><td title="Result: Success. Server: 23.226.136.46:1688. Latency: 826ms
Result: Failed. Server: 23.226.136.46:1688
Result: Failed. Server: 23.226.136.46:1688
Result: Failed. Server: 23.226.136.46:1688
Result: Success. Server: 23.226.136.46:1688. Latency: 779ms
Result: Success. Server: 23.226.136.46:1688. Latency: 922ms
Result: Success. Server: 23.226.136.46:1688. Latency: 1013ms
Result: Failed. Server: 23.226.136.46:1688
Result: Success. Server: 23.226.136.46:1688. Latency: 3288ms
Result: Success. Server: 23.226.136.46:1688. Latency: 779ms
">60%</td><td>474</td><td>202</td><td>1267ms</td><td>03/26/2026</td></tr><tr class=""><td>kms.000606.xyz</td><td>100%</td><td title="Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 153ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 135ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 428ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 163ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 579ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 209ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 214ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 416ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 147ms
Result: Success. Server: [2402:4e00:c013:a000:5868:c1a0:688e:0]:1688. Latency: 423ms
">100%</td><td>676</td><td>0</td><td>286ms</td><td>03/26/2026</td></tr><tr class=""><td>kms.kmzs123.cn</td><td>100%</td><td title="Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 151ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 193ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 226ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 220ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 200ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 142ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 183ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 261ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 225ms
Result: Success. Server: [240d:c000:f000:ea00:8808:45fa:125a:0]:1688. Latency: 477ms
">100%</td><td>676</td><td>0</td><td>227ms</td><td>03/26/2026</td></tr><tr class=""><td>kms.bige0.com</td><td>100%</td><td title="Result: Success. Server: 106.15.73.68:1688. Latency: 169ms
Result: Success. Server: 106.15.73.68:1688. Latency: 171ms
Result: Success. Server: 106.15.73.68:1688. Latency: 132ms
Result: Success. Server: 106.15.73.68:1688. Latency: 134ms
Result: Success. Server: 106.15.73.68:1688. Latency: 225ms
Result: Success. Server: 106.15.73.68:1688. Latency: 233ms
Result: Success. Server: 106.15.73.68:1688. Latency: 236ms
Result: Success. Server: 106.15.73.68:1688. Latency: 147ms
Result: Success. Server: 106.15.73.68:1688. Latency: 171ms
Result: Success. Server: 106.15.73.68:1688. Latency: 238ms
">100%</td><td>676</td><td>0</td><td>185ms</td><td>03/26/2026</td></tr><tr class=""><td>kms.litbear.cn</td><td>99%</td><td title="Result: Success. Server: 27.12.139.36:1688. Latency: 244ms
Result: Success. Server: 27.12.139.36:1688. Latency: 275ms
Result: Success. Server: 27.12.139.36:1688. Latency: 1234ms
Result: Success. Server: 27.12.139.36:1688. Latency: 231ms
Result: Success. Server: 27.12.139.36:1688. Latency: 355ms
Result: Success. Server: 27.12.139.36:1688. Latency: 317ms
Result: Success. Server: 27.12.139.36:1688. Latency: 245ms
Result: Success. Server: 27.12.139.36:1688. Latency: 215ms
Result: Success. Server: 27.12.139.36:1688. Latency: 194ms
Result: Success. Server: 27.12.139.36:1688. Latency: 275ms
">100%</td><td>675</td><td>1</td><td>358ms</td><td>03/26/2026</td></tr><tr class=""><td>kms.ddddg.cn</td><td>88%</td><td title="Result: Success. Server: 107.189.14.253:1688. Latency: 1273ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1173ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1957ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1102ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1140ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1172ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1185ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1065ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1093ms
Result: Success. Server: 107.189.14.253:1688. Latency: 1182ms
">100%</td><td>598</td><td>78</td><td>1234ms</td><td>03/26/2026</td></tr></tbody>
            </table>

Copyright © 2016 - 2026 Yerong の小窝. All Rights Reserved.

### Sources

* <https://get.activated.win>
* <https://github.com/YerongAI/Office-Tool>
* <https://massgrave.dev>
* <https://monitor.yerong.org/kms>
* <https://otp.landian.vip>
* <https://www.youtube.com/watch?v=dzVzavyVwC4>
