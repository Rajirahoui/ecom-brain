#!/usr/bin/env python3
"""Watchdog for the Méridien refonte workflow.

It exits (which wakes Claude) in one of two cases:
  - an agent hit the session limit: wait until the announced reset time + 3 min, then exit;
  - no agent file changed for STALL_MIN minutes (stall or workflow finished).
It needs no API access, so it keeps running while the account is limited.
"""
import glob, os, re, sys, time, datetime as dt

D = sys.argv[1]
STALL_MIN = int(sys.argv[2]) if len(sys.argv) > 2 else 25
start = time.time()
pat = re.compile(r"hit your session limit[^\"]{0,10}resets (\d{1,2})(?::(\d{2}))?\s*(am|pm)")

def reset_time(h, m, ap):
    h = int(h) % 12 + (12 if ap == "pm" else 0)
    now = dt.datetime.now()
    t = now.replace(hour=h, minute=int(m or 0), second=0, microsecond=0)
    if t < now - dt.timedelta(minutes=5):
        t += dt.timedelta(days=1)
    return t

while True:
    files = glob.glob(os.path.join(D, "*.jsonl"))
    for f in files:
        if os.path.getmtime(f) < start:
            continue
        with open(f, errors="ignore") as fh:
            m = pat.search(fh.read())
        if m:
            t = reset_time(*m.groups())
            wake = t + dt.timedelta(minutes=3)
            print(f"LIMIT hit; reset at {t:%H:%M}; sleeping until {wake:%H:%M}", flush=True)
            while dt.datetime.now() < wake:
                time.sleep(30)
            print(f"RESUME NOW: session limit should be over ({dt.datetime.now():%H:%M}). Resume workflow wf_7663f517-455.", flush=True)
            sys.exit(0)
    newest = max((os.path.getmtime(f) for f in glob.glob(os.path.join(D, "*"))), default=0)
    if time.time() - newest > STALL_MIN * 60:
        print(f"STALL or DONE: no agent activity for {STALL_MIN} min ({dt.datetime.now():%H:%M}). Check workflow wf_7663f517-455.", flush=True)
        sys.exit(0)
    time.sleep(60)
