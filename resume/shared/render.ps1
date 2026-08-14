<#
    Renders a resume version to PDF using headless Edge (falls back to Chrome).

        .\shared\render.ps1            # the newest version
        .\shared\render.ps1 v0         # newest minor in v0
        .\shared\render.ps1 v0/003     # that specific version

    Exactly one version is rendered per run. Versions are frozen once created
    and their PDFs are committed to git, so there is no bulk rebuild mode --
    nothing ever needs regenerating except the version being worked on.

    Layout: this script lives in shared/, and version folders are two levels
    up-and-over from it -- <major>/<minor>, e.g. v0/000. A major is "v" plus
    digits; a minor is three digits with an optional -slug suffix
    (017-stripe-backend). "Newest" means the highest major, then the highest
    minor inside it, compared numerically -- so gaps left by deleted minors
    are harmless.

    Each version owns its resume.html and resume.css and is rendered
    self-contained; only shared/fonts/ is shared, referenced from each
    version's CSS as ../../shared/fonts/ (CSS url() resolves relative to the
    stylesheet, so the depth here matters).
#>
param(
    [Parameter(Position = 0)][string]$Version
)

$ErrorActionPreference = 'Stop'
# Major folders sit alongside shared/, not inside it.
$root = Split-Path $PSScriptRoot -Parent

# --- locate a browser ------------------------------------------------------
# Note the ${env:...} braces: "$env:ProgramFiles(x86)" would parse as
# $env:ProgramFiles followed by a literal "(x86)", which silently never matches.
$browsers = @(
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe"
)
$exe = $browsers | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $exe) { throw "Neither Edge nor Chrome was found." }
"Browser: $(Split-Path $exe -Leaf)"

# --- discover versions -----------------------------------------------------
# Sort on the parsed number, never on the folder name: "v10" sorts before "v2"
# as text, and a -slug suffix would drag a minor out of order.
function Get-Majors {
    Get-ChildItem $root -Directory |
        Where-Object { $_.Name -match '^v(\d+)$' } |
        ForEach-Object {
            [pscustomobject]@{ Num = [int]$Matches[1]; Name = $_.Name; Path = $_.FullName }
        } | Sort-Object Num
}

function Get-Minors($MajorPath) {
    Get-ChildItem $MajorPath -Directory |
        Where-Object { $_.Name -match '^(\d{3})(-.*)?$' -and (Test-Path (Join-Path $_.FullName 'resume.html')) } |
        ForEach-Object {
            [pscustomobject]@{ Num = [int]$Matches[1]; Name = $_.Name; Path = $_.FullName }
        } | Sort-Object Num
}

$majors = @(Get-Majors)
if (-not $majors) { throw "No major version folders (v<digits>) found in $root." }

if ($Version) {
    # Accept "v0", "v0/003", "v0\003", and "v0/017" for "017-stripe-backend".
    $parts     = $Version -replace '\\', '/' -split '/', 2
    $wantMajor = $parts[0]
    $wantMinor = if ($parts.Count -gt 1) { $parts[1] } else { $null }

    $major = $majors | Where-Object { $_.Name -eq $wantMajor } | Select-Object -First 1
    if (-not $major) { throw "No major version '$wantMajor' in $root. Have: $($majors.Name -join ', ')" }

    $minors = @(Get-Minors $major.Path)
    if (-not $minors) { throw "$($major.Name) contains no minor version with a resume.html." }

    if ($wantMinor) {
        # Match the full folder name first, then fall back to the numeric
        # prefix so a slugged folder can be named by its number alone.
        $target = $minors | Where-Object { $_.Name -eq $wantMinor } | Select-Object -First 1
        if (-not $target -and $wantMinor -match '^\d{1,3}$') {
            $target = $minors | Where-Object { $_.Num -eq [int]$wantMinor } | Select-Object -First 1
        }
        if (-not $target) { throw "No minor '$wantMinor' in $($major.Name). Have: $($minors.Name -join ', ')" }
    }
    else {
        $target = $minors | Select-Object -Last 1
    }
}
else {
    # Newest overall: walk majors high to low, take the first that has minors.
    foreach ($m in ($majors | Sort-Object Num -Descending)) {
        $minors = @(Get-Minors $m.Path)
        if ($minors) { $major = $m; $target = $minors | Select-Object -Last 1; break }
    }
    if (-not $target) { throw "No version folders with a resume.html found under $root." }
}

$label = "$($major.Name)/$($target.Name)"

# Do NOT redirect this process's stderr (2>$null): PowerShell 5.1 wraps native
# stderr lines as ErrorRecords, which $ErrorActionPreference='Stop' turns fatal.
# Quiet the browser at the source instead.
$common = @(
    '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
    '--allow-file-access-from-files', '--disable-extensions',
    '--no-first-run', '--disable-sync', '--disable-logging',
    '--log-level=3', '--disable-features=msEdgeIdentity'
)

function Get-PdfPageCount([string]$Path) {
    $raw = [System.Text.Encoding]::GetEncoding(28591).GetString([System.IO.File]::ReadAllBytes($Path))
    ([regex]::Matches($raw, '/Type\s*/Page(?!s)')).Count
}

# --- render ----------------------------------------------------------------
""
"=== $label ==="
$html = Join-Path $target.Path 'resume.html'
$url  = "file:///" + ($html -replace '\\', '/')
$pdf  = Join-Path $target.Path 'resume.pdf'

# Throwaway profile per run so we never disturb a live browser session.
$prof = Join-Path $env:TEMP ("resume-render-" + [guid]::NewGuid().ToString('N').Substring(0, 8))

try {
    & $exe @common "--print-to-pdf=$pdf" '--no-pdf-header-footer' "--user-data-dir=$prof" $url | Out-Null
    if (-not (Test-Path $pdf)) { throw "PDF was not produced for $label." }
    "PDF  -> $label\resume.pdf  ($([math]::Round((Get-Item $pdf).Length / 1KB)) KB)"

    # The browser preview flows past page boundaries without showing them,
    # so overflow is invisible on screen. Report it from the PDF itself.
    $pages = Get-PdfPageCount $pdf
    if ($pages -eq 1) { "PAGES-> $pages" }
    else { Write-Warning "$label is $pages pages. Tighten spacing in $label\resume.css if it should be one." }
}
finally {
    Remove-Item $prof -Recurse -Force -ErrorAction SilentlyContinue
}
