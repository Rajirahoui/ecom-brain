# chatgpt_app_windows.ps1 — pilote l'app ChatGPT de bureau (Windows, paquet OpenAI.Codex) par UI Automation.
# Écrit le 2026-11-12 pour le carrousel tabouret-velours-pivotant-marron-v1 (onglet Chat, « Créer une image », une conversation).
# Les fonctions sont redéfinies plusieurs fois en bas du fichier : c'est la DERNIÈRE définition qui s'applique (Run-Slide, Send-Slide v5, Copy-Last, Attach-Keys v2).
# Usage : . .\_Scripts\chatgpt_app_windows.ps1 ; Run-Slide <brief.txt> @(<pièces jointes>) <sortie.png>
# Pièges : voir la mémoire chatgpt-app-windows-pilotage.

# (ancien app.ps1) pilote la fenêtre de l'app ChatGPT (Windows) par UI Automation.
Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes, System.Windows.Forms, System.Drawing
Add-Type @"
using System; using System.Runtime.InteropServices;
public class W { [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
[DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
[DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
[DllImport("user32.dll")] public static extern void mouse_event(int f, int x, int y, int d, int e); }
"@
$AE = [System.Windows.Automation.AutomationElement]
$TS = [System.Windows.Automation.TreeScope]

function Get-AppWin {
  $p = Get-Process ChatGPT -ErrorAction Stop | Where-Object { $_.MainWindowTitle -eq 'ChatGPT' } | Select-Object -First 1
  return $p.MainWindowHandle
}
function Show-App {
  $h = Get-AppWin
  [W]::ShowWindow($h, 3) | Out-Null   # agrandie
  [W]::SetForegroundWindow($h) | Out-Null
  Start-Sleep -Milliseconds 600
}
function Get-Root { return $AE::FromHandle((Get-AppWin)) }
function Find-El([string]$name, [string]$type = '', [switch]$Like) {
  $all = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition)
  foreach ($e in $all) {
    $n = $e.Current.Name
    $ok = if ($Like) { $n -like "*$name*" } else { $n -eq $name }
    if ($ok -and (-not $type -or $e.Current.ControlType.ProgrammaticName -eq "ControlType.$type")) { return $e }
  }
  return $null
}
function Click-El($e) {
  $r = $e.Current.BoundingRectangle
  $x = [int]($r.X + $r.Width / 2); $y = [int]($r.Y + $r.Height / 2)
  [W]::SetCursorPos($x, $y); Start-Sleep -Milliseconds 120
  [W]::mouse_event(0x0002, 0, 0, 0, 0); [W]::mouse_event(0x0004, 0, 0, 0, 0)
  Start-Sleep -Milliseconds 500
}
function Shot([string]$path) {
  $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
  $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
  $bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $bmp.Dispose()
}
function List-Names([int]$from = 0) {
  $all = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition)
  $i = 0
  foreach ($e in $all) { $i++; if ($i -lt $from) { continue }
    $n = $e.Current.Name; if ($n -and $n.Length -lt 90) { "$i $($e.Current.ControlType.ProgrammaticName -replace 'ControlType.','') | $n" } }
}

function Attach-Files([string[]]$paths) {
  [W]::SetForegroundWindow((Get-AppWin)) | Out-Null; Start-Sleep -Milliseconds 400
  Click-El (Find-El 'Ajouter des fichiers et plus encore' 'Button'); Start-Sleep -Milliseconds 900
  $it = Find-El 'Importez des fichiers depuis' 'Button' -Like
  if (-not $it) { throw 'item Ajouter des photos introuvable' }
  Click-El $it
  $dlg = $null
  for ($i = 0; $i -lt 30 -and -not $dlg; $i++) {
    Start-Sleep -Milliseconds 500
    $dlg = (Get-Root).FindFirst($TS::Children, (New-Object System.Windows.Automation.PropertyCondition($AE::NameProperty, 'Ouvrir')))
  }
  if (-not $dlg) { throw 'fenetre Ouvrir absente' }
  $edit = $dlg.FindFirst($TS::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::AutomationIdProperty, '1148')))
  $val = ($paths | ForEach-Object { '"' + $_ + '"' }) -join ' '
  $edit.GetCurrentPattern([System.Windows.Automation.ValuePattern]::Pattern).SetValue($val)
  Start-Sleep -Milliseconds 400
  $ok = $dlg.FindFirst($TS::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::AutomationIdProperty, '1')))
  $ok.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
  Start-Sleep -Seconds 3
}
function Paste-Text([string]$file) {
  $txt = [System.IO.File]::ReadAllText($file, [System.Text.Encoding]::UTF8)
  Set-Clipboard -Value $txt
  [W]::SetForegroundWindow((Get-AppWin)) | Out-Null; Start-Sleep -Milliseconds 300
  Click-El (Find-El 'Demander' 'Edit' -Like)
  [System.Windows.Forms.SendKeys]::SendWait('^{END}'); Start-Sleep -Milliseconds 200
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Milliseconds 800
}


Add-Type @"
using System; using System.Runtime.InteropServices;
public class F2 { [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
[DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, int f, int e);
[DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr h); }
"@
function Focus-Win([IntPtr]$h) {
  for ($i = 0; $i -lt 5; $i++) {
    [F2]::keybd_event(0x12, 0, 0, 0); [F2]::keybd_event(0x12, 0, 2, 0)   # ALT : autorise SetForegroundWindow
    [W]::SetForegroundWindow($h) | Out-Null; [F2]::BringWindowToTop($h) | Out-Null
    Start-Sleep -Milliseconds 300
    if ([F2]::GetForegroundWindow() -eq $h) { return $true }
  }
  throw 'focus impossible'
}
function Focus-App { Focus-Win (Get-AppWin) | Out-Null }
function Assert-App { if ([F2]::GetForegroundWindow() -ne (Get-AppWin)) { throw 'ARRET : l app ChatGPT n a plus le focus' } }

function Attach-Keys([string[]]$paths) {
  Focus-App | Out-Null
  Click-El (Find-El 'Ajouter des fichiers et plus encore' 'Button'); Start-Sleep -Milliseconds 900
  $it = Find-El 'Importez des fichiers depuis' 'Button' -Like
  if (-not $it) { throw 'item Ajouter des photos introuvable' }
  Click-El $it
  $dlg = $null
  for ($i = 0; $i -lt 30 -and -not $dlg; $i++) { Start-Sleep -Milliseconds 500
    $dlg = (Get-Root).FindFirst($TS::Children, (New-Object System.Windows.Automation.PropertyCondition($AE::NameProperty, 'Ouvrir'))) }
  if (-not $dlg) { throw 'fenetre Ouvrir absente' }
  Focus-Win ([IntPtr]$dlg.Current.NativeWindowHandle) | Out-Null
  Set-Clipboard -Value (($paths | ForEach-Object { '"' + $_ + '"' }) -join ' ')
  [System.Windows.Forms.SendKeys]::SendWait('%n'); Start-Sleep -Milliseconds 300
  [System.Windows.Forms.SendKeys]::SendWait('^a'); [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Milliseconds 400
  [System.Windows.Forms.SendKeys]::SendWait('{ENTER}'); Start-Sleep -Seconds 4
}
function Count-Gen { @((Get-Root).FindAll($TS::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, [System.Windows.Automation.ControlType]::Image))) | Where-Object { $_.Current.Name -like 'Image g*n*r*e*' }).Count }
function Send-Slide([string]$txtFile, [string[]]$files, [string]$out) {
  $n0 = Count-Gen
  if ($files) { Attach-Keys $files }
  $txt = [System.IO.File]::ReadAllText($txtFile, [System.Text.Encoding]::UTF8)
  Set-Clipboard -Value $txt
  Focus-App | Out-Null
  Click-El (Find-El 'Demander' 'Edit' -Like); Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Seconds 1
  Focus-App | Out-Null
  Click-El (Find-El 'Envoyer' 'Button')
  $t0 = Get-Date; $ok = $false
  while (((Get-Date) - $t0).TotalSeconds -lt 480) {
    Start-Sleep -Seconds 8
    $busy = [bool](Find-El 'Arrêter' 'Button' -Like)
    if (-not $busy -and (Count-Gen) -gt $n0) { $ok = $true; break }
  }
  if (-not $ok) { throw "ARRET : pas d image apres 8 min ($out)" }
  Start-Sleep -Seconds 2
  Focus-App | Out-Null
  $c = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -like 'Copier l*image*' -and -not $_.Current.IsOffscreen } | Select-Object -Last 1
  [System.Windows.Forms.Clipboard]::Clear(); $c.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke(); Start-Sleep -Seconds 4
  $img = [System.Windows.Forms.Clipboard]::GetImage()
  if (-not $img) { throw 'presse-papier sans image' }
  $img.Save($out, [System.Drawing.Imaging.ImageFormat]::Png)
  "$([int]((Get-Date) - $t0).TotalSeconds) s  $($img.Width)x$($img.Height) -> $out"
}

# --- v2 : jamais de clic souris sur un bouton visible ailleurs ; dernier element visible
function Find-El([string]$name, [string]$type = '', [switch]$Like) {
  $all = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition)
  $hit = $null
  foreach ($e in $all) {
    $n = $e.Current.Name
    $ok = if ($Like) { $n -like "*$name*" } else { $n -eq $name }
    if ($ok -and -not $e.Current.IsOffscreen -and (-not $type -or $e.Current.ControlType.ProgrammaticName -eq "ControlType.$type")) { $hit = $e }
  }
  return $hit
}
function Press-El($e) {
  if (-not $e) { throw 'element absent' }
  try { $e.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke() } catch { Click-El $e }
  Start-Sleep -Milliseconds 700
}
function Composer-Focus {
  $ed = Find-El 'Demander' 'Edit' -Like
  if (-not $ed) { throw 'composer principal absent' }
  $ed.SetFocus(); Start-Sleep -Milliseconds 300
}
function Attach-Keys([string[]]$paths) {
  Focus-App | Out-Null
  Press-El (Find-El 'Ajouter des fichiers et plus encore' 'Button')
  $it = Find-El 'Importez des fichiers depuis' 'Button' -Like
  if (-not $it) { throw 'item Ajouter des photos introuvable' }
  Click-El $it
  $dlg = $null
  for ($i = 0; $i -lt 30 -and -not $dlg; $i++) { Start-Sleep -Milliseconds 500
    $dlg = (Get-Root).FindFirst($TS::Children, (New-Object System.Windows.Automation.PropertyCondition($AE::NameProperty, 'Ouvrir'))) }
  if (-not $dlg) { throw 'fenetre Ouvrir absente' }
  Focus-Win ([IntPtr]$dlg.Current.NativeWindowHandle) | Out-Null
  Set-Clipboard -Value (($paths | ForEach-Object { '"' + $_ + '"' }) -join ' ')
  [System.Windows.Forms.SendKeys]::SendWait('%n'); Start-Sleep -Milliseconds 300
  [System.Windows.Forms.SendKeys]::SendWait('^a'); [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Milliseconds 400
  [System.Windows.Forms.SendKeys]::SendWait('{ENTER}'); Start-Sleep -Seconds 4
}
function Send-Slide([string]$txtFile, [string[]]$files, [string]$out) {
  $n0 = Count-Gen
  if ($files) { Attach-Keys $files }
  $txt = [System.IO.File]::ReadAllText($txtFile, [System.Text.Encoding]::UTF8)
  Set-Clipboard -Value $txt
  Focus-App | Out-Null; Composer-Focus; Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Seconds 1
  Focus-App | Out-Null
  Press-El (Find-El 'Envoyer' 'Button')
  $t0 = Get-Date; $ok = $false
  while (((Get-Date) - $t0).TotalSeconds -lt 480) {
    Start-Sleep -Seconds 8
    $busy = [bool](Find-El 'Arrêter' 'Button' -Like)
    if (-not $busy -and (Count-Gen) -gt $n0) { $ok = $true; break }
  }
  if (-not $ok) { throw "ARRET : pas d image apres 8 min ($out)" }
  Start-Sleep -Seconds 3
  $c = Find-El 'Copier l' 'Button' -Like
  [System.Windows.Forms.Clipboard]::Clear()
  Press-El $c; Start-Sleep -Seconds 3
  $img = [System.Windows.Forms.Clipboard]::GetImage()
  if (-not $img) { throw 'presse-papier sans image' }
  $img.Save($out, [System.Drawing.Imaging.ImageFormat]::Png)
  "$([int]((Get-Date) - $t0).TotalSeconds) s  $($img.Width)x$($img.Height) -> $out"
}

# --- v3 : clic reel dans le champ + controle que le texte est colle avant l envoi
function Composer-Focus {
  $ed = Find-El 'Demander' 'Edit' -Like
  if (-not $ed) { $ed = (Get-Root).FindAll($TS::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, [System.Windows.Automation.ControlType]::Edit))) | Where-Object { -not $_.Current.IsOffscreen } | Select-Object -Last 1 }
  if (-not $ed) { throw 'composer principal absent' }
  Click-El $ed; Start-Sleep -Milliseconds 300
}
function Send-Slide([string]$txtFile, [string[]]$files, [string]$out) {
  $n0 = Count-Gen
  if ($files) { Attach-Keys $files }
  $txt = [System.IO.File]::ReadAllText($txtFile, [System.Text.Encoding]::UTF8)
  Set-Clipboard -Value $txt
  Focus-App | Out-Null; Composer-Focus; Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Seconds 1
  $ed = (Get-Root).FindAll($TS::Descendants, (New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, [System.Windows.Automation.ControlType]::Edit))) | Where-Object { -not $_.Current.IsOffscreen } | Select-Object -Last 1
  if ($ed.Current.Name.Length -lt 60) { throw "ARRET : texte non colle (composer $($ed.Current.Name.Length) car.)" }
  Focus-App | Out-Null
  Press-El (Find-El 'Envoyer' 'Button')
  $t0 = Get-Date; $ok = $false
  Start-Sleep -Seconds 10
  while (((Get-Date) - $t0).TotalSeconds -lt 480) {
    Start-Sleep -Seconds 8
    $busy = [bool](Find-El 'Arrêter' 'Button' -Like)
    if (-not $busy -and (Count-Gen) -ge 1) { $ok = $true; break }
  }
  if (-not $ok) { throw "ARRET : pas d image apres 8 min ($out)" }
  Start-Sleep -Seconds 3
  $c = Find-El 'Copier l' 'Button' -Like
  [System.Windows.Forms.Clipboard]::Clear()
  Press-El $c; Start-Sleep -Seconds 3
  $img = [System.Windows.Forms.Clipboard]::GetImage()
  if (-not $img) { throw 'presse-papier sans image' }
  $img.Save($out, [System.Drawing.Imaging.ImageFormat]::Png)
  "$([int]((Get-Date) - $t0).TotalSeconds) s  $($img.Width)x$($img.Height) -> $out"
}

# --- v4 : remplace le contenu du champ, controle par le texte visible, envoi, attente, copie
function Send-Slide([string]$txtFile, [string[]]$files, [string]$out) {
  if ($files) { Attach-Keys $files }
  $txt = [System.IO.File]::ReadAllText($txtFile, [System.Text.Encoding]::UTF8)
  $cle = ($txt -split "`n")[0].Trim(); if ($cle.Length -gt 40) { $cle = $cle.Substring(0, 40) }
  Set-Clipboard -Value $txt
  Focus-App | Out-Null; Composer-Focus; Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^a'); Start-Sleep -Milliseconds 200; Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Seconds 1
  $vu = @((Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { -not $_.Current.IsOffscreen -and $_.Current.Name -like "*$cle*" }).Count
  if ($vu -lt 1) { throw "ARRET : texte non visible dans le champ ($cle)" }
  Focus-App | Out-Null
  $e = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -eq 'Envoyer' } | Select-Object -Last 1
  Press-El $e
  Start-Sleep -Seconds 12
  $t0 = Get-Date
  while (((Get-Date) - $t0).TotalSeconds -lt 420) { Start-Sleep -Seconds 8; if (-not (Find-El 'Arrêter' 'Button' -Like)) { break } }
  Start-Sleep -Seconds 3
  $c = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -like 'Copier l*image*' } | Select-Object -Last 1
  [System.Windows.Forms.Clipboard]::Clear(); Press-El $c; Start-Sleep -Seconds 3
  $img = [System.Windows.Forms.Clipboard]::GetImage()
  if (-not $img) { throw 'presse-papier sans image' }
  $img.Save($out, [System.Drawing.Imaging.ImageFormat]::Png)
  "$([int]((Get-Date) - $t0).TotalSeconds + 12) s  $($img.Width)x$($img.Height) -> $out"
}

# --- v5 : copie de la DERNIERE image avec nouvel essai
function Copy-Last([string]$out) {
  for ($k = 0; $k -lt 6; $k++) {
    $c = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -like 'Copier l*image*' } | Select-Object -Last 1
    if ($c) {
      [System.Windows.Forms.Clipboard]::Clear()
      try { $c.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke() } catch {}
      Start-Sleep -Seconds 3
      $img = [System.Windows.Forms.Clipboard]::GetImage()
      if ($img) { $img.Save($out, [System.Drawing.Imaging.ImageFormat]::Png); return "$($img.Width)x$($img.Height) -> $out" }
    }
    Start-Sleep -Seconds 4
  }
  throw 'copie impossible'
}
function Send-Slide([string]$txtFile, [string[]]$files, [string]$out) {
  $nCopy0 = @((Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -like 'Copier l*image*' }).Count
  if ($files) { Attach-Keys $files }
  $txt = [System.IO.File]::ReadAllText($txtFile, [System.Text.Encoding]::UTF8)
  $cle = ($txt -split "`n")[0].Trim(); if ($cle.Length -gt 40) { $cle = $cle.Substring(0, 40) }
  Set-Clipboard -Value $txt
  Focus-App | Out-Null; Composer-Focus; Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^a'); Start-Sleep -Milliseconds 200; Assert-App
  [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Seconds 1
  $vu = @((Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { -not $_.Current.IsOffscreen -and $_.Current.Name -like "*$cle*" }).Count
  if ($vu -lt 1) { throw "ARRET : texte non visible dans le champ ($cle)" }
  $e = $null
  for ($k = 0; $k -lt 5 -and -not $e; $k++) { $e = (Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -eq 'Envoyer' } | Select-Object -Last 1; if (-not $e) { Start-Sleep -Seconds 1 } }
  if (-not $e) { throw 'bouton Envoyer absent' }
  $e.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
  $t0 = Get-Date
  Start-Sleep -Seconds 12
  while (((Get-Date) - $t0).TotalSeconds -lt 420) {
    Start-Sleep -Seconds 8
    $n = @((Get-Root).FindAll($TS::Descendants, [System.Windows.Automation.Condition]::TrueCondition) | Where-Object { $_.Current.Name -like 'Copier l*image*' }).Count
    if (-not (Find-El 'Arrêter' 'Button' -Like)) { break }
  }
  Start-Sleep -Seconds 3
  "$([int]((Get-Date) - $t0).TotalSeconds) s  " + (Copy-Last $out)
}

# --- v6 : envoi + attente d une image NOUVELLE (hash different de la derniere avant envoi)
function Run-Slide([string]$txtFile, [string[]]$files, [string]$out) {
  $tmp = "$env:TEMP\avant-envoi.png"
  try { Copy-Last $tmp | Out-Null; $h0 = (Get-FileHash $tmp -Algorithm MD5).Hash } catch { $h0 = '' }
  try { Send-Slide $txtFile $files $out | Out-Null } catch { if ($_ -notmatch 'copie|presse') { throw } }
  for ($k = 0; $k -lt 30; $k++) {
    if ((Test-Path $out) -and (Get-FileHash $out -Algorithm MD5).Hash -ne $h0) { return "nouvelle image -> $out" }
    Start-Sleep -Seconds 8
    if (-not (Find-El 'Arrêter' 'Button' -Like)) { try { Copy-Last $out | Out-Null } catch {} }
  }
  throw "ARRET : aucune nouvelle image ($out)"
}
