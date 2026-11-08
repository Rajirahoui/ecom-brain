# Installe le pack Agents Ads (Windows). Depuis le dossier du pack :
#   powershell -ExecutionPolicy Bypass -File .\install.ps1
$ErrorActionPreference = "Stop"
$Pack = Split-Path -Parent $MyInvocation.MyCommand.Path
$Travail = if ($args.Count -gt 0) { $args[0] } else { Join-Path $HOME "AgentsAds" }
$Claude = Join-Path $HOME ".claude"

Write-Host "-> Agents dans $Claude\agents"
New-Item -ItemType Directory -Force -Path "$Claude\agents", "$Claude\skills" | Out-Null
Get-ChildItem "$Pack\agents\*.md" | ForEach-Object {
  $dest = Join-Path "$Claude\agents" $_.Name
  if (Test-Path $dest) { Copy-Item $dest "$dest.bak" -Force; Write-Host "  (ancien $($_.Name) sauvegardé en .bak)" }
  Copy-Item $_.FullName $dest -Force
}

Write-Host "-> Skills dans $Claude\skills"
Get-ChildItem "$Pack\skills" -Directory | ForEach-Object {
  $dest = Join-Path "$Claude\skills" $_.Name
  if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }
  Copy-Item $_.FullName $dest -Recurse
}

Write-Host "-> Dossier de travail : $Travail"
foreach ($d in "produits", "livraisons", "journal") { New-Item -ItemType Directory -Force -Path (Join-Path $Travail $d) | Out-Null }
foreach ($f in "CLAUDE.md", "REGLES-MAISON.md") { if (-not (Test-Path (Join-Path $Travail $f))) { Copy-Item "$Pack\$f" $Travail } }
New-Item -ItemType Directory -Force -Path "$Travail\guides" | Out-Null
Copy-Item "$Pack\0*.md" "$Travail\guides" -Force
Copy-Item "$Pack\08-NAMING.md" $Travail -Force
foreach ($d in "outils", "config", "modeles") { Copy-Item "$Pack\$d" $Travail -Recurse -Force }
if (-not (Test-Path "$Travail\config\kie.json")) { Copy-Item "$Travail\config\kie.example.json" "$Travail\config\kie.json" }

Write-Host "-> Vérification des outils"
foreach ($c in "claude", "node", "python", "ffmpeg", "ffprobe", "yt-dlp", "bun") {
  if (Get-Command $c -ErrorAction SilentlyContinue) { Write-Host "  OK  $c" } else { Write-Host "  MANQUE  $c  (voir 01-INSTALLATION.md)" }
}
foreach ($k in "KIE_API_KEY", "ELEVENLABS_API_KEY", "GEMINI_API_KEY") {
  if ([Environment]::GetEnvironmentVariable($k, "User") -or [Environment]::GetEnvironmentVariable($k)) { Write-Host "  OK  $k" } else { Write-Host "  MANQUE  $k  (voir 02-CLES-API-ET-MCP.md)" }
}
Write-Host ""
Write-Host "Terminé. Lance :  cd `"$Travail`" ; claude"
Write-Host "Sous Windows, remplace 'python3' par 'python' dans les commandes des guides."
