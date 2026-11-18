import json, os, sys, time, urllib.request
key=[l.split('=',1)[1].strip().strip('"\'') for l in open(os.path.expanduser('~/.trendtrack.env')) if 'TRENDTRACK_API_KEY' in l][0]
def post(path, body):
    for t in range(5):
        req=urllib.request.Request('https://api.trendtrack.io'+path, data=json.dumps(body).encode(), headers={'Authorization':'Bearer '+key,'content-type':'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r), r.headers.get('x-credits-remaining')
        except urllib.error.HTTPError as e:
            msg=e.read().decode()[:300]; print('HTTP',e.code,msg, flush=True)
            if e.code in (429,500,502,503,504): time.sleep(10*(t+1)); continue
            raise
    raise SystemExit('abandon')
if __name__=='__main__':
    out=sys.argv[1]; body=json.loads(sys.argv[2])
    body.setdefault('limit',100); cur=None; n=0; seen=set()
    with open(out,'w') as f:
        while True:
            if cur: body['cursor']=cur
            d,rem=post('/v1/products/query', body)
            for row in d['data']:
                if row['id'] in seen: continue
                seen.add(row['id']); f.write(json.dumps(row)+'\n'); n+=1
            cur=d['pagination'].get('nextCursor')
            print(n,'/',d['pagination']['total'],'credits',rem, flush=True)
            if not cur or not d['data']: break
    print('FIN',n)
