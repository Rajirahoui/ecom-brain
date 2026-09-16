import json, urllib.request

SHOP="sduiz1-1g.myshopify.com"; TOK=open(".tok").read().strip()
URL="https://%s/admin/api/2025-07/graphql.json"%SHOP
def gql(q,v=None):
    r=urllib.request.Request(URL,json.dumps({"query":q,"variables":v or {}}).encode(),
        {"X-Shopify-Access-Token":TOK,"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))

ids={p["handle"]:p["id"] for p in gql("{pages(first:20){nodes{id handle}}}")["data"]["pages"]["nodes"]}
M_UPD="""mutation($id:ID!,$p:PageUpdateInput!){ pageUpdate(id:$id,page:$p){
  page{handle} userErrors{field message} } }"""
M_POL="""mutation($s:ShopPolicyInput!){ shopPolicyUpdate(shopPolicy:$s){
  shopPolicy{type} userErrors{field message} } }"""

for m in json.load(open("pages/manifest.json")):
    body=open(m["path"],encoding="utf-8").read()
    r=gql(M_UPD,{"id":ids[m["handle"]],"p":{"body":body}})
    e=(r.get("data",{}).get("pageUpdate") or {}).get("userErrors") or r.get("errors")
    print("PAGE   %-40s %s"%(m["handle"],"OK" if not e else "ERREUR %s"%e))
    r=gql(M_POL,{"s":{"type":m["policy"],"body":body}})
    e=(r.get("data",{}).get("shopPolicyUpdate") or {}).get("userErrors") or r.get("errors")
    print("POLICY %-40s %s"%(m["policy"],"OK" if not e else "bloquee (%s)"%e[0]["message"]))
