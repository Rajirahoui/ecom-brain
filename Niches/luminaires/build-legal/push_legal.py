import json, os, urllib.request

SHOP = "sduiz1-1g.myshopify.com"
TOK  = open(".tok").read().strip()
URL  = "https://%s/admin/api/2025-07/graphql.json" % SHOP

def gql(q, v=None):
    body = json.dumps({"query": q, "variables": v or {}}).encode()
    req = urllib.request.Request(URL, body, {
        "X-Shopify-Access-Token": TOK, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))

M_PAGE = """mutation($p:PageCreateInput!){ pageCreate(page:$p){
  page { id handle title isPublished } userErrors { field message } } }"""
M_POL = """mutation($s:ShopPolicyInput!){ shopPolicyUpdate(shopPolicy:$s){
  shopPolicy { type url } userErrors { field message } } }"""

man = json.load(open("pages/manifest.json"))
for m in man:
    body = open(m["path"], encoding="utf-8").read()
    r = gql(M_PAGE, {"p": {"title": m["title"], "handle": m["handle"],
                           "body": body, "isPublished": True}})
    pc = r.get("data", {}).get("pageCreate") or {}
    err = pc.get("userErrors") or r.get("errors")
    print("PAGE   %-40s %s" % (m["handle"], "OK " + pc["page"]["id"] if not err else "ERREUR %s" % err))

    r = gql(M_POL, {"s": {"type": m["policy"], "body": body}})
    su = r.get("data", {}).get("shopPolicyUpdate") or {}
    err = su.get("userErrors") or r.get("errors")
    print("POLICY %-40s %s" % (m["policy"], "OK" if not err else "ERREUR %s" % err))
