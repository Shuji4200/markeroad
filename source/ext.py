import re,html,sys,json
sys.argv=['build.py','single'];exec(open('build.py').read())
from html.parser import HTMLParser
INL={'a','b','i','strong','em','br','span','sup','code'}
PAGES=[i for i in P if P[i][4]=='ja']
# ブロック単位（子に文字のかたまりだけを持つ要素）で切り出す
def segs(h): return [x for x in re.split(r'(<(?!/?(?:strong|em|br)\b)[^>]*>)',h) if x and not x.startswith('<') and re.search(r'[぀-ヿ一-鿿]',x)]
seen={};out=[]
for i in PAGES:
    if i in ('influencer','japan-test','ai-search'): continue
    l=[]
    for x in [P[i][0],P[i][1]]+segs(re.sub(r'<script.*?</script>','',P[i][2],flags=re.S))+re.findall(r'(?:aria-label|placeholder)="([^"]*[぀-ヿ一-鿿][^"]*)"',P[i][2]):
        x=x.strip()
        if x not in seen: seen[x]=1;l.append(x)
    out.append((i,l))
n=0
with open('segs.txt','w') as f:
    for i,l in out:
        f.write(f'\n## {i}\n')
        for x in l: n+=1;f.write(f'{n}|{x}\n'.replace('\n','⏎')[:-1]+'\n')
print(n,sum(len(x) for x in seen));print([(i,len(l),sum(map(len,l))) for i,l in out])
print('=====')
T=set(seen)
ex=[]
def add(x):
    x=x.strip()
    if x and x not in T: T.add(x);ex.append(x)
for h in (head(0,''),foot(0)):
    for x in segs(h)+re.findall(r'(?:aria-label|placeholder)="([^"]*[぀-ヿ一-鿿][^"]*)"',h): add(x)
for i in PAGES:
    for a in re.findall(r' data-(?:k|v|g|n|p|w|t|f|l)="([^"]*)"',P[i][2]):
        for y in re.split(r'[, ]|^[gknp]:',a):
            if re.search(r'[぀-ヿ一-鿿]',y): add(y)
print('\n'.join(ex));print(json.dumps(c.R,ensure_ascii=False,indent=0))
