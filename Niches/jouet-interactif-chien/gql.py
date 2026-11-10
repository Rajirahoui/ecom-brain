"""Petit client Admin GraphQL pour Tildane. Jeton : ~/.shopify-tildane.env (renouveler par
SHOPIFY_ENV_FILE=~/.shopify-tildane.env _Scripts/shopify_token.sh)."""
import json, os, urllib.request
ENV = dict(l.split('=', 1) for l in open(os.path.expanduser('~/.shopify-tildane.env')).read().split('\n') if '=' in l)
URL = f"https://{ENV['SHOPIFY_SHOP']}/admin/api/2026-10/graphql.json"
def gql(query, variables=None):
    req = urllib.request.Request(URL, data=json.dumps({'query': query, 'variables': variables or {}}).encode(),
                                 headers={'Content-Type': 'application/json', 'X-Shopify-Access-Token': ENV['SHOPIFY_ACCESS_TOKEN']})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    if d.get('errors'): raise RuntimeError(json.dumps(d['errors'])[:800])
    return d['data']
