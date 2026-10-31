param(
    [Parameter(Mandatory=$true)][string]$Python,
    [Parameter(Mandatory=$true)][string]$OutputRoot,
    [Parameter(Mandatory=$true)][string]$HostLabel,
    [Parameter(Mandatory=$true)][string]$SourceRevision
)
$ErrorActionPreference = "Stop"
# External orchestration only; JSON profiles contain data, never executable scripts.
if (Test-Path -LiteralPath $OutputRoot) { throw "Choose a new OutputRoot" }
New-Item -ItemType Directory -Path $OutputRoot | Out-Null
$profilePath = Join-Path $OutputRoot "profile.json"
$runPath = Join-Path $OutputRoot "run"
$rebuiltPath = Join-Path $OutputRoot "rebuilt"
function Invoke-Benchmark {
    param([string]$ResultName, [string[]]$CommandArguments)
    & $Python -m hardware_benchmark @CommandArguments |
        Out-File -LiteralPath (Join-Path $OutputRoot $ResultName) -Encoding utf8
    $code = $LASTEXITCODE
    if ($code -ne 0) { throw "Benchmark command exited $code; inspect $OutputRoot" }
}
Invoke-Benchmark "presets.json" @("rf-profile", "list")
Invoke-Benchmark "created.json" @("rf-profile", "export-preset", "repeatability", "--output", $profilePath)
Invoke-Benchmark "validation.json" @("rf-profile", "validate", $profilePath)
Invoke-Benchmark "preview.json" @("rf-experiment", "preview", $profilePath)
Invoke-Benchmark "execution.json" @("rf-experiment", "run", $profilePath, "--output-dir", $runPath, "--host-label", $HostLabel, "--source-revision", $SourceRevision)
Invoke-Benchmark "export.json" @("rf-experiment", "export", (Join-Path $runPath "evidence"), "--output-dir", $rebuiltPath)
