# Bikin episode baru di dalam sebuah project, bernomor otomatis (01-, 02-, ...).
# Pakai: .\new-episode.ps1 nama-project "Judul Episode"
param(
    [Parameter(Mandatory = $true)][string]$Project,
    [Parameter(Mandatory = $true)][string]$Judul
)

$root = $PSScriptRoot
$proj = Join-Path $root "projects\$Project"
if (-not (Test-Path $proj)) { Write-Error "projects\$Project tidak ada."; exit 1 }

$slug = ($Judul.ToLower() -replace '[^a-z0-9]+', '-').Trim('-')
if (-not $slug) { Write-Error "Judul tidak valid."; exit 1 }

$eps = Join-Path $proj 'episodes'
New-Item -ItemType Directory -Force $eps | Out-Null
$nomor = (@(Get-ChildItem $eps -Directory | Where-Object Name -match '^\d+-').Count + 1).ToString('00')
$dest = Join-Path $eps "$nomor-$slug"

Copy-Item -Recurse (Join-Path $root 'templates\episode') $dest
$namaSeri = (Get-Content (Join-Path $proj 'PROJECT.md') -TotalCount 1) -replace '^#\s*', ''
$tanggal = Get-Date -Format 'yyyy-MM-dd'
Get-ChildItem $dest -Filter *.md | ForEach-Object {
    $isi = [IO.File]::ReadAllText($_.FullName)
    $isi = $isi.Replace('{{JUDUL}}', $Judul).Replace('{{PROJECT}}', $namaSeri).Replace('{{TANGGAL}}', $tanggal)
    [IO.File]::WriteAllText($_.FullName, $isi, (New-Object Text.UTF8Encoding $false))
}
Write-Host "Episode dibuat: projects\$Project\episodes\$nomor-$slug"
