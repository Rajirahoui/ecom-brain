"""Petit client Admin GraphQL pour le-sac-chat (xsag03-1j)."""
import json, subprocess, sys, time, urllib.request, urllib.error

SHOP = "xsag03-1j.myshopify.com"
VERSION = "2026-10"
_token = None

def token():
    global _token
    if _token is None:
        _token = subprocess.check_output(["sh", "/Users/redle/.claude/lesacchat/get-shopify-token.sh"]).decode().strip()
    return _token

def gql(query, variables=None, retries=5):
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    for attempt in range(retries):
        req = urllib.request.Request(
            f"https://{SHOP}/admin/api/{VERSION}/graphql.json", data=body,
            headers={"Content-Type": "application/json", "X-Shopify-Access-Token": token()})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503) and attempt < retries - 1:
                time.sleep(2 + attempt * 3); continue
            raise RuntimeError(f"HTTP {e.code}: {e.read()[:500]}")
        errs = d.get("errors")
        if errs:
            if any((x.get("extensions") or {}).get("code") == "THROTTLED" for x in errs) and attempt < retries - 1:
                time.sleep(3 + attempt * 3); continue
            raise RuntimeError(json.dumps(errs)[:1500])
        cost = (d.get("extensions") or {}).get("cost", {}).get("throttleStatus", {})
        if cost and cost.get("currentlyAvailable", 1000) < 200:
            time.sleep(4)
        return d["data"]
    raise RuntimeError("trop d'essais")

if __name__ == "__main__":
    q = sys.stdin.read()
    print(json.dumps(gql(q), indent=1, ensure_ascii=False))
