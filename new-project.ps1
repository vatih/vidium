# Bikin project (seri video) baru dari templates/project.
# Pakai: .\new-project.ps1 "Nama Seri"
param([Parameter(Mandatory = $true)][string]$Nama)

$slug = ($Nama.ToLower() -replace '[^a-z0-9]+', '-').Trim('-')
if (-not $slug) { Write-Error "Nama tidak valid."; exit 1 }

$root = $PSScriptRoot
$dest = Join-Path $root "projects\$slug"
if (Test-Path $dest) { Write-Error "projects\$slug sudah ada."; exit 1 }

Copy-Item -Recurse (Join-Path $root 'templates\project') $dest
$tanggal = Get-Date -Format 'yyyy-MM-dd'
Get-ChildItem $dest -Filter *.md | ForEach-Object {
    $isi = [IO.File]::ReadAllText($_.FullName)
    $isi = $isi.Replace('{{JUDUL}}', $Nama).Replace('{{TANGGAL}}', $tanggal)
    [IO.File]::WriteAllText($_.FullName, $isi, (New-Object Text.UTF8Encoding $false))
}
Write-Host "Project dibuat: projects\$slug"
