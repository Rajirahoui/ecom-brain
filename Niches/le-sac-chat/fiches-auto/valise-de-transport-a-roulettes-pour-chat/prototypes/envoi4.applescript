tell application "ChatGPT" to activate
delay 2
tell application "System Events"
  set fp to name of (first application process whose frontmost is true)
  if fp is not "ChatGPT" then return "ABANDON: premier plan = " & fp
  tell process "ChatGPT"
    click at {862, 82}
    delay 1.5
    click at {824, 811}
    delay 3
    click at {450, 760}
    delay 1
    keystroke "v" using command down
    delay 2
    click at {450, 760}
    delay 1
    key code 36
    delay 2
  end tell
end tell
return "ok"
