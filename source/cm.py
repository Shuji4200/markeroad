import json,urllib.request as r,urllib.parse as u,sys,re,time
def q(s,n=14):
    p=dict(action='query',format='json',generator='search',gsrsearch=s+' filetype:bitmap filew:>1600',gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330)
    d=json.load(r.urlopen(r.Request('https://commons.wikimedia.org/w/api.php?'+u.urlencode(p),headers={'User-Agent':'media-image-search/1.0'}),timeout=40))
    o=[]
    for x in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda x:x['index']):
        i=x['imageinfo'][0];m=i['extmetadata'];l=m.get('LicenseShortName',{}).get('value','')
        o.append(dict(t=x['title'],l=l,a=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:60],th=i['thumburl'],w=i['width'],h=i['height'],url=i['url'],d=i['descriptionurl']))
    return o
Q=sys.argv[1:]
R={}
for s in Q:
    try:R[s]=[x for x in q(s) if x['w']>x['h']]
    except Exception as e:print(s,e)
    time.sleep(.6)
json.dump(R,open('/tmp/work/cm.json','w'),ensure_ascii=False)
for s in R:print(s,len(R[s]),[x['l'] for x in R[s]][:6])
