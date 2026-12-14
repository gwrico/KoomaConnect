# Dipakai oleh Jalankan_KoomaConnect.bat (-Aksi cek) dan Matikan_KoomaConnect.bat (-Aksi matikan).
param(
    [ValidateSet("cek", "matikan")] [string]$Aksi = "cek",
    [int]$Port = 0
)

$root = Split-Path -Parent $PSScriptRoot
if ($Port -le 0) {
    $Port = 8877
    try { $cfg = Get-Content (Join-Path $root "config.json") -Raw | ConvertFrom-Json; if ($cfg.port) { $Port = [int]$cfg.port } } catch {}
}

function Test-Bridge {
    try {
        $r = Invoke-RestMethod "http://127.0.0.1:$Port/status" -TimeoutSec 2
        return ($r.name -eq "KoomaConnect")
    } catch { return $false }
}

if ($Aksi -eq "cek") {
    if (Test-Bridge) { exit 3 } else { exit 0 }
}

if (-not (Test-Bridge)) {
    Write-Host ""
    Write-Host "  Bridge KoomaConnect memang sedang tidak menyala (port $Port)."
    exit 0
}

$owner = @(Get-NetTCPConnection -State Listen -LocalPort $Port -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique)
$all = @(Get-CimInstance Win32_Process)
foreach ($procId in $owner) {
    $p = $all | Where-Object { $_.ProcessId -eq $procId } | Select-Object -First 1
    if (-not $p -or $p.Name -notmatch '^(python|pythonw|py)[\d.]*\.exe$') { continue }
    # kalau dijalankan lewat Jalankan_KoomaConnect.bat, tutup juga jendela cmd-nya
    $target = $p.ProcessId
    $cur = $p
    for ($i = 0; $i -lt 3 -and $cur; $i++) {
        $parent = $all | Where-Object { $_.ProcessId -eq $cur.ParentProcessId } | Select-Object -First 1
        if ($parent -and $parent.Name -eq 'cmd.exe' -and $parent.CommandLine -match 'Jalankan_KoomaConnect') { $target = $parent.ProcessId; break }
        $cur = $parent
    }
    # /T ikut mematikan proses anak (sambungan Roblox Studio dan perintah yang sedang jalan)
    & taskkill.exe /PID $target /T /F *> $null
    if ($target -ne $p.ProcessId) { & taskkill.exe /PID $p.ProcessId /T /F *> $null }
}

Start-Sleep -Milliseconds 800
Write-Host ""
if (Test-Bridge) {
    Write-Host "  Bridge masih menjawab. Tutup jendela 'KoomaConnect Bridge' secara manual." -ForegroundColor Yellow
} else {
    Write-Host "  Bridge KoomaConnect sudah dimatikan." -ForegroundColor Green
}
