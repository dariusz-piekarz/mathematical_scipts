function Test-AtlasPython {
    param([string]$Executable)
    if (-not (Test-Path -LiteralPath $Executable -PathType Leaf)) { return $false }
    $ErrorActionPreference = 'Continue'
    try {
        & $Executable -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' > $null 2> $null
        return ($? -and $LASTEXITCODE -eq 0)
    } catch { return $false }
}

function Find-AtlasInstalledPython {
    # Prefer an installed interpreter before downloading a managed one.
    $command = Get-Command python -CommandType Application -ErrorAction SilentlyContinue
    if ($command -and (Test-AtlasPython $command.Source)) { return $command.Source }
    $command = Get-Command py -CommandType Application -ErrorAction SilentlyContinue
    if ($command) {
        $ErrorActionPreference = 'Continue'
        try {
            # The launcher selects an installed Python 3; do not require 3.13.
            $candidate = & $command.Source -3 -c 'import sys; print(sys.executable)' 2> $null
            if ($LASTEXITCODE -eq 0 -and $candidate -is [string] -and
                (Test-AtlasPython $candidate)) { return $candidate }
        } catch { }
    }
    return $null
}

function Initialize-AtlasPython {
    param([Parameter(Mandatory=$true)][string]$Root, [string]$BasePython)
    $Root = (Resolve-Path -LiteralPath $Root).Path
    $environment = Join-Path $Root '.venv'
    $executable = Join-Path $environment 'Scripts\python.exe'
    if (Test-AtlasPython $executable) { return $executable }

    $uv = Get-Command uv -CommandType Application -ErrorAction SilentlyContinue
    if (-not $BasePython) {
        $BasePython = Find-AtlasInstalledPython
        if (-not $BasePython -and $uv) {
            # Managed-only discovery avoids a broken python.exe shim on PATH.
            $previousPreference = $ErrorActionPreference
            try {
                $ErrorActionPreference = 'Continue'
                $BasePython = & $uv.Source python find --managed-python 3.13 2> $null
                $found = $LASTEXITCODE -eq 0
            } finally { $ErrorActionPreference = $previousPreference }
            if (-not $found) {
                & $uv.Source python install 3.13 | Out-Host
                if ($LASTEXITCODE -ne 0) { throw 'Could not prepare Python 3.13 with uv.' }
                $BasePython = & $uv.Source python find --managed-python 3.13
            }
        }
    }
    if (-not $BasePython -or -not (Test-AtlasPython $BasePython)) {
        throw 'No working Python 3.10+ found. Install Python 3.13 or uv, or pass -BasePython with a working interpreter path.'
    }

    if (Test-Path -LiteralPath $environment) {
        $item = Get-Item -LiteralPath $environment -Force
        if ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
            throw 'The unusable .venv is a link; repair its target explicitly.'
        }
        $backup = Join-Path $Root ('.venv.unusable-' + [guid]::NewGuid().ToString('N'))
        # Both absolute paths are fixed children of the resolved app directory.
        Move-Item -LiteralPath $environment -Destination $backup
        Write-Host "Preserved unusable Python environment: $backup"
    }
    if ($uv) {
        & $uv.Source venv --python $BasePython $environment | Out-Host
    } else {
        & $BasePython -m venv $environment | Out-Host
    }
    if ($LASTEXITCODE -ne 0 -or -not (Test-AtlasPython $executable)) {
        throw 'The new application Python could not start. Any previous environment remains in its .venv.unusable-* backup.'
    }
    return $executable
}
