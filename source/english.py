"""日本語のページから英語版を作る。
文の対応は en/*.txt（「日本語|英語」。改行は ⏎、末尾の _ は空白）。
日本語の文を直したら、対応する行も直す。対応がない文は、作ったときに一覧で知らせる。"""
import re,json,glob,html
from urllib.parse import unquote
JP=re.compile(r'[぀-ヿ一-鿿]')
_c=json.load(open('config.json'));T={}  # {name} は config.json の媒体名になる
for f in sorted(glob.glob('en/*.txt')):
    for l in open(f):
        l=l.rstrip('\n')
        if '|' not in l or l.startswith('#'): continue
        a,b=l.split('|',1) if '｜' not in l else re.match(r'(.*?)\|(.*)',l).groups()
        b=re.sub(r'^_|_$',' ',b.replace('⏎','\n'));T[a.replace('⏎','\n').replace('{name}',_c['name'])]=b.replace('{name}',_c['name_en'])
MISS=[]
eid=lambda i:'en' if i=='top' else i if i.startswith('en-') else 'en-'+i   # 日本語ページの名前 -> 英語
jid=lambda i:'top' if i=='en' else i[3:]
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def text(x):
    s=x.strip()
    if not JP.search(s): r=s
    elif s in T: r=T[s]
    else:
        m=re.match(r'(&gt;|＞) (.*)$',s,re.S)
        if m and m[2] in T: r=f'&gt; {T[m[2]]}'
        else: MISS.append(s);r=s
    return x[:len(x)-len(x.lstrip())]+r+x[len(x.rstrip()):]
def words(v):  # data-* の値（, か空白か k: で区切る）
    if v in T: return T[v]
    m=re.match(r'([gknpq]):(.*)$',v)
    if m: return m[1]+':'+words(m[2])
    if ',' in v and all(not JP.search(y) or y in T for y in v.split(',')): return ','.join(T.get(y,y) for y in v.split(','))
    return ' '.join(','.join(T.get(z,z) for z in y.split(',')) for y in v.split(' '))
def search(v):  # data-w（説明文が入ることがある）
    for k in sorted((k for k in T if len(k)>30 and k in v),key=len,reverse=True): v=v.replace(k,T[k])
    return words(v)
def half(x): return re.sub(r' ?（',' (',x).replace('）',')').replace('＞','&gt;').replace('・',', ').replace('　',' ').replace('、',', ')
half_page=lambda h:''.join(x if x.startswith('<pre') else half(x) for x in re.split(r'(<pre.*?</pre>)',h,flags=re.S))
def links(h):
    for a,b in (('contact/','en/contact/'),('service/shisaku/','en/services/'),('service/global/','japan/'),('service/fdm/','en/services/#fdm'),('"','en/"')):
        h=h.replace(f'href="https://michinari-inc.jp/{a}',f'href="https://michinari-inc.jp/{b}')
    return h
def page(h,TX,utm_quote,single):
    esc=html.escape
    h=h.replace('<span data-s="op"></span>','<span>MICHINARI Inc.</span>')
    h=re.sub(r'%%([\w-]+)%%',lambda m:esc(TX[m[1]]),h)
    h=re.sub(r'<section class="tp" lang="en">.*?</section>','',h,flags=re.S)
    h=re.sub(r'<p style="margin-top:16px"><a class="btn" href="@en" lang="en">.*?</a></p>','',h)
    h=h.replace('<span class="ch">MICHINARI</span>','<span class="ch">MICHINARI (Japanese)</span>')
    def js(m):
        d=json.loads(m[2]);return m[1].replace('id="dzr"','id="dzr-en"')+json.dumps([{k:text(v) for k,v in r.items()} for r in d],ensure_ascii=False)+'</script>'
    h=re.sub(r'(<script type="application/json"[^>]*>)(.*?)</script>',js,h,flags=re.S)
    out=[]
    for x in re.split(r'(<script.*?</script>|<(?!/?(?:strong|em|br)\b)[^>]*>)',h,flags=re.S):
        if x.startswith('<script'): out.append(x)
        elif x.startswith('<') and not re.match(r'</?(strong|em|br)\b',x):
            x=re.sub(r'(aria-label|placeholder)="([^"]*)"',lambda m:f'{m[1]}="{text(m[2])}"',x)
            x=re.sub(r'(data-(?:k|v|g|n|p|w|t|f|l))="([^"]*)"',lambda m:f'{m[1]}="{(search if m[1]=="data-w" else words)(m[2])}"',x)
            x=re.sub(r'\b(id|data-go|data-copy|data-tabs|aria-labelledby|aria-controls)="([^"]+)"',r'\1="\2-en"',x)
            if 'data-go=' in x: x=re.sub(r'href="#([^"]+)"',r'href="#\1-en"',x)
            x=re.sub(r'href="@([\w-]+)"',lambda m:f'href="@{eid(m[1])}"',x)
            x=x.replace('href="#articles"','href="#en-articles"')
            x=re.sub(r'href="articles\.html\?f=([^"]+)"',lambda m:f'href="en-articles.html?f={utm_quote(words(unquote(m[1])))}"',x)
            out.append(x)
        else:
            x=text(x) if x.strip() else x
            x=re.sub(r'(\d{4})\.(\d\d)\.(\d\d)',lambda m:f'{int(m[3])} {MON[int(m[2])-1]} {m[1]}',x)
            out.append(half(x))
    return links(''.join(out))
def ld(d,opu):
    def w(x,k=''):
        if isinstance(x,dict): return {a:w(b,a) for a,b in x.items()}
        if isinstance(x,list): return [w(y) for y in x]
        return text(x) if k in('headline','name','text','description') else x
    d=w(d);d[0]['inLanguage']='en';return d
def report():
    m=list(dict.fromkeys(MISS))
    if m: print('英語がまだない文',len(m));[print('  ',repr(x)) for x in m]
