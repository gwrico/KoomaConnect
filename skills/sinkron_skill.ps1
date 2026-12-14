# Menyalin semua skill buatan sendiri (Claude Code) ke folder KoomaConnect/skills,
# supaya semua AI di ruang chat (dan pembaca GitHub) memakai aturan yang sama.
# Sumber:
#   ~/.claude/skills/<nama>/                         (skill lokal)
#   ~/.claude/plugins/synced/*/<plugin>/skills/<nama>/ (skill yang disinkron dari akun claude.ai)
# Skill bawaan Anthropic (~/.claude/skills/synced/...) tidak ikut.
# Pakai: pwsh -File KoomaConnect\skills\sinkron_skill.ps1
param([string]$ClaudeDir = (Join-Path $HOME ".claude"))

$target = $PSScriptRoot
$sumber = @()
$lokal = Join-Path $ClaudeDir "skills"
if (Test-Path $lokal) {
    $sumber += Get-ChildItem $lokal -Directory | Where-Object { $_.Name -notin @(".trash", "synced") -and (Test-Path (Join-Path $_.FullName "SKILL.md")) }
}
$plug = Join-Path $ClaudeDir "plugins\synced"
if (Test-Path $plug) {
    $sumber += Get-ChildItem $plug -Directory | ForEach-Object { Get-ChildItem $_.FullName -Directory } |
        ForEach-Object { $s = Join-Path $_.FullName "skills"; if (Test-Path $s) { Get-ChildItem $s -Directory } } |
        Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") }
}

$n = 0
foreach ($d in $sumber) {
    $dst = Join-Path $target $d.Name
    if (Test-Path $dst) { Remove-Item $dst -Recurse -Force }
    Copy-Item $d.FullName $dst -Recurse -Force
    Get-ChildItem $dst -Recurse -Force -Directory -Filter ".in_use" | Remove-Item -Recurse -Force
    $n++
    Write-Host ("  " + $d.Name)
}
Write-Host "$n skill disalin ke $target"
