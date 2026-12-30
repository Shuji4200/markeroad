"""日本語のページから、ほかの言語のページを作る。
言語を増やすとき: 1) 下の LANGS に1行足す  2) lang/〇〇.txt を作る（「もとの文|訳」。lang/zh.txt を写して訳すと早い）
並びは LANGS の順。文が足りないときは、ページを作ったときに一覧で知らせる。
日本語の文を直したら、lang/*.txt の同じ行も直す。"""
import re,json,html
from urllib.parse import unquote
# code: ページ名の頭と id の末尾 / tag: HTMLの言語 / name: 切りかえメニュー / short: スマホの見出し / width: half=半角の記号, full=全角の記号
LANGS=[dict(code='ja',tag='ja',name='日本語',short='日本語',width='full',font='JP'),
       dict(code='en',tag='en',name='English',short='EN',width='half'),
       dict(code='hk',tag='zh-Hant-HK',name='繁體中文（香港）',short='繁（港）',width='full',font='HK'),
       dict(code='tw',tag='zh-Hant-TW',name='繁體中文（台灣）',short='繁（台）',width='full',font='TC'),
       dict(code='ko',tag='ko',name='한국어',short='한국어',width='half',font='KR'),
       dict(code='zh',tag='zh-Hans',name='简体中文',short='简体',width='full',font='SC'),
       dict(code='vi',tag='vi',name='Tiếng Việt',short='VI',width='half')]
JP=re.compile(r'[぀-ヿ一-鿿]');KANA=re.compile(r'[぀-ヺ]');LET=re.compile(r'[A-Za-z]{2}')
CF=json.load(open('config.json'));OK=re.compile(r'MICHINARI|&gt;|（CC0）|（[\w.-]+\.(?:jp|com|org)）|'+re.escape(CF['name_en']))
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
UI=['コピーしました','文を選んでコピーしてください','{n}件','1件','合うものがありません。言葉か条件を変えてください。','自動の切りかえを止める','自動の切りかえを始める','{n}問目がまだです。分からないときは「不明」を選んでください。','大きく止まっている所は見つかりませんでした','次に人を増やす準備ができています。見つけてもらう所を広げます。','2問中{n}問が「はい」','見つけてもらう','問い合わせにつなげる','受注につなげる','社内で続ける']

class Lang:
    def __init__(s,code,tag,name,short,width,font=''):
        s.code,s.tag,s.name,s.short,s.width,s.font=code,tag,name,short,width,font
        s.ja=code=='ja';s.x='' if s.ja else '-'+code;s.media=CF['name'] if s.ja else CF['name_en'];s.T={};s.miss=[]
        if s.ja: return
        for l in open(f'lang/{code}.txt'):
            l=l.rstrip('\n')
            if '|' not in l or l.startswith('#'): continue
            a,b=re.match(r'(.*?)\|(.*)',l).groups()
            s.T[a.replace('⏎','\n').replace('{name}',CF['name'])]=re.sub(r'^_|_$',' ',b.replace('⏎','\n')).replace('{name}',CF['name_en'])
        s.long=sorted((k for k in s.T if len(k)>30),key=len,reverse=True)
    def id(s,i):  # 日本語ページの名前 -> この言語
        i=re.sub('^en-','',i)
        return i if s.ja else s.code if i in('top','en') else f'{s.code}-{i}'
    def text(s,x,strict=False):
        k=x.strip()
        if strict and s.code=='en' or OK.fullmatch(k): return x  # 英語の記事と、訳さない語
        if k in s.T: r=s.T[k]
        elif not (LET if strict else JP).search(k): r=k
        else:
            m=re.match(r'(&gt;|＞) (.*)$',k,re.S)
            if m and m[2] in s.T: r=f'&gt; {s.T[m[2]]}'
            else: s.miss.append(k);r=k
        return x[:len(x)-len(x.lstrip())]+r+x[len(x.rstrip()):]
    def words(s,v):  # data-* の値（, か空白か k: で区切る）
        T=s.T
        if v in T: return T[v]
        m=re.match(r'([gknpq]):(.*)$',v)
        if m: return m[1]+':'+s.words(m[2])
        if ',' in v and all(not JP.search(y) or y in T for y in v.split(',')): return ','.join(T.get(y,y) for y in v.split(','))
        return ' '.join(','.join(T.get(z,z) for z in y.split(',')) for y in v.split(' '))
    def search(s,v):  # data-w（説明文が入ることがある）
        for k in s.long:
            if k in v: v=v.replace(k,s.T[k])
        return s.words(v)
    def marks(s,x):  # 記号と日付
        x=x.replace('＞','&gt;')
        if s.code=='en': x=re.sub(r'(\d{4})\.(\d\d)\.(\d\d)',lambda m:f'{int(m[3])} {MON[int(m[2])-1]} {m[1]}',x)
        if s.width=='half': x=re.sub(r' ?（','(' if s.code=='ko' else ' (',x).replace('）',')').replace('・','·' if s.code=='ko' else ', ').replace('　',' ').replace('、',', ')
        return x
    def pre(s,x):  # ひな形の中の記号
        if s.width=='full': return x
        o='○' if s.code=='ko' else '__'
        return '\n'.join(l if KANA.search(l) else re.sub('　{2,}',' ____ ',l.replace('・','- ')).replace('　','  ').replace('〇',o) for l in x.split('\n')).replace('____','____') 
    def links(s,h):
        ct={'ko':'ko/contact/','hk':'zh-hk/contact/','tw':'zh-hk/contact/','zh':'zh-hk/contact/'}.get(s.code,'en/contact/')  # 会社サイトにある、その言葉の相談ページ
        for a,b in (('contact/',ct),('service/shisaku/','en/services/'),('service/global/','japan/'),('service/fdm/','en/services/#fdm'),('"','en/"')):
            h=h.replace(f'href="https://michinari-inc.jp/{a}',f'href="https://michinari-inc.jp/{b}')
        return h
    def page(s,h,TX,quote,strict=False):
        """h を訳す。strict は、もとが英語の記事のとき"""
        h=h.replace('<span data-s="op"></span>','<span>MICHINARI Inc.</span>')
        h=re.sub(r'%%([\w-]+)%%',lambda m:html.escape(TX[m[1]]),h)
        h=re.sub(r'<section class="tp" lang="en">.*?</section>','',h,flags=re.S)
        h=re.sub(r'<p style="margin-top:16px"><a class="btn" href="@en" lang="en">.*?</a></p>','',h)
        h=h.replace('<span class="ch">MICHINARI</span>','<span class="ch">MICHINARI（日本語）</span>')
        def js(m): return m[1].replace('id="dzr"',f'id="dzr{s.x}"')+json.dumps([{k:s.text(v) for k,v in r.items()} for r in json.loads(m[2])],ensure_ascii=False)+'</script>'
        h=re.sub(r'(<script type="application/json"[^>]*>)(.*?)</script>',js,h,flags=re.S)
        out=[];inpre=keep=False
        for x in re.split(r'(<script.*?</script>|<(?!/?(?:strong|em|br)\b)[^>]*>)',h,flags=re.S):
            if x.startswith('<script'): out.append(x)
            elif x.startswith('<') and not re.match(r'</?(strong|em|br)\b',x):
                if x.startswith('<pre'): inpre=True;keep='lang="ja"' in x
                if x.startswith('</pre'): inpre=keep=False
                if x.startswith('<p class="cr"') or 'href="https://commons' in x: keep=True
                elif x in('</p>','</a>','</li>') and not inpre: keep=False
                x=re.sub(r'(aria-label|placeholder)="([^"]*)"',lambda m:f'{m[1]}="{s.text(m[2])}"',x)
                x=re.sub(r'(data-(?:k|v|g|n|p|w|t|f|l))="([^"]*)"',lambda m:f'{m[1]}="{(s.search if m[1]=="data-w" else s.words)(m[2])}"',x)
                x=re.sub(r'\b(id|data-go|data-copy|data-tabs|aria-labelledby|aria-controls)="([^"]+)"',lambda m:f'{m[1]}="{m[2]}{s.x}"',x)
                if 'data-go=' in x: x=re.sub(r'href="#([^"]+)"',lambda m:f'href="#{m[1]}{s.x}"',x)
                x=re.sub(r'href="@([\w-]+)(#[\w-]+)?"',lambda m:f'href="@{s.id(m[1])}{m[2]+s.x if m[2] else ""}"',x)
                x=x.replace('href="#articles"',f'href="#{s.id("articles")}"')
                x=re.sub(r'href="articles\.html\?f=([^"]+)"',lambda m:f'href="{s.id("articles")}.html?f={quote(s.words(unquote(m[1])))}"',x)
                out.append(x)
            elif not x.strip() or keep: out.append(x if inpre else s.marks(x))
            elif inpre: out.append(s.pre(s.text(x,strict)))
            else: out.append(s.marks(s.text(x,strict)))
        return s.links(s.gaps(''.join(out)))
    def gaps(s,h):  # 文の途中のリンクや社名の前後の空白
        A=r'(<a (?!class)[^>]*>|<span>MICHINARI Inc\.</span>)';Z=r'(</a>|<span>MICHINARI Inc\.</span>)'
        if s.code in('ko','vi'): h=re.sub(r'(?<=[\w,;:.)])'+A+r'(?=[\w"M]|$)',r' \1',h)
        if s.code=='vi': h=re.sub(Z+r'(?=[\w(])',r'\1 ',h)
        if s.code=='ko': h=re.sub(r'\( +<a','(<a',re.sub(r'</a> (?=[을를이가은는에의](?:\s|서))','</a>',h))
        if s.width=='full': h=re.sub(r'(?<=[一-鿿，。）]) '+A,r'\1',h);h=re.sub(Z+r' (?=[一-鿿，。（])',r'\1',h)
        return h
    def ld(s,d):
        def w(x,k=''):
            if isinstance(x,dict): return {a:w(b,a) for a,b in x.items()}
            if isinstance(x,list): return [w(y) for y in x]
            return s.text(x) if k in('headline','name','text','description') else x
        d=w(d);d[0]['inLanguage']=s.tag;return d
    def ui(s): return {str(n):s.T.get(k,k) for n,k in enumerate(UI)}

ALL=[Lang(**l) for l in LANGS];BY={l.code:l for l in ALL}
def base(i):  # どの言語のページ名でも、日本語ページの名前にもどす
    a,_,b=i.partition('-')
    return i if a not in BY else b or 'top'
def report():
    for l in ALL:
        m=list(dict.fromkeys(l.miss))
        if m: print(f'lang/{l.code}.txt にまだない文',len(m));[print('  ',repr(x)[:160]) for x in m]
