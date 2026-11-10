#!/usr/bin/env python3
"""JETABLE (test du 2026-10-06) — client GraphQL Admin pour le-sac-chat (xsag03-1j).

Usage : python3 gql.py <fichier.graphql> [variables.json]
Le jeton vient de ~/.claude/lesacchat/get-shopify-token.sh ; il n'est jamais affiché.
"""
import json
import os
import subprocess
import sys
import urllib.request

SHOP = "xsag03-1j.myshopify.com"
API = "2026-01"


def token():
    return subprocess.run(
        ["sh", os.path.expanduser("~/.claude/lesacchat/get-shopify-token.sh")],
        capture_output=True, text=True, check=True,
    ).stdout.strip()


def gql(query, variables=None):
    req = urllib.request.Request(
        f"https://{SHOP}/admin/api/{API}/graphql.json",
        data=json.dumps({"query": query, "variables": variables or {}}).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-Shopify-Access-Token": token()},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


if __name__ == "__main__":
    q = open(sys.argv[1], encoding="utf-8").read()
    v = json.load(open(sys.argv[2], encoding="utf-8")) if len(sys.argv) > 2 else None
    print(json.dumps(gql(q, v), ensure_ascii=False, indent=1))
