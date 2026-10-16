import sys, json, time, urllib.request
sys.path.insert(0, "/Users/rajirahoui/Documents/Ecom Brain/_Scripts")
from cdp_headless import WS
class Tab:
    def __init__(self, port=9223, match="aliexpress"):
        tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
        t=([t for t in tabs if t["type"]=="page" and match in t["url"]] or [t for t in tabs if t["type"]=="page"])[0]
        self.ws=WS(t["webSocketDebuggerUrl"]); self.ws.s.settimeout(90); self.id=0
    def cmd(self, m, **p):
        self.id+=1; self.ws.send(json.dumps({"id":self.id,"method":m,"params":p}))
        while True:
            r=json.loads(self.ws.recv())
            if r.get("id")==self.id:
                if "error" in r: raise RuntimeError(r["error"])
                return r.get("result",{})
    def js(self, e):
        return self.cmd("Runtime.evaluate", expression=e, returnByValue=True, awaitPromise=True).get("result",{}).get("value")
    def close(self): self.ws.s.close()
