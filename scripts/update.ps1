#requires -Version 5.1
<#
    update.ps1 -- 刷新 repos.json 的 stars/forks/时间戳，然后重建 README。

    数据刷新交给 scripts/update.py（走 gh CLI 或 GITHUB_TOKEN），
    表格重建交给 scripts/build_readme.py（纯本地，不联网）。

    用法：
        powershell -ExecutionPolicy Bypass -File scripts/update.ps1
        powershell -ExecutionPolicy Bypass -File scripts/update.ps1 -SkipApi
#>
[CmdletBinding()]
param(
    [switch]$SkipApi,
    [string]$Python = ''
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)

function Resolve-Python {
    if ($Python) { return $Python }
    $candidates = @(
        'python3', 'python',
        'C:\Users\c\.dsh\dsh-runtimes\dsh-next-primary-runtime\dependencies\python\python.exe'
    )
    foreach ($c in $candidates) {
        try {
            $v = & $c -V 2>&1
            if ($LASTEXITCODE -eq 0) { return $c }
        } catch { }
    }
    throw 'python not found; pass -Python <path>'
}

$py = Resolve-Python
Write-Output ("python: " + $py)

if (-not $SkipApi) {
    & $py -u (Join-Path $root 'scripts\update.py')
    if ($LASTEXITCODE -ne 0) { Write-Warning 'update.py returned non-zero; continuing to rebuild README' }
}

& $py -u (Join-Path $root 'scripts\build_readme.py')
if ($LASTEXITCODE -ne 0) { throw 'build_readme.py failed' }

Write-Output 'done'
