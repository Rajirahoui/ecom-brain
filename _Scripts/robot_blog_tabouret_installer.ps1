# Installe (ou réinstalle) la tâche planifiée « Robot blog tabouret » sur le PC Windows (Raji, 2026-12-04).
# Elle lance `_Scripts/robot_blog_tabouret.py passe` sans fenêtre : à 10 h 47 puis toutes les heures pendant 12 h,
# et 5 min après chaque ouverture de session (le PC qui redémarre reprend tout seul). Une passe manquée PC éteint
# part dès que possible. Le script lui-même empêche les doublons (verrou, 1 article et 1 produit par jour).
# Usage : powershell -NoProfile -ExecutionPolicy Bypass -File _Scripts\robot_blog_tabouret_installer.ps1
$ErrorActionPreference = 'Stop'
$vault = Split-Path -Parent $PSScriptRoot
$pythonw = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\pythonw.exe'
if (-not (Test-Path $pythonw)) { throw "pythonw introuvable : $pythonw" }
$script = Join-Path $vault '_Scripts\robot_blog_tabouret.py'

$action = New-ScheduledTaskAction -Execute $pythonw -Argument "`"$script`" passe" -WorkingDirectory $vault
$quotidien = New-ScheduledTaskTrigger -Daily -At '10:47'
$quotidien.Repetition = (New-ScheduledTaskTrigger -Once -At '10:47' -RepetitionInterval (New-TimeSpan -Hours 1) -RepetitionDuration (New-TimeSpan -Hours 12)).Repetition
$session = New-ScheduledTaskTrigger -AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"
$session.Delay = 'PT5M'
$reglages = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew `
  -ExecutionTimeLimit (New-TimeSpan -Hours 4) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -WakeToRun
$qui = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited

Register-ScheduledTask -TaskName 'Robot blog tabouret' -Action $action -Trigger @($quotidien, $session) `
  -Settings $reglages -Principal $qui -Force `
  -Description 'Robot blog le-tabouret-de-bar.com : article + produit du jour (claude -p, étapes 1-12) et indexation Google (étape 13). Journal : ~/.claude/robot-blog/' | Out-Null
Get-ScheduledTask -TaskName 'Robot blog tabouret' | Get-ScheduledTaskInfo | Select-Object TaskName, NextRunTime, LastTaskResult
