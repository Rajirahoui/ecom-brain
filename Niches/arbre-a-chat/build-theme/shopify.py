#!/usr/bin/env python3
"""Helper Admin API — usage: python3 shopify.py <fichier.graphql|-> [fichier_variables.json]"""
import json, os, sys, urllib.request

# Un socket qui pend fige l'appelant sans signal : chaque appel porte un delai.
DELAI = 60

def load_env():
    env = {}
    for line in open(os.path.expanduser("~/.shopify-ecombrain.env")):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k] = v
    return env

def gql(query, variables=None):
    e = load_env()
    req = urllib.request.Request(
        f"https://{e['SHOPIFY_SHOP']}/admin/api/{e['SHOPIFY_API_VERSION']}/graphql.json",
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={"X-Shopify-Access-Token": e["SHOPIFY_ACCESS_TOKEN"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=DELAI) as r:
        return json.load(r)

if __name__ == "__main__":
    q = sys.stdin.read() if sys.argv[1] == "-" else open(sys.argv[1]).read()
    v = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    print(json.dumps(gql(q, v), ensure_ascii=False, indent=1))
