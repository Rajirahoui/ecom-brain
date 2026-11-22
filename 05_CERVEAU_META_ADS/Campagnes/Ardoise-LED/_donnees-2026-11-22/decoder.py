import json, sys
import io; sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
t = open(sys.argv[1], encoding='utf-8').read()
a = t.index('### Result\n') + len('### Result\n'); b = t.index('\n### Ran')
s = json.loads(t[a:b])
d = json.loads(s)
print(json.dumps(d['meta'], ensure_ascii=False))
json.dump(d, open(sys.argv[2], 'w', encoding='utf-8'))
