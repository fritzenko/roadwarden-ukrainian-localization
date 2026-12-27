# Збирає випуск у dist\: інсталятор, архів для встановлення вручну та SHA256.txt.
# Потрібна лише Windows: компілятор csc.exe входить до .NET Framework.
#   powershell -ExecutionPolicy Bypass -File tools\build_release.ps1
param([string]$Version = '1.2.0-uk1')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
$root = Split-Path $PSScriptRoot -Parent
$dist = Join-Path $root 'dist'
if (Test-Path $dist) { Remove-Item (Join-Path $dist '*') -Recurse -Force } else { New-Item -ItemType Directory $dist | Out-Null }

function New-Zip([string]$path, $files) {
    $zip = [IO.Compression.ZipFile]::Open($path, 'Create')
    try { foreach ($f in $files) { [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zip, $f[0], $f[1], 'Optimal') } }
    finally { $zip.Dispose() }
}

$mod = @(, @((Join-Path $root 'game\ukrainian.rpy'), 'game/ukrainian.rpy'))
Get-ChildItem (Join-Path $root 'game\tl\ukrainian\*.json') | Sort-Object Name | ForEach-Object { $mod += , @($_.FullName, "game/tl/ukrainian/$($_.Name)") }
$readme = Get-ChildItem (Join-Path $root 'docs\*.txt') | Select-Object -First 1

$inner = Join-Path $dist 'mod.zip'
New-Zip $inner $mod
New-Zip (Join-Path $dist "Roadwarden-UA-$Version-manual.zip") ($mod + , @($readme.FullName, $readme.Name))

$csc = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$exe = Join-Path $dist "Roadwarden-UA-$Version-setup.exe"
& $csc /nologo /target:winexe /optimize+ /codepage:65001 "/out:$exe" "/win32manifest:$root\installer\app.manifest" "/resource:$inner,mod.zip" `
    /r:System.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll /r:System.IO.Compression.dll "$root\installer\Setup.cs"
if ($LASTEXITCODE) { throw 'csc: помилка збирання' }
Remove-Item $inner

$sums = Get-ChildItem $dist -File | Sort-Object Name | ForEach-Object { (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower() + '  ' + $_.Name }
[IO.File]::WriteAllText((Join-Path $dist 'SHA256.txt'), ($sums -join "`n") + "`n")
Get-ChildItem $dist | Select-Object Name, Length
