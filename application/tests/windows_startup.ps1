param([Parameter(Mandatory=$true)][string]$BasePython)
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot '..\scripts\windows_python.ps1')
$temporary = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
$root = Join-Path $temporary ('atlas-startup-test-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $root | Out-Null
try {
    $fresh = Join-Path $root 'fresh app with spaces'
    New-Item -ItemType Directory -Path $fresh | Out-Null
    $first = Initialize-AtlasPython -Root $fresh -BasePython $BasePython
    if (-not (Test-AtlasPython $first)) { throw 'New environment cannot execute Python.' }
    $marker = Join-Path $fresh '.venv\preserve.txt'
    Set-Content -LiteralPath $marker -Value 'existing environment'
    $second = Initialize-AtlasPython -Root $fresh -BasePython (Join-Path $root 'missing.exe')
    if ($first -ne $second -or -not (Test-Path -LiteralPath $marker)) { throw 'Healthy environment was replaced.' }

    $damaged = Join-Path $root 'damaged app'
    New-Item -ItemType Directory -Path (Join-Path $damaged '.venv\Scripts') | Out-Null
    $broken = Join-Path $damaged '.venv\Scripts\python.exe'
    Set-Content -LiteralPath $broken -Value 'fixture: not an executable'
    $repaired = Initialize-AtlasPython -Root $damaged -BasePython $BasePython
    if (-not (Test-AtlasPython $repaired)) { throw 'Damaged environment was not repaired.' }
    $backups = @(Get-ChildItem -LiteralPath $damaged -Directory -Force | Where-Object Name -like '.venv.unusable-*')
    if ($backups.Count -ne 1 -or
        (Get-Content -LiteralPath (Join-Path $backups[0].FullName 'Scripts\python.exe') -Raw).Trim() -ne 'fixture: not an executable') {
        throw 'Previous environment was not preserved intact.'
    }

    $invalid = Join-Path $root 'no working base'
    New-Item -ItemType Directory -Path (Join-Path $invalid '.venv') | Out-Null
    Set-Content -LiteralPath (Join-Path $invalid '.venv\preserve.txt') -Value 'untouched'
    $rejected = $false
    try { Initialize-AtlasPython -Root $invalid -BasePython (Join-Path $root 'missing.exe') | Out-Null }
    catch { $rejected = $true }
    if (-not $rejected -or -not (Test-Path -LiteralPath (Join-Path $invalid '.venv\preserve.txt'))) {
        throw 'Missing base interpreter must fail before moving the old environment.'
    }

    # Native command shims isolate discovery from the host PATH, without
    # downloading Python or modifying an installed launcher.
    $bin = Join-Path $root 'discovery commands'
    New-Item -ItemType Directory -Path $bin | Out-Null
    $savedPath = $env:PATH
    try {
        $env:PATH = $bin
        if ($null -ne (Find-AtlasInstalledPython)) { throw 'Empty PATH must not discover Python.' }
        $shim = Join-Path $bin 'python.cmd'
        Set-Content -LiteralPath $shim -Encoding ASCII -Value @(
            '@echo off', ('"' + $BasePython + '" %*'))
        if ((Find-AtlasInstalledPython) -ne $shim) { throw 'Working PATH Python was not preferred.' }
        Set-Content -LiteralPath $shim -Encoding ASCII -Value @('@echo off', 'exit /b 1')
        $launcher = Join-Path $bin 'py.cmd'
        Set-Content -LiteralPath $launcher -Encoding ASCII -Value @(
            '@echo off', 'if not "%~1"=="-3" exit /b 92',
            ('"' + $BasePython + '" %2 %3'))
        if ((Find-AtlasInstalledPython) -ne $BasePython) {
            throw 'Launcher must accept installed Python 3 when PATH Python is broken.'
        }
        Set-Content -LiteralPath $launcher -Encoding ASCII -Value @('@echo off', 'exit /b 1')
        if ($null -ne (Find-AtlasInstalledPython)) { throw 'Broken launcher must not be accepted.' }
        # Exercise the pip/stdlib path even when uv is installed on the host.
        $stdlib = Join-Path $root 'stdlib environment'
        New-Item -ItemType Directory -Path $stdlib | Out-Null
        $created = Initialize-AtlasPython -Root $stdlib -BasePython $BasePython
        if (-not (Test-AtlasPython $created)) { throw 'Creation without uv failed.' }
    } finally { $env:PATH = $savedPath }
    Write-Output 'ATLAS_WINDOWS_STARTUP_VERIFIED: create, reuse, repair with backup, reject missing base, PATH discovery, py -3 fallback, reject broken launcher, create without uv'
} finally {
    $resolved = [System.IO.Path]::GetFullPath($root)
    if ([System.IO.Path]::GetDirectoryName($resolved) -ne $temporary.TrimEnd('\') -or
        -not ([System.IO.Path]::GetFileName($resolved).StartsWith('atlas-startup-test-'))) {
        throw 'Refusing cleanup outside the test directory.'
    }
    Remove-Item -LiteralPath $resolved -Recurse -Force
}
