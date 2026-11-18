import json
from playwright.sync_api import sync_playwright
WS="01a2e25e-d0e9-485d-9999-49453b192d1a"
class TT:
    def __enter__(self):
        self.p=sync_playwright().start(); b=self.p.chromium.connect_over_cdp("http://127.0.0.1:9222"); self.pg=b.contexts[0].new_page()
        self.pg.goto("https://app.trendtrack.io/en/w-rajis-workspace-JwUbXmZ/explorer?tab=products", wait_until="domcontentloaded"); self.pg.wait_for_timeout(5000); return self
    def post(self,path,body):
        r=self.pg.evaluate("""async([u,b])=>{const r=await fetch(u,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(b)});return {s:r.status,t:await r.text()}}""",[path,{'workspaceId':WS,**body}])
        if r['s']!=200: raise RuntimeError(f"{r['s']} {r['t'][:500]}")
        return json.loads(r['t'])
    def __exit__(self,*a): self.pg.close(); self.p.stop()
