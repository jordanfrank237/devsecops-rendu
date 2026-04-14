param(
    [string]$BaseDir = $PSScriptRoot,
    [string]$OutDir = (Join-Path $PSScriptRoot "pdf")
)

$pandoc = Join-Path $env:LOCALAPPDATA "Pandoc\\pandoc.exe"
$wkhtml = Join-Path $env:ProgramFiles "wkhtmltopdf\\bin\\wkhtmltopdf.exe"
$css = Join-Path $BaseDir "style.css"

if (-not (Test-Path $pandoc)) { throw "pandoc.exe introuvable: $pandoc" }
if (-not (Test-Path $wkhtml)) { throw "wkhtmltopdf.exe introuvable: $wkhtml" }
if (-not (Test-Path $css)) { throw "style.css introuvable: $css" }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$tmp = Join-Path $OutDir "__tmp"
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

$scanDirs = @(
    (Join-Path $BaseDir "rapports"),
    (Join-Path $BaseDir "preuves\\zap")
)

$files = @()
foreach ($d in $scanDirs) {
    if (Test-Path $d) {
        $files += Get-ChildItem -Path $d -Recurse -File -Include *.md, *.html
    }
}

foreach ($f in $files) {
    $rel = $f.FullName.Substring($BaseDir.Length).TrimStart([char]'\', [char]'/')
    $safe = ($rel -replace '[\\\\/]', '_')
    $safe = ($safe -replace '\.md$', '.pdf')
    $safe = ($safe -replace '\.html$', '.pdf')
    if ([string]::IsNullOrWhiteSpace($safe)) { continue }
    $out = Join-Path $OutDir $safe

    if ($f.Extension -ieq ".md") {
        $tmpHtml = Join-Path $tmp ($safe -replace '\.pdf$', '.html')
        & $pandoc $f.FullName `
            '-s' `
            '--toc' `
            ("--css=" + $css) `
            '-o' $tmpHtml | Out-Null
        & $wkhtml '--enable-local-file-access' $tmpHtml $out | Out-Null
    } elseif ($f.Extension -ieq ".html") {
        & $wkhtml '--enable-local-file-access' $f.FullName $out | Out-Null
    }

    if (Test-Path $out) {
        Write-Host "OK: $out"
    } else {
        Write-Host "ECHEC: $($f.FullName)"
    }
}

Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue | Out-Null
