tell application "ChatGPT" to activate
delay 2
tell application "System Events"
  set fp to name of (first application process whose frontmost is true)
  if fp is not "ChatGPT" then return "ABANDON: premier plan = " & fp
  tell process "ChatGPT"
    set frontmost to true
    if (count of windows) is 0 then
      keystroke "n" using command down
      delay 3
    end if
    click menu item "Nouveau chat" of menu 1 of menu bar item "Fichier" of menu bar 1
    delay 3
    set {wx, wy} to position of window 1
    set {ww, wh} to size of window 1
    set cx to wx + (ww div 2)
    set cy to wy + wh - 58
    set clicked to click at {cx, cy}
    delay 1
    keystroke "v" using command down
    delay 2
    return "OK colle | fenetre " & wx & "," & wy & " " & ww & "x" & wh & " | clic " & cx & "," & cy & " | " & (clicked as text)
  end tell
end tell
