"""メディアのサイトを作る。 python3 build.py          -> site/  （公開用。1記事1ページ）
                          python3 build.py single   -> single/（確認用。1ファイル）
媒体名とドメインは config.json で変える。"""
import json,re,html,os,shutil,sys,urllib.parse as U
import content as c,fields as FD,figs as FG,photos as ph_,langs as L_,ec as EC_,audience as AU,steps as ST
CF=json.load(open('config.json'));NAME,NAME_EN,OP,OPU,BASE=CF['name'],CF['name_en'],CF['operator'],CF['operator_url'],CF['base_url'].rstrip('/');DIV=CF['division']+'事業部';en_=L_.BY['en']
S=len(sys.argv)>1 and sys.argv[1]=='single';OUT='single' if S else CF.get('out','site')
D=json.load(open('data.json'));DATE='2026.12.27';ISO="2026-12-30"
E=html.escape;J=''.join
TT=[dict(a=t['a'],n=t['n'],g=t['g'],x=t['x']) for t in c.NEWTT+D['TT']]
TX={t['a']:t['x'] for t in TT}
import purpose as PU
TX['enquiry']=PU.ENQ
old={a['id']:a for a in D['A']};DOC={d['u'].split('/')[1]:d for d in D['D']}
A=[]
for i in c.ORDER:
    x=dict(c.X[i],id=i);x['h'],x['d']=c.NEWT.get(i) or (old[i]['h'],old[i]['p'])
    x['b']=c.NEWB.get(i) or D['body'][i]['h'];A.append(x)
AI={a['id']:a for a in A}
c.P=FD.P
for k,v in FD.MOVE.items():
    for i in v: AI[i]['p']=k
CF_={s:k for k,v in FD.COL.items() for s in v}  # コラムの分野
EN=D['EN']
utm=lambda u,pg:u+('&' if '?' in u else '?')+U.urlencode(dict(utm_source='media',utm_medium='referral',utm_campaign=pg))
SVG=dict(p='<circle cx="12" cy="8" r="4.5"/><path d="M3 22c0-6 4-8.500 9-8.500s9 2.500 9 8.500z"/>',s='<path d="M4 11a7 7 0 1 0 14 0 7 7 0 1 0-14 0M16.5 16.5L21 21"/>',m='<path d="M3 6h18M3 12h18M3 18h18"/>',x='<path d="M5 5l14 14M19 5L5 19"/>',r='<path d="M9 5l7 7-7 7"/>')
ic=lambda k:f'<svg viewBox="0 0 24 24" aria-hidden="true">{SVG[k]}</svg>'
LOGO=[(lambda s:f'<img class="lm" src="img/{n}.svg" width="{s[0]}" height="{s[1]}" alt="">')(re.search(r'width="(\d+)" height="(\d+)"',open(f'img/{n}.svg').read()).groups()) for n in ('logo','logo-japan')]  # word.py がつくる
AL=' class="al"'
def filt(f,t,cl=''): 
    h='#articles' if S else 'articles.html?f='+U.quote(f)
    return f'<a{cl} href="{h}" data-f="{E(f)}">{t}</a>'
lk=lambda i:('#' if S else '')+i+('' if S else '.html') if i!='top' or S else 'index.html'
def fix(s,pg):
    s=EC_.fit(s)
    s=re.sub(r'href="@([\w-]+)(#[\w-]+)?"',lambda m:f'href="{lk(m[1])}{m[2] or ""}"',s)
    s=re.sub(r'href="#([\w-]+)"(?! data-)',lambda m:f'href="{lk({"japan-test":"japan-test"}.get(m[1],m[1]))}"',s) if not S else s
    s=re.sub(r'%%([\w-]+)%%',lambda m:E(TX[m[1]]),s)
    s=re.sub(r'<span data-s="op"></span>',OP,s);s=re.sub(r'<span data-s="name"></span>',E(NAME),s)
    return re.sub(r'href="(https://michinari-inc\.jp[^"#]*)(#[^"]*)?"',lambda m:f'href="{E(utm(m[1],pg))}{m[2] or ""}"',s)
def stack(s):
    def t(m):
        hs=re.findall(r'<th>(.*?)</th>',m[0])
        return re.sub(r'<tr([^>]*)>(<td.*?)</tr>',lambda r:'<tr'+r[1]+'>'+J(f'<td data-l="{hs[k]}">{x}' for k,x in enumerate(r[2].split('<td>')[1:]))+'</tr>',m[0],flags=re.S)
    return re.sub(r'<table class="stack">.*?</table>',t,s,flags=re.S)
im=lambda n,w=800,h=450,lazy=1,alt='':f'<img src="{n}" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}>'
th=lambda i,l=1,big=0:im(f'photo/{i}{"" if big else "-s"}.webp',1600 if big else 800,900 if big else 450,lazy=l)
ph=lambda i:im(f'img/{i}.webp',1200,675)
chip=lambda *l:'<div class="fo">'+J(f'<span class="ch">{x}</span>' for x in l if x)+'</div>'
slug=lambda x:x['u'].split('/')[1]
EC_.LAB.update({a['id']:(c.P[a['p']],a['k'],a['d']) for a in A});EC_.LAB.update({x['u'].split('/')[1]:('','コラム') for x in D['C']})
ea=lambda a:EC_.ec(a['id'])
ex=lambda x,k='':EC_.ec(slug(x))
def bx(href,img,k,h,p='',chips='',cl='card',at=''): return f'<a class="{cl}" href="{href}"{at}>{img}<div class="bd"><span class="k">{k}</span><h3>{h}</h3>{f"<p>{p}</p>" if p else ""}{chips}</div></a>'
goal=lambda g,k,t='':(f'<span class="kd">{t}</span>' if t else '')+f'<span>{k}</span>'
def card(a,at='',fe=0): return bx('@'+a['id'],ea(a),goal(a['g'],c.G[a['g']],a['k']),a['h'],a['d'],chip(c.P[a['p']],a.get('dt',DATE)),'card fe' if fe else 'card',at)
def ccard(x,at='',fe=0): return bx(OPU+x['u'],ex(x),goal(x['g'],c.G[x['g']],'コラム'),x['h'],x['p'],chip('MICHINARI',x['d']),'card'+(' fe' if fe else ''),at)
def dcard(x,at=''): return bx(OPU+x['u'],ex(x),goal(x['g'],c.G[x['g']],'資料'),x['h'],x['p'],chip('無料',x['t']),'card',at)
def sm(href,img,k,h): return f'<a class="sc" href="{href}">{img}<div><span class="k">{k}</span><h3>{h}</h3></div></a>'
sa=lambda a:sm('@'+a['id'],ea(a),goal(a['g'],c.G[a['g']]),a['h'])
sc=lambda x:sm(OPU+x['u'],ex(x),goal(x['g'],c.G[x['g']]),x['h'])
def tcard(t,pre): 
    i=pre+t['a'];return f'<section class="tp" data-t="{c.G[t["g"]]}"><div><span class="k">{c.G[t["g"]]}</span><h3>{t["n"]}</h3></div><pre id="{i}" tabindex="0">{E(t["x"])}</pre><div class="row"><button type="button" class="go" data-copy="{i}">コピー</button><a class="btn" href="@{t["a"]}">使い方を読む</a></div></section>'
RANK=['external-cmo','fdm-companies','hp-no-inquiry','web-ad-types','first-3-months'];CI={x['u'].split('/')[1]:x for x in D['C']}
rank=f'<section><h2>よく読まれているコラム</h2><ol class="rk">{J(f"""<li><a href="{OPU}column/{r}/"><span>{CI[r]["h"]}</span></a></li>""" for r in RANK)}</ol><p class="nt" style="margin-top:10px">2026年11月27日〜12月26日に、運営会社MICHINARIのサイトで見られた回数の順です。</p></section>'
promo=f'<section class="pr"><div><h2>どこから直すかを、60秒で決める</h2><p>8つの質問に答えると、最初に直す所と読む記事が出ます。</p><a class="btn" href="@check">診断を始める</a></div></section>'
crumb=lambda *l:'<p class="crumb"><a href="@top">トップ</a>'+J(f' ＞ {x}' for x in l)+'</p>'
ALL=[(a,a['k'],[a['g']]+a.get('g2',[]),a['n'],a['p'],card) for a in A]+[(x,'コラム',[x['g']],x['n'],CF_.get(x['u'].split('/')[1],''),ccard) for x in D['C']]+[(x,'資料',[x['g']],x['n'],'',dcard) for x in D['D']]
ALL.sort(key=lambda r:r[0].get('dt',DATE) if r[5] is card else '',reverse=True)  # 新しい記事から並べる
cntg=lambda i,f=lambda r:1:sum(1 for r in ALL if i in r[2] and f(r))
LINE='https://lin.ee/5DKzvf8P'
def boxes(): return f'<div class="bx2"><section>{rank}</section><section class="bc"><h2>どこから直すかを、60秒で決める</h2><p>8つの質問に答えると、最初に直す所と読む記事が出ます。</p>{im("img/il-timer.svg",224,182)}<a class="btn ol" href="@check">診断を始める</a></section></div>'
cta=''
def ends():
    dk=(PU.H,PU.PJ if CUR[0] else PU.PF,PU.B)
    return f'<div class="ends"><div class="in"><section>{im("img/il-timer.svg",224,182)}<div><h2>どこから直すかを、60秒で決める</h2><p>8つの質問に答えると、最初に直す所と読む記事が出ます。</p></div><a class="btn" href="@check">診断を始める</a></section></div></div><section class="ctab"><div class="in"><p class="ce" aria-hidden="true">CONTACT</p><h2>{dk[0]}</h2><p>{dk[1]}</p><p class="cbs"><a class="btn" href="@contact">{dk[2]}</a><a class="btn" href="{LINE}">LINEで聞く</a></p>{PU.TIC}</div></section>'
TAGS=[['AI検索','SNS','インフルエンサー','Web広告','Google広告','Meta広告','TikTok広告','X広告','TikTok Shop'],['ホームページ','顧客インタビュー'],['返信','見積もり','導入事例','展示会'],['引き継ぎ','AI'],['費用','外部CMO','採用','求人','代理店'],[]]
CUR=[True]
GP=['検索、AI、SNS、広告','ホームページ、フォーム、応募','返信、見積もり、そのあとの連絡','引き継ぎ、AIのルール、育て方','費用、会社の選び方、始める順番','海外の商品と、日本の協力先']
IN={};[IN.__setitem__(n,IN.get(n,0)+1) for r in ALL for n in r[3].split(',') if n]
P={}  # id: (title, desc, html, nav, lang)
def slots(): return f'<div class="g4">'+J(f'<section class="sl">{th("s-"+s[3])}<span class="k">{s[0]}・{s[1]}</span><h3>{s[2]}</h3><a class="btn" href="@contact">取材を受ける</a></section>' for s in D['SL'])+'</div><p class="nt" style="margin-top:16px">どれも募集中の枠です。写真はイメージで、取材先の会社ではありません。</p>'
START=['first-30-days','five-questions','first-month','estimate-followup','ai-reply','handover']
# ---- トップ
NEW=['sns-users','sns-map','influencer-tiers','hiring-japan','company-setup','collaboration','business-ma','llc-kk','alliance','startup-visa','japan-rules','sme-digital','google-business','ga4','geo-llmo','tiktok-shop','influencer-marketing','online-marketing','marketing-toha','google-ads-setup','meta-ads-setup','ads-numbers','ai-shikumi','lead-leak','ads-2026','fdm-jobs','customer-interview','target-cpa','genba-cases','case-study-making','pmax-start'];NEWX=['hiring-japan','company-setup','japan-rules','startup-visa','business-ma','collaboration','japan-test','google-business','ga4','ads-numbers','ai-shikumi','lead-leak','ads-2026','fdm-jobs','customer-interview','target-cpa','genba-cases','distributor-questions']
COL=['ryokan-direct-booking','factory-inquiry','car-inspection-repeat','construction-direct-orders','vacant-house-consultation']
ENT={e['id']:e for e in EN}
HE={'新着記事':'New','まずはこの6本から。':'Start here','5つの入り口':'Fields','学びたいことから探す':'Search','そのまま使えるひな形':'Templates','業種別のコラム':'Column','無料の資料':'Document'}
hd=lambda t,l='',cl='':f'<div class="hd{cl}">{EC_.big(HE[t]) if t in HE else ""}<h2>{t}</h2>{f"""<p class="lead">{l}</p>""" if l else ""}</div>'
more=lambda x:f'<div class="more">{x}</div>'
band=lambda x,st='':f'<div class="band"{st}><div class="in">{x}</div></div>\n'
tags=lambda l:J(filt('q:'+x,'<i>#</i>'+x) for x in l)
def sbox(abroad=False): return f'<form class="sb" id="sf" role="search">{ic("s")}<input type="search" id="sq" aria-label="言葉で探す" placeholder="{"例：会社設立" if abroad else "例：見積もり、AI、代理店"}"><button class="go">探す</button></form>'
UP={k:'2026.12.29' for k in ('ai-search','estimate-followup','fdm-fde')}  # あとから直した記事の更新日
def hero(abroad=False,ids=()):  # 検索を中心に置き、下に手描きの街を小さく置く
    h,p=('日本での事業を、順番に調べる','7つの言語で読める、無料の案内です。制度や数字には、出典と確かめた日をのせています。') if abroad else ('マーケティングを、<br><em>道順</em>で学ぶ','何から始めるか迷わないように、マーケの手順を順番に並べました。記事もひな形も、会員登録なしで読めます。')
    return f'''<section class="hero hs"><div class="in"><div><p class="eh" aria-hidden="true">{"JAPAN BUSINESS GUIDE" if abroad else "MARKETING ROAD"}</p><h1>{h}</h1><p class="ld">{p}</p>{sbox(abroad)}<p class="oft"><b>よく見るページ</b>{J(f'<a href="@{i}">{t}</a>' for i,t in (ST.OFTEN if abroad else ST.OFTENJ))}</p></div><a class="pop" href="@{ids[0]}">{ea(AI[ids[0]])}<span><small>NEW</small><time>{AI[ids[0]].get("dt",DATE)}</time></span><b>{AI[ids[0]]["h"]}</b></a></div></section>'''
def six(l,cls=''): return f'<div class="six{cls}">'+J(f'<a href="@{i}">{im(f"img/il-{g}.svg",224,182,0)}<span><b><i>{n+1}</i>{t}</b><small>{x}</small></span></a>' for n,(i,t,g,x) in enumerate(l))+'</div>'
SIX=[(k,v[1],v[2],v[3]) for k,v in ST.S.items()]
def nums(l,d): return '<ul class="num">'+J(f'<li><a href="@{i}"><span>{a}</span><b>{b}</b></a></li>' for a,b,i in l)+f'</ul><p class="nt"><span>確かめた日</span> <span>{d}</span><br><span>出典は、それぞれの記事にあります。</span></p>'
def upd(ids,abroad): return '<ul class="upd">'+J(f'<li>{ea(AI[i])}<span>{UP.get(i,AI[i].get("dt",DATE))}</span><i>{ST.S[ST.OF[i]][0] if abroad and i in ST.OF else c.P[AI[i]["p"]]}</i><a href="@{i}">{AI[i]["h"]}</a></li>' for i in ids)+'</ul>'
PICK=(['marketing-toha','digital-marketing','tiktok-shop','geo-llmo'],['japan-test','company-setup','startup-visa','alliance'])  # トップの上に絵つきで出す記事（日本語版、外国語版）
def intro(ids,abroad): return f'<section class="sec pk4"><div class="in">{sh("ARTICLES","記事を探す")}<div class="g4 sw g4x">{J(card(AI[i]) for i in PICK[abroad])}</div>{mr(al("articles","記事をすべて見る"))}</div></section><section class="sec sx"><div class="in">{sh("START","何をしたいですか")}{six(SIX if abroad else ST.JA)}</div></section><section class="sec nu"><div class="in"><div>{sh("NUMBERS","大切な数字")}{nums(ST.NUM if abroad else ST.NUMJ,ST.NUMD)}</div><div>{sh("NEWS","新しい記事と更新")}{upd(ids[:5],abroad)}{mr(al("updates","決まりと広告の変更を見る")+al("articles","記事をすべて見る"))}</div></div></section>'
def sbar(i):
    k=ST.OF[i];n=ST.K.index(k)+1;on='<i class="o"></i>'
    return f'<div class="stp"><p>日本で始める順番 <b>{n}/6</b> <a href="@{k}">{ST.S[k][1]}</a></p><div aria-hidden="true">{on*n}{"<i></i>"*(6-n)}</div></div>'
def qf(i,ja):
    w=[];d=UP.get(i,AI[i].get('dt',DATE))
    for a,b in ST.Q[i]: w.append((a,b) if not a.startswith('http') else ('公式ページ',f'<a href="{a if ja else b}">{"ジェトロ" if ja else "ジェトロ（英語）"}</a>'))
    return '<dl class="qf" aria-label="早見表">'+J(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in w+[('確かめた日',d)])+'</dl>'
def nxt(i):  # 順番の中で、次に読む記事
    k=ST.OF[i];l=ST.S[k][6];n=l.index(i);z=ST.K.index(k)
    if n+1<len(l): return f'<a class="nxt" href="@{l[n+1]}"><span>次に読む</span><b>{AI[l[n+1]]["h"]}</b></a>'
    return f'<a class="nxt" href="@{ST.K[z+1]}"><span>次の順番</span><b>{ST.S[ST.K[z+1]][1]}</b></a>' if z<5 else ''
# 同じ会社のメディア MAP TOKYO への案内（日本語版だけ。修司さんの了承 2026-12-30）
MT='<p>東京のお店で、海外から来るお客さまにも知ってほしいときは、<a href="https://maptokyo.com/ja/pr/">外国人のお客さまに5言語でお店を紹介する</a>方法もあります。同じ会社が運営する東京の案内サイト「MAP TOKYO」の、有料の掲載の案内です。</p>'
def fill(h,ja):  # 記事の中の印を、順番の帯、早見表、次に読む記事に変える
    def f(m):
        k,i=m[1],m[2]
        if k=='es': return '' if ja or i not in ST.EN else '<b>英語で読める公式ページ（2026年12月30日に確認）</b><ul class="es">'+J(f'<li><a href="{u}">{t}</a></li>' for t,u in ST.EN[i])+'</ul>'
        if k=='qf': return qf(i,ja) if i in ST.Q else ''
        if k=='mt': return MT if ja else ''
        if i not in ST.OF or ja and AI[i]['p']!='japan': return ''
        return sbar(i) if k=='sb' else nxt(i)
    return re.sub(r'<!--(sb|qf|nx|es|mt):([\w-]+)-->',f,h)
def cat():  # 記事を言葉から探す。4列の一覧
    l=[f'<a href="@{i}">{n}</a>' for i,n in c.P.items()]+[filt('g:'+g,g) for g in c.G]+[filt('k:'+k,k) for k in ('コラム','資料')]+[filt('n:'+n,n) for n in sorted(IN,key=lambda n:-IN[n])]+[filt('q:'+t,t) for t in dict.fromkeys(QT+sum(TAGS,[]))]
    return f'<section class="cat"><div class="in"><h2>学びたいことから探す</h2><ul>{J(f"<li>{x}</li>" for x in l)}</ul></div></section>'
QT=['Google広告','Meta広告','TikTok広告','AI検索','SNS','返信','費用']
def goals(): return '<div class="rows">'+J(f'<div><h3>{filt("g:"+g,g)}</h3><div class="tg">{tags(TAGS[n])}{J(filt("n:"+x,x) for x in dict.fromkeys(y for r in ALL if n in r[2] for y in r[3].split(",") if y))}{"""<a href="@japan">日本市場参入</a>""" if n==5 else ""}</div></div>' for n,g in enumerate(c.G))+'</div>'
WAY=[(i,c.P[i],FD.WAY[i]) for i in c.P]
def wide(a,k=''): return f'<a class="wide{k}" href="@{a["id"]}">{ea(a)}<div class="bd"><span class="k">{goal(a["g"],c.G[a["g"]],a["k"])}</span><h3>{a["h"]}</h3><p>{a["d"]}</p>{chip(c.P[a["p"]],a.get("dt",DATE))}</div></a>'
newest=lambda p='':[a for a in sorted(A,key=lambda a:(a.get('dt',DATE),a['id'] in c.Q_.ORDER,-A.index(a)),reverse=True) if not p or a['p']==p]
al=lambda i,t:f'<a class="al" href="@{i}">{t}</a>'
hx=lambda t,l='',cl='':f'<div class="hx{cl}"><h2>{t}</h2>{l}</div>'
def sh(e,t,p=''): return f'<div class="sh"><p class="eh" aria-hidden="true">{e}</p><h2>{t}</h2>'+(f'<p class="lead">{p}</p>' if p else '')+'</div>'
mr=lambda x:f'<p class="mr">{x}</p>'
CO_={'hiring-japan':'日本での採用','company-setup':'会社の設立','llc-kk':'合同会社','startup-visa':'日本での起業','japan-rules':'日本の規制','collaboration':'協業','alliance':'アライアンス','business-ma':'事業のM&A'}  # 会社づくりと採用の8本は、相談の案内を変える（手続きは専門家が行う）
def coask(): return f'<section class="ask co7"><div><h3>MICHINARIでは、こちらに関するお問い合わせもお待ちしております</h3><p>会社の設立、合同会社、協業、アライアンス、M&Aの進め方を、一緒に整理します。登記、許可、在留資格、税、契約の手続きは、司法書士、行政書士、税理士、弁護士などの専門家が行います。</p></div><a class="btn go" href="@contact">{PU.B}</a></section>'
def fart(i): return newest(i)+[AI[k] for k in FD.ALSO.get(i,[]) if AI[k]['p']!=i]
def trs(abroad): return sorted(enumerate(FD.T),key=lambda x:x[0]!=9) if abroad else list(enumerate(FD.T))
def tiles(abroad): return '<div class="trs">'+J(f'<a href="@trouble#tr-{n+1}">{im(f"img/il-{t[1]}.svg",224,182)}<span><b>{t[0]}</b><i>{t[2]}</i></span></a>' for n,t in trs(abroad))+'</div>'
def whos(abroad): return sorted(AU.W,key=lambda k:k!='overseas') if abroad else list(AU.W)
def who(abroad): return f'<div class="who{" ab" if abroad else ""}">'+J(f'<a href="@{k}">{im(f"img/pp-{k}.svg",800,500,0)}<span><b>{AU.W[k][0]}</b><i>{AU.W[k][2]}</i></span></a>' for k in whos(abroad))+'</div>'
def media(): return stack('<table class="stack"><thead><tr><th>したいこと</th><th>日本で使うおもな場所</th><th>始める前に確かめること</th></tr></thead><tbody>'+J(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{x}{f"<span class=nx><a href=@Q{i}Q>{t}</a></span>".replace("@Q",chr(34)+"@").replace("Q>",chr(34)+">") if i else ""}</td></tr>' for a,b,x,i,t in AU.MEDIA)+'</tbody></table>')
def plan(): return f'<div class="dn"><div><h3>一緒に決めること</h3><ul>{J(f"<li>{x}</li>" for x in AU.DO)}</ul></div><div class="no"><h3>お受けしていないこと</h3><ul>{J(f"<li>{x}</li>" for x in AU.NOT)}</ul></div></div>'
def top(ids,abroad=False):
    seq=[w for w in WAY if abroad and w[0]=='japan']+[w for w in WAY if w[0]!='japan']
    row=lambda a:f'<li><a href="@{a["id"]}">{a["h"]}</a></li>'
    crow=lambda x:f'<li><a href="{OPU}{x["u"]}">{x["h"]}</a></li>'
    def box(w,n): i,t,d=w;m=4 if n else 3;return f'<section class="sbx"><h3><a href="@{i}">{im(f"img/il-{FD.ICO[i]}.svg",224,182)}<span>{t}</span></a></h3>{f"<p>{d}</p>" if n else ""}<ul>{J(([row(x) for x in fart(i)]+[crow(CI[k]) for k in FD.COL[i]])[:m])}</ul></section>'
    nf=2 if abroad else 1;wd='<div class="bx1">';f,rest=seq[:nf],seq[nf:]
    cases=J(f"""<a class="cs" href="@genba-cases">{EC_.pc(p,v)}<div><h3>{n}</h3><p>{t}</p><div class="fo"><span class="ch">{g}</span></div><dl><div><dt>課題</dt><dd>{q}</dd></div><div><dt>解決</dt><dd>{s}</dd></div></dl></div></a>""" for n,g,t,q,s,p,v in CASE)
    news='<ul class="nl">'+J(f'<li><span>{x["d"]}</span><i class="ch">コラム</i><a href="{OPU}{x["u"]}">{x["h"]}</a></li>' for x in [CI[k] for k in COL])+'</ul>'
    road=FG.flow('見つけてもらってから、社内で続くまでの道筋',('見つけてもらう','検索、AI、SNS、広告','search'),('問い合わせにつなげる','ホームページ、フォーム','mail'),('受注につなげる','返信、見積もり、連絡','board'),('社内で続ける','手順書、AIのルール','baton'))
    if abroad: return hero(True,ids)+abroad_top(ids,seq,box)
    return hero(False,ids)+J([
     intro(ids,False),
     f'<section class="sec whs"><div class="in">{sh("FOR YOU","あなたに合う入口","立場によって、先に知りたいことはちがいます。近いものを選んでください。")}{who(False)}</div></section>',
     f'<section class="sec trb"><div class="in">{sh("PROBLEMS","困りごとから探す","近いものを選ぶと、よくある原因と、直す手順が分かります。")}{tiles(abroad)}</div></section>',
     f'<section class="sec"><div class="in">{sh("CASE STUDIES","現場を直して、数字が変わった会社","中小企業白書などの公開情報から、課題と解決をまとめました。MICHINARIの支援先ではありません。")}{cases}{mr(al("genba-cases","4社の事例を読む"))}</div></section>',
     f'<section class="sec gr"><div class="in">{sh("TEMPLATES","そのまま使えるひな形","会員登録も入力もいりません。コピーして、自社の言葉に直して使えます。")}<div class="g3 sw">{J(tcard(t,"tt-") for t in TT if t["a"] in ("lead-leak","ads-numbers","ai-shikumi"))}</div>{mr(al("templates",f"ひな形をすべて見る（{len(TT)}点）"))}</div></section>',
     f'<section class="sec"><div class="in">{sh("DOCUMENTS","無料の資料")}<div class="g3 sw">{J(dcard(DOC[k]) for k in ("growth-checklist","hp-checklist","marketing-3months"))}</div>{mr(al("docs","資料をすべて見る"))}</div></section>',
     f'<section class="sec"><div class="in co">{im("img/pp-company.svg",800,500)}<div>{sh("COMPANY","運営会社")}<p>株式会社MICHINARIの道筋事業部が運営しています。会社の現場に入り、集客と営業の仕組みを一緒につくる会社です。</p>{mr(al("about","運営と記事の約束"))}</div></div></section>',
     f'<section class="sec" style="padding-top:0"><div class="in">{PU.ask("海外で学ぶ人のための、マンツーマンレッスン","海外にいる日本人に向けて、WEBマーケティングを1対1で学ぶレッスンを準備しています。","準備中のレッスンを見る","lesson")}</div></section>',
     f'<section class="sec nws"><div class="in">{sh("COLUMN","業種別のコラム")}<div>{news}{mr(filt("k:コラム",f"コラムをすべて見る（{len(D[chr(67)])}本）",AL))}</div></div></section>'])
def abroad_top(ids,seq,box):  # 外国語版のトップ。日本で商売を始める人に、順番で見せる
    return J([intro(ids,True),f'<section class="sec" style="padding-top:0"><div class="in">{PU.asko()}</div></section>',
     f'<section class="sec gr"><div class="in">{sh("MEDIA IN JAPAN","日本で、どの媒体を使うか","したいことから選びます。全部を同時に始める必要はありません。")}{media()}</div></section>',
     f'<section class="sec fjp"><div class="in">{sh("ARTICLES","日本の会社向けの記事","日本にある会社の担当者に向けて書いた記事です。日本で事業を始めたあとに役立ちます。")}<div class="tg">{J(f'<a href="@{i}">{t}</a>' for i,t in c.P.items() if i!="japan")}<a href="@trouble">困りごとから探す</a></div></div></section>',
     f'<section class="sec gr"><div class="in co">{im("img/pp-company.svg",800,500)}<div>{sh("COMPANY","運営会社")}<p>株式会社MICHINARIの道筋事業部が運営しています。手を動かしてお手伝いするのは、WEBマーケティングの戦略づくりです。会社の設立、協業、M&Aに関するお問い合わせもお待ちしております。</p>{mr(al("overseas","海外の会社の方へ")+al("about","運営と記事の約束"))}</div></div></section>'])
CASE=[('ありの子（大分、菓子店、7名）','飲食店','来店客に聞いて、売れ残りを減らした','ケーキが売れ残る','来店客に聞き、発信と仕込みの量を変えた','house',4),
('お掃除でつくるやさしい未来（福岡、清掃、71名）','清掃','スマホの報告を、お客さまの安心に変えた','遠くの現場の質が心配','スマホの完了報告を、写真つきでお客さまにも届けた','team',2),
('電算システム（IT、717名）','IT','任せきりの広告を、自社で動かせるようにした','広告を任せきりで、良し悪しが分からない','外のマーケターと数字を見える形にし、自社の運用に変えた','board',5)]
P['top']=(f'{NAME}｜Webマーケティングの手順・比較・ひな形','マーケティングやFDMを学びたい人のためのメディア。集客から受注までの手順、頼み先の比較、そのまま使えるひな形を、学びたいことや業種から探せます。',top(NEW),'','ja')
# ---- 記事を探す
def side(k,t,vs): return f'<div><h2>{t}</h2><div id="f-{k}">'+J(f'<button type="button" data-k="{k}" data-v="{v}" aria-pressed="false"><span>{v}</span><span></span></button>' for v in vs)+'</div></div>'
kinds=list(dict.fromkeys(r[1] for r in ALL))
HIT=lambda x:' '.join(dict.fromkeys(t for t in sum(TAGS,[])+QT if t in x['h']+x.get('d','')+x.get('p','')+('Google広告' if re.search('P-MAX|2026年の広告|Web広告',x['h']) else '')))  # 訳しても、言葉のボタンで見つかるようにする
def arts(abroad=False):
    L=sorted([r for r in ALL if r[5] is card],key=lambda r:ORD.get(r[0].get("id"),99)) if abroad else ALL  # 外国語では、日本語だけのコラムと資料を外し、日本で始める順に並べる
    kn=list(dict.fromkeys(r[1] for r in L));pn=[v for k,v in c.P.items() if any(r[4]==k for r in L)];gn=[g for n,g in enumerate(c.G) if any(n in r[2] for r in L)];nn=[n for n in sorted(IN,key=lambda n:-IN[n]) if any(n in r[3].split(",") for r in L)]
    hit=lambda t:any(t in HIT(r[0]).split() or t in r[0]["h"] for r in L);tg=[t for t in sum(TAGS[:3],[])+TAGS[4] if hit(t) or not abroad]
    note='日本語で書いたコラムと資料は、運営会社MICHINARIのサイトにあります。' if abroad else '「コラム」と「資料」は、運営会社MICHINARIのサイトで開きます。'
    return f'''<div class="ph"><div class="in">{crumb('記事を探す')}<h1>記事を探す</h1><p class="lead">マーケティングを学びたい人のための、手順・比較・ひな形のメディア。</p><div class="sb">{ic("s")}<input type="search" id="q" aria-label="言葉で探す" placeholder="例：見積もり、AI、代理店"></div></div></div><div class="band"><div class="in"><div class="fg"><details class="fl" id="fl" open><summary>しぼり込む</summary>{side('k','種類',kn)}{side('p','分野',pn)}{side('g','目的',gn)}{side('n','業種',nn) if nn else '<div hidden id="f-n"></div>'}<div><h2>よく探す言葉</h2><div class="tg">{tags(tg)}</div></div></details><div><div class="lh"><p id="hit" role="status" style="font-weight:900"></p><button type="button" id="clr" hidden>条件を消す</button></div><div class="g3" id="arts">{J(r[5](r[0],f' data-k="{r[1]}" data-g="{','.join(c.G[i] for i in r[2])}" data-n="{r[3]}" data-p="{c.P.get(r[4],"")}" data-w="{ST.S[ST.OF[r[0]["id"]]][0]+" " if r[0].get("id") in ST.OF else ""}{c.G[r[2][0]]} {c.P.get(r[4],"")} {r[3]} {HIT(r[0])} {r[0].get("p","") if r[5] is not card else ""}"') for r in L)}</div><div class="more"><button type="button" id="mr" hidden>もっと見る</button></div><p class="nt" style="margin-top:28px">{note}</p></div></div></div></div>'''
ORD={a:n for n,a in enumerate(dict.fromkeys(a for k in ST.K for a in ST.S[k][6]))}
P['articles']=('記事を探す','記事、コラム、資料を、種類、分野、目的、業種、言葉から探せます。',arts(),'articles','ja')
# ---- ひな形
gs=[c.G[i] for i in range(6) if any(t['g']==i for t in TT)]
P['templates']=('そのまま使えるひな形','返信、見積もり後の連絡、AIへの指示文、契約前の質問など、コピーして使えるひな形の一覧です。',f'''<div class="band" style="padding-top:0"><div class="in">{crumb("ひな形")}<h1>そのまま使えるひな形</h1><p class="lead">会員登録も入力もいりません。社内の資料に入れて使ってもかまいません。ほかのサイトや本にのせるときは、媒体名とページのURLを書いてください。</p></div></div><div class="band"><div class="in"><div class="tabs" role="group" aria-label="目的" data-tabs="tall"><button type="button" data-v="">すべて</button>{J(f'<button type="button" data-v="{g}">{g}</button>' for g in gs)}</div><div class="g3" id="tall">{J(tcard(t,'ta-') for t in TT)}</div></div></div>'''+cta,'templates','ja')
# ---- 60秒診断
def q(i,x): return f'<fieldset class="qz"><legend><p id="ql{i}">{i+1}. {x[1]}</p></legend><div class="op" role="radiogroup" aria-labelledby="ql{i}">'+J(f'<label><input type="radio" name="q{i}" id="q{i}-{j}" value="{v}"><span>{t}</span></label>' for j,(v,t) in enumerate([('y','はい'),('n','いいえ'),('u','不明')]))+'</div></fieldset>'
tb={'ai-search':0,'first-30-days':1,'estimate-followup':2,'handover':3};TA={t['a']:t for t in TT}
P['check']=('60秒診断 どこから直す？','8つの質問に答えると、集客から受注までのどこから直すかと、読む記事、使うひな形が分かります。',f'''<div class="band" style="padding-top:0"><div class="in" style="max-width:920px">{crumb('60秒診断')}<h1>どこから直すかを決める60秒診断</h1><p class="lead">8つの質問に答えると、最初に直す所が1つ出ます。答えはこの画面の中だけで使い、どこにも送信しません。</p><form id="dz" style="margin-top:24px" novalidate>{J(q(i,x) for i,x in enumerate(c.Q))}<div class="row" style="align-items:center;border-top:1px solid var(--ln);padding-top:22px"><button class="go" style="min-height:56px;padding:12px 34px;font-size:17px">結果を見る</button><p id="dze" role="alert" style="font-weight:700;color:var(--ink)"></p></div></form>
<div class="rs" id="dzo" hidden><div class="h"><p style="font-weight:700">最初に直す所</p><h2 id="dzt" tabindex="-1" style="outline:0"></h2><p id="dzp" style="margin-top:8px"></p></div><div class="b"><div><h3>今の状態</h3><div id="dzb" style="margin-top:8px"></div><p class="nt" style="margin-top:8px">赤いマスは「はい」の数です。「いいえ」と「不明」は同じに数えます。</p></div><div><h3>まず小さく試すこと</h3><p id="dzs" style="font-size:18px;font-weight:700;margin-top:8px"></p></div></div><div class="b" style="padding-top:0">{J(f"""<div data-r="{i}" hidden>{J(f'{card(AI[a])}' for a in r['a'][:1])}</div><div data-r="{i}" hidden><h3>次に読む</h3><p><a href="@{r['a'][1]}">{AI[r['a'][1]]["h"]}</a></p><h3 style="margin-top:20px">使うひな形</h3><p><a href="@{r['a'][0]}">{TA[r['a'][0]]["n"]}</a></p><h3 style="margin-top:20px">一緒に進めてほしいとき</h3><p>結果を持って、そのままオンラインで相談できます。</p><p class="row" style="margin-top:12px"><a class="btn go" href="@contact">{PU.B}</a><button type="button" class="ag">もう一度答える</button></p></div>""" for i,r in enumerate(c.R))}</div></div><button type="button" id="dza" hidden></button>
<p class="nt" style="margin-top:22px">この診断は、見直す順番を決めるための目安です。業種や商品によって、合わないことがあります。</p><script type="application/json" id="dzr">{json.dumps([{k:r[k] for k in 'tps'} for r in c.R],ensure_ascii=False)}</script></div></div>''','check','ja')
# ---- 社長の話
P['talk']=('社長の話 取材を受けてくれる会社を募集','問い合わせのあとの工夫を社長に聞く取材シリーズ。広島、福岡、東京で最初の会社を募集しています。',f'''<div class="band" style="padding-top:0"><div class="in">{crumb('社長の話')}<h1>社長の話</h1><p class="lead">問い合わせが来てから受注になるまでを、数字と実際の工夫で聞く取材シリーズです。最初の会社を探しているところで、公開した取材記事はまだありません。</p></div></div><div class="band"><div class="in"><div class="hd"><div><h2>話を聞きたい会社</h2><p class="lead">どれも募集中の枠です。ほかの業種の会社も歓迎します。</p></div></div>{slots()}</div></div>
<div class="band soft"><div class="in"><h2>聞いてから公開するまで</h2><ol class="st"><li><b>聞く</b>1時間ほど、会社かオンラインで話を聞きます。費用はかかりません。</li><li><b>渡す</b>気づいたことを1枚にまとめて、お渡しします。</li><li><b>確かめる</b>原稿をお見せします。出したくない数字と名前は消します。</li><li><b>のせる</b>許可をもらった内容だけを公開します。</li></ol><p class="lead" style="margin-top:18px">取材の席で、サービスの売り込みはしません。</p></div></div>
<div class="band"><div class="in"><h2>取材記事にのせること</h2><p class="lead">記事の型です。実際の会社の話ではありません。</p><dl class="t"><div><dt>会社の紹介</dt><dd>地域、業種、人数、だれが集客をしているか</dd></div><div><dt>最初の3行</dt><dd>何に困り、何を変え、どうなったか</dd></div><div><dt>やったこと</dt><dd>順番、使った道具、かかった時間とお金</dd></div><div><dt>結果</dt><dd>前と後の数字と、測った期間</dd></div><div><dt>うまくいかなかったこと</dt><dd>やめたこと、やり直したこと</dd></div><div><dt>まねできるもの</dt><dd>返信の文や当番表など、ひな形を1つ</dd></div></dl><p style="margin-top:22px" class="row"><a class="btn go" href="@contact">取材を受けたいと伝える</a><a class="btn" href="@five-questions">先に5つの質問に答えてみる</a></p></div></div>''','talk','ja')
# ---- 3つの柱
def pil(p,t,lead,mid,doc,link=''):
    l=fart(p);col=[x for x in FD.COL[p] if l];y=J(ccard(CI[x]) for x in FD.COL[p])
    main=f'{wide(l[0])}<div class="g2">{J(map(card,l[1:]))}</div>' if l else f'<div class="g2">{y}</div>'
    if not col and l: y=J(ccard(CI[x]) for x in ('new-service','btob-strategy','hp-no-inquiry'))
    lk_=f'<a class="btn go" href="{OPU}{link}">MICHINARIの{c.P[p]}支援を見る</a>' if link else '<a class="btn go" href="@services">MICHINARIに相談できることを見る</a>'
    two=f'<a class="btn" href="{OPU}document/{doc}/">資料を無料で受け取る</a>'
    if p=='japan': lk_='<a class="btn go" href="@overseas">海外の会社の方へ</a>';two='<a class="btn" href="@contact">'+PU.B+'</a>'
    return f'''<div class="band" style="padding-top:0"><div class="in">{crumb(c.P[p])}<h1>{t}</h1><p class="lead" style="font-size:19px">{lead}</p></div></div><div class="band"><div class="in two w"><section class="fs">{main}</section><aside class="side">{promo}{rank}</aside></div></div>{mid}<div class="band"><div class="in">{hd('あわせて読みたいコラム')+f'<div class="g3">{y}</div>' if l else ''}<p class="row" style="margin-top:32px">{lk_}{two}</p></div></div>'''
FD.F['fdm']=('FDMとは 現場に入るマーケター','FDM（Forward Deployed Marketer）の意味、代理店や顧問とのちがい、最初の1か月にすることを解説します。','FDMは、現場に入るマーケター','Forward Deployed Marketerの略です。会社の現場に入り、集客と営業まわりの仕組みを一緒につくり、社内の人だけで回せる形にして渡します。',f'''<div class="band soft"><div class="in"><h2>3つがそろうと、FDM</h2><ol class="st"><li><b>現場に入る</b>担当の方と同じ画面で、同じ数字を見ます。</li><li><b>一緒につくる</b>返信のひな形やAIへの指示文を、使いながら直します。</li><li><b>社内に渡す</b>担当の方が一人で続けられるまで付き添います。</li></ol><h3 style="margin:36px 0 14px;font-size:22px">1つ欠けると、別の頼み方になる</h3>{stack('<table class="stack"><thead><tr><th>欠けていること</th><th>近い頼み方</th><th>起きやすいこと</th></tr></thead><tbody><tr><td>現場に入る</td><td>コンサル・顧問</td><td>計画は届くが、社内で動く人がいない</td></tr><tr><td>一緒につくる</td><td>アドバイザー</td><td>方向は決まるが、形にならない</td></tr><tr><td>社内に渡す</td><td>運用代行</td><td>契約が終わると、元に戻る</td></tr></tbody></table>')}<p class="nt" style="margin-top:12px">FDMは新しい呼び名で、決まった定義はまだありません。ここではMICHINARIの考え方で説明しています。作業だけを任せたい会社には、代理店や制作会社の方が合います。</p></div></div>''','fdm-guide','service/fdm/')
FD.F['ads']=('広告と解析 いくら使い、何を見るかを決める','広告費の決め方、Google、Meta、TikTok、Xの広告の始め方と設定、数字の見方を、管理画面に入る前から分かるように解説します。','いくら使い、何を見るかを、自分で決める','広告費の決め方、媒体の選び方、数字の見方を伝えます。代理店に任せている人も、提案の良し悪しを自分で判断できるようになります。',f'''<div class="band soft"><div class="in"><h2>広告を始める5つの順番</h2><ol class="st"><li><b>目標を決める</b>問い合わせ1件に使える金額を出す</li><li><b>数えられるようにする</b>問い合わせと、売り込みの連絡を分ける</li><li><b>1つの広告で試す</b>探している人に出す検索広告から</li><li><b>30日分を見る</b>毎日変えずに、数字をためる</li><li><b>直すか、広げるか</b>受注まで見て、次の1つを決める</li></ol><p style="margin-top:20px"><a class="btn" href="@services">MICHINARIに頼める広告とPRを見る</a></p></div></div>''','media-guide')
FD.F['japan']=('日本市場参入 会社をつくる前に、売れるかを確かめる','海外企業の日本市場参入を、小さなテスト、協力先探し、日本での集客の順に伝えます。','日本で売れるかを、会社をつくる前に確かめる','海外企業の日本市場参入を、小さなテスト、協力先探し、日本での集客の順に伝えます。海外の商品を扱いたい日本の会社にも役立ちます。',f'''<div class="band soft"><div class="in"><h2>6週間で試す流れ</h2><ol class="st"><li><b>1週目</b>だれに、何を約束するかを決める</li><li><b>2〜3週目</b>日本語のページを1枚つくる</li><li><b>4〜5週目</b>少ない広告費で反応を見る</li><li><b>6週目</b>進む、直す、やめるを決める</li></ol><p class="lead" style="margin-top:16px">許可や表示の確認がいる商品は、準備にもっと時間がかかります。</p><p style="margin-top:16px"><a class="btn" href="@en" lang="en">Read the guides in English</a></p></div></div><div class="band"><div class="in"><h2>会社をつくる、組む、買う</h2><table class="stack" style="margin-top:22px"><thead><tr><th>したいこと</th><th>先に決めること</th><th>読む記事</th></tr></thead><tbody><tr><td><b>会社をつくる</b></td><td>調べるだけか、売るのか</td><td><a href="@company-setup">会社設立の方法</a></td></tr><tr><td><b>日本に住んで経営する</b></td><td>どの在留資格を使うか</td><td><a href="@startup-visa">起業するときの在留資格</a></td></tr><tr><td><b>日本の会社と組む</b></td><td>相手が得をすること</td><td><a href="@collaboration">協業とは</a></td></tr><tr><td><b>会社や事業を買う</b></td><td>いちばんほしいもの</td><td><a href="@business-ma">事業のM&Aとは</a></td></tr></tbody></table>%CO%</div></div>''','japan-entry-guide')
BT_=stack('<table class="stack"><thead><tr><th>売り方</th><th>先に決めること</th><th>はじめに読む記事</th></tr></thead><tbody>'+J(f'<tr><td>{a}</td><td>{b}</td><td>'+(f'<a href="@{i}">{AI[i]["h"]}</a>' if i else '準備中')+'</td></tr>' for a,b,i in FD.BT)+'</tbody></table>')
for i in c.P: t,d,h,l_,m,*z=FD.F[i];P[i]=(t,d,pil(i,h,l_,m.replace('%BT%',BT_).replace('%CO%',coask() if i=='japan' else ''),*z),i,'ja')
# ---- 困りごとから探す
def trouble(abroad=False):
    one=lambda n,t:f'''<section class="tro" id="tr-{n+1}"><h2>{im(f"img/il-{t[1]}.svg",224,182)}<span>{t[0]}</span></h2><p class="cz"><b>よくある原因</b><span>{t[3]}</span></p><ol>{J(f"<li><i>{k+1}</i><span>{x}</span></li>" for k,x in enumerate(t[4]))}</ol><div class="fdr"><p><b>FDMと進める場合</b><span>{t[5]}</span></p><div><b>読む記事</b><ul>{J(f'<li><a href="@{i}">{AI[i]["h"]}</a></li>' for i in t[6])}{J(f'<li><a href="{OPU}{CI[i]["u"]}">{CI[i]["h"]}</a></li>' for i in t[7])}</ul></div></div></section>'''
    return f'''<div class="band" style="padding-top:0"><div class="in">{crumb('困りごとから探す')}<h1>困りごとから探す</h1><p class="lead">近いものを選ぶと、よくある原因と、直す手順が分かります。</p></div></div><div class="band"><div class="in">{tiles(abroad)}{J(one(n,t) for n,t in trs(abroad))}<p class="nt" style="margin-top:28px">原因と手順は、一般的な進め方をもとにした目安です。会社によって合わないことがあります。FDMは、会社の現場に入るマーケターのことです。<a href="@fdm">FDMとは</a></p></div></div>'''
P['trouble']=('困りごとから探す 原因と、直す3つの手順','知られていない、問い合わせがない、人が採れない。集客と売上の10の困りごとから、よくある原因と直す手順、読む記事を探せます。',trouble(),'trouble','ja')
# ---- 3つの入口のページ
def aud(k):
    n,ico,_,_,_,h,l,w,o,t=AU.W[k];ov=k=='overseas'
    ws=J(f'<section><h3>{x}</h3><p>{y}</p><ul>{J(f"<li><a href=@@{i}@@>{AI[i][chr(104)]}</a></li>".replace("=@@",chr(61)+chr(34)+"@").replace("@@>",chr(34)+">") for i in z)}</ul></section>' for x,y,z in w)
    T_=[q for i in t for q in TT if q['a']==i]
    mid=f'<div class="band" id="media"><div class="in"><h2>日本で、どの媒体を使うか</h2><p class="lead">したいことから選びます。全部を同時に始める必要はありません。</p>{media()}</div></div><div class="band soft"><div class="in"><h2>MICHINARIが、海外の会社とすること</h2><p class="lead">手を動かしてお手伝いするのは、WEBマーケティングの戦略づくりです。会社の設立、協業、M&Aに関するお問い合わせもお待ちしております。決めた内容は、日本で実際に作業をする会社に、そのまま渡せる形にします。</p>{plan()}</div></div>' if ov else ''
    cta_=(PU.H,PU.PF if ov else PU.PJ,PU.B)
    return f'''<div class="band" style="padding-top:0"><div class="in">{crumb(n+'へ')}<h1>{h}</h1><p class="lead" style="font-size:19px">{l}</p></div></div>{f'<div class="band"><div class="in"><h2>日本で始める6つの順番</h2>{six(SIX)}</div></div>' if ov else ''}<div class="band"><div class="in"><h2>よくある悩みと、答え</h2><div class="wq">{ws}</div></div></div><div class="band soft"><div class="in"><h2>{"日本で売る前の4つの順番" if ov else "この順番で進める"}</h2>{FD.st(*o)}</div></div>{mid}<div class="band"><div class="in"><h2>そのまま使えるひな形</h2><div class="g2 sw" style="margin-top:20px">{J(tcard(q,"tu-") for q in T_)}</div></div></div><div class="band"><div class="in"><section class="ask"><div><h2>{cta_[0]}</h2><p>{cta_[1]}</p></div><a class="btn go" href="@contact">{cta_[2]}</a></section><nav class="oth" aria-label="ほかの入口"><b>ほかの入口</b>{J(f'<a href="@{x}">{AU.W[x][0]}</a>' for x in AU.W if x!=k)}</nav></div></div>'''
for k in AU.W: P[k]=(AU.W[k][3],AU.W[k][4],aud(k),k,'ja')
# ---- 日本で始める6つの順番のページ
def go(k):
    _,t,g,x,l,do,ar=ST.S[k];n=ST.K.index(k);nx=ST.K[n+1] if n<5 else ''
    lst='<ol class="rd">'+J(f'<li><a href="@{a}">{ea(AI[a])}<span><b>{AI[a]["h"]}</b><small>{AI[a]["d"]}</small></span></a></li>' for a in ar)+'</ol>' if ar else f'<p class="lead">この段階の記事は準備中です。公式の案内は、<a href="%JHR%">ジェトロの「人事と労務」</a>で読めます。</p>'
    ex_=f'<div class="band soft"><div class="in"><h2>日本で、どの媒体を使うか</h2><p class="lead">したいことから選びます。全部を同時に始める必要はありません。</p>{media()}</div></div>' if k=='go-customers' else ''
    return f'''<div class="band" style="padding-top:0"><div class="in">{crumb(t)}<h1>{t}</h1><p class="lead" style="font-size:19px">{l}</p></div></div><div class="band"><div class="in"><nav class="stn" aria-label="日本で始める順番">{J(f'<a href="@{q}"{' aria-current="step"' if q==k else ""}><i>{m+1}</i>{ST.S[q][0]}</a>' for m,q in enumerate(ST.K))}</nav><h2>この段階ですること</h2><ol class="st">{J(f"<li><b>{d}</b></li>" for d in do)}</ol></div></div><div class="band"><div class="in"><h2>読む順番</h2>{lst}{f'<a class="nxt" href="@{nx}"><span>次の順番</span><b>{ST.S[nx][1]}</b></a>' if nx else ''}</div></div>{ex_}'''+(f'<div class="band"><div class="in">{coask()}</div></div>' if k in ('go-partner','go-setup') else '')
for k,v in ST.S.items(): P[k]=(v[1]+'｜日本で始める6つの順番',v[4],go(k),k,'ja')
# ---- できること
# 段階（左のだんだん細くなる帯）× PRと発信 × デジタル広告
FN=[('知ってもらう','megaphone',['プレスリリース','PR・イベント'],['コネクテッドTV（TVer、ABEMAなど）','タクシー広告']),
 ('興味を持ってもらう','eye',['インフルエンサー','SNS'],['YouTube広告','SNS広告','ディスプレイ広告']),
 ('調べてもらう','glass',['オウンドメディア','SEO・MEO対策'],['検索連動型広告']),
 ('申し込んでもらう','cart',['アフィリエイト'],['検索連動型広告']),
 ('また来て、<br>広めてもらう','heart',['SNS','PR・イベント'],['SNS広告'])]
FI=dict(megaphone='<path d="M4 10v5l3 0 9 5V5l-9 5zM8 15l1 5h3l-1-4M19 9q2 3 0 7"/>',eye='<path d="M2 12q10-13 20 0q-10 13-20 0z"/><circle cx="12" cy="12" r="3.500"/>',glass='<circle cx="10" cy="10" r="6.500"/><path d="M15 15l6 6"/>',cart='<path d="M2 4h3l3 11h10l3-8H6"/><circle cx="9" cy="20" r="1.500"/><circle cx="17" cy="20" r="1.500"/>',heart='<path d="M12 21C-4 11 6 0 12 7C18 0 28 11 12 21z"/>')
FUN=f'''<figure class="fn"><figcaption>知ってもらうところから、また来てもらうところまで</figcaption><div class="fh" aria-hidden="true"><span></span><b>戦略PR・発信</b><b>デジタル広告</b></div>{J(f"""<div class="fr f{i}"><h3><svg viewBox="0 0 24 24" aria-hidden="true">{FI[c]}</svg><span>{t}</span></h3><div class="fp"><i>戦略PR・発信</i>{J(f"<span>{x}</span>" for x in p)}</div><div class="fd"><i>デジタル広告</i>{J(f"<span>{x}</span>" for x in d)}</div></div>""" for i,(t,c,p,d) in enumerate(FN))}</figure>'''
n1=sum(1 for g in D['S'] for x in g[2] if len(x)<3);n2=sum(1 for g in D['S'] for x in g[2] if len(x)>2)
P['services']=('できること 集客の施策一覧','戦略PR、デジタル広告、AI検索対策、返信の仕組みづくりなど、運営会社MICHINARIに相談できる施策の一覧です。',f'''<div class="band" style="padding-top:0"><div class="in">{crumb('できること')}<h1>集客のことで、相談できること</h1><p class="lead">運営会社の{OP}が提供する支援の、短い一覧です。今受けられるのは{n1}施策、準備中が{n2}施策です。一部だけでも、まとめてでも相談できます。</p><p class="ovn">海外の会社には、戦略づくりだけをお手伝いしています。<a href="@overseas">海外の会社の方へ</a></p>{FUN}<div class="tabs" role="group" aria-label="目的" data-tabs="svc" style="margin-top:24px"><button type="button" data-v="">すべて</button>{J(f'<button type="button" data-v="{g[0]}">{g[0]}</button>' for g in D['S'])}</div><div id="svc">{J(f"""<section class="gp" data-t="{g[0]}"><h3>{g[0]}</h3><p class="lead">{g[1]}</p><div class="sv">{J(f"<div><b>{x[0]}</b>{x[1]}{' <i>準備中</i>' if len(x)>2 else ''}</div>" for x in g[2])}</div></section>""" for g in D['S'])}</div><p class="row" style="margin-top:28px"><a class="btn go" href="@contact">{PU.B}</a><a class="btn" href="{OPU}service/shisaku/">くわしい内容をMICHINARIのサイトで見る</a></p></div></div>
<div class="band soft"><div class="in g2 s"><div><h2>合う会社</h2><ul style="padding-left:1.3em;margin-top:12px"><li>マーケティングの担当がいない</li><li>問い合わせは来るのに、返信や見積もりが追いつかない</li><li>外注をやめても続けられる形にしたい</li></ul></div><div><h2>ほかの会社の方が合う場合</h2><ul style="padding-left:1.3em;margin-top:12px"><li>いちばん安い費用で、作業だけを頼みたい</li><li>基幹システムやアプリを開発したい</li><li>毎日の常駐が必要</li></ul><p style="margin-top:12px"><a href="@where-to-ask">頼み先の比較を読む</a></p></div></div></div>''','services','ja')
P['docs']=('お役立ち資料','チェックリスト、戦略シート、媒体の早見表など、無料で受け取れる資料の一覧です。',f'''<div class="band" style="padding-top:0"><div class="in">{crumb('資料')}<h1>お役立ち資料</h1><p class="lead">MICHINARIのサイトで、会社名とご連絡先を入力すると受け取れます。すべて無料です。</p><div class="g3" style="margin-top:28px">{J(map(dcard,D['D']))}</div></div></div>'''+cta,'docs','ja')
P['events']=('勉強会','集客の悩みをその場で直す、少人数の勉強会を準備しています。',f'''<div class="band" style="padding-top:0"><div class="in">{crumb("勉強会")}<h1>集客の悩みを、その場で直す会</h1><p class="lead">広島、福岡、オンラインで、少人数の会を準備しています。日にちと会場は、決まりしだいのせます。</p></div></div><div class="band"><div class="in"><div class="g3">{J(f'<section class="sl"><div class="mt"><span class="k">{e[0]}</span><span class="ch">準備中</span></div><h3 style="font-size:18px">{e[1]}</h3><p>{e[2]}</p></section>' for e in D['E'])}</div><p style="margin:28px 0 14px">案内がほしい方は、LINEか相談ページで「会の案内希望」と、参加したい地域を送ってください。</p><p class="row"><a class="btn go" href="{LINE}">LINEで送る</a><a class="btn" href="{OPU}contact/">相談ページから送る</a></p><p style="margin-top:24px">1対1で学びたい方は、<a href="@lesson">マンツーマンレッスン（準備中）</a>を見てください。</p></div></div>''','events','ja')
P['updates']=('更新情報 日本の決まりと広告の変更','日本の決まりと広告の変更のうち、公式のページで確かめたものを、することと一緒にのせています。',PU.updates(crumb('更新情報'),upd(NEW[:12],False),stack),'updates','ja')
P['lesson']=('海外で学ぶ人のための、マンツーマンレッスン（準備中）','海外にいる日本人に向けて、WEBマーケティングを1対1で学ぶレッスンを準備しています。',PU.lesson(crumb('マンツーマンレッスン'),LINE,OPU+'contact/'),'lesson','ja')
P['about']=('運営と記事の約束',f'{NAME}の運営会社、読んでほしい人、数字や広告の書き方の約束です。',f'''<div class="band" style="padding-top:0"><div class="in">{crumb('運営と記事の約束')}<h1>運営と記事の約束</h1><p class="lead">集客の仕事のやり方を、だれでも使える形にするためのメディアです。</p><dl class="t"><div><dt>名前の由来</dt><dd>今までマーケティングをしてこなかった会社が、マーケティングの力で売上を上げていく。そこまでの「道筋」を、順番に示すメディアです。<p>{OP}の中に事業部「{CF["division"]}」があり、その中にあるメディアが「{NAME}」です。</p></dd></div><div><dt>運営</dt><dd><a href="{OPU}">{OP}</a> <span>{DIV}</span><br>東京都渋谷区恵比寿南3-1-1 いちご恵比寿グリーングラス6F</dd></div><div><dt>読んでほしい人</dt><dd>マーケティングやFDM、いろいろな施策を学びたい人。はじめて集客の担当になった人、会社の社長、日本で売りたい海外の会社にも役立ちます。</dd></div><div><dt>取り上げること</dt><dd>はじめに、広告と解析、AI活用、LINE・PR・オフライン、売り方別、採用、FDMの7つと、日本市場参入</dd></div></dl></div></div>
<div class="band soft"><div class="in"><h2>記事の約束</h2><dl class="t"><div><dt>数字と出典</dt><dd>公的な情報は、もとのページを確かめて、確かめた日と一緒にのせます。自分たちの数字には、測った期間を書きます。</dd></div><div><dt>うまくいかなかったこと</dt><dd>やめたことや、やり直したことも書きます。</dd></div><div><dt>取材先の許可</dt><dd>会社名、写真、数字は、公開前に取材先に確認してもらいます。</dd></div><div><dt>広告の表示</dt><dd>お金や商品を受け取った記事には、題名の近くに「PR」と書きます。</dd></div><div><dt>自社のサービス</dt><dd>MICHINARIのサービスが出てくる比較には、運営会社であることを書きます。合わない場合も書きます。</dd></div><div><dt>AIの使い方</dt><dd>構成と下書き、言いすぎの洗い出しに使います。事実を確かめ、公開を決めるのは人です。</dd></div><div><dt>まちがいの連絡</dt><dd>内容がちがうと気づいたら、<a href="@contact">問い合わせ</a>から教えてください。確かめて直し、直した日を書きます。</dd></div></dl></div></div><div class="band"><div class="in"><h2>写真の出どころ</h2><p class="lead">記事の写真は、自由に使える条件で公開されているものです。撮影者ともとのページは次のとおりです。</p><ul class="nt" style="padding-left:1.4em;margin-top:16px">{J(f'<li><a href="{ph_.page(k)}">{v[0].split("/")[-1].rsplit(".",1)[0].replace("_"," ")}</a>　{v[1]}（{v[2]}）</li>' for k,v in ph_.PH.items() if k.startswith('s-'))}</ul></div></div>
''','about','ja')
P['contact']=('オンラインの無料相談','株式会社MICHINARIが、オンラインで無料の相談を受けています。取材、協賛、記事のまちがいの連絡も受けつけています。',PU.contact(crumb('相談と問い合わせ'),LINE,OPU,True),'contact','ja')
# ---- 記事ページ
def toc(hs,en,t=''): return f'<nav class="toc" aria-label="{"Contents" if en else "目次"}{t}"><b>{"Contents" if en else "目次"}</b>{J(f"""<a href="#{i}" data-go="{i}">{h}</a>""" for i,h in hs)}</nav>'
LD={}
def ahead(i,en,k,h,ds,dt):
    a=AI[i[3:] if en else i]
    b=a['id'];return f'<header class="ah"><!--sb:{b}--><p class="fo"><span class="ch">{k}</span></p><h1>{h}</h1><div class="dt">{by(en)}<div>{dt}</div></div><!--qf:{b}-->{ea(a)}<p class="ds">{ds}</p></header>'
def figs(i,s):  # 図解を、決めた見出しのすぐ下に入れる
    n=[0];md=FG.MD.get(i.replace('-setup',''));fx=lambda h:h.replace('<figcaption>',f'<p class="md">{md}</p>'+(f'<p class="mdl">{J(FG.logo(x,26) for x in FG.MDL[i])}</p>' if i in FG.MDL else '')+'<figcaption>',1) if md and 'f-lg2' not in h else h # 媒体の札
    l=dict((k,J(fx(h) for q,h in FG.FIG.get(i,[]) if q==k)) for k,_ in FG.FIG.get(i,[]))
    def f(m): n[0]+=1;return m[0]+l.get(n[0],'')
    assert max(l,default=0)<=s.count('</h2>'),i
    return re.sub('</h2>',f,s)
def by(en): return f'<div class="by">{im("img/michinari.webp",224,224)}<p><b>{"By" if en else "テキスト"} <a href="{OPU+"en/" if en else "@about"}">{"MICHINARI" if en else OP}</a></b><span>{"A marketing company in Tokyo" if en else "このメディアの運営会社"}</span></p></div>'
def art(i,h,desc,body,a=None):
    en=a is None;hs=[]
    def hh(m): k=f'{i}-{len(hs)+1}';hs.append((k,m[1]));return f'<h2 id="{k}">{m[1]}</h2>'
    body=re.sub(r'<h1>.*?</h1>\n?','',body);body=figs(i[3:] if en else i,body);body=re.sub(r'<h2>(.*?)</h2>',hh,body);body=stack(body).replace(' style="border:0"','')
    body=re.sub(r'\bid="(tpl\d*)"',r'id="t-\1"',body);body=re.sub(r'data-copy="(tpl\d*)"',r'data-copy="t-\1"',body)
    k=body.rindex('</div>',0,body.index('<h2 '))+6;ans,rest=body[:k],body[k:]
    ext={}
    for m in re.finditer(r'<a href="(https?://(?!michinari|lin\.ee)[^"]+)">(.*?)</a>',rest): ext.setdefault(m[1],re.sub('<.*?>','',m[2]))
    src=''
    if ext: src=f'<div class="src"><!--es:{i[3:] if en else i}--><b>{"Sources, checked on 27 December 2026" if en else f"出典（{a.get('dt',DATE)[:4]}年{int(a.get('dt',DATE)[5:7])}月{int(a.get('dt',DATE)[-2:])}日に確認）"}</b><ul>{J(f"""<li><a href="{u}">{t}</a>（{U.urlparse(u).netloc}）</li>""" for u,t in ext.items())}</ul></div>'
    if en:
        rel=[e for e in EN if e['id']!=i];pl=AI[i[3:]]['p']
        return f'''<div class="ar"><div class="ahw"><div class="in">{ahead(i,1,en_.T.get(c.P[AI[i[3:]]['p']],''),h,desc,'Updated 27 December 2026')}</div></div><div class="in artg"><article class="body">{ans}{toc(hs,1)}{rest}{src}<!--nx:{i[3:]}--><div class="fb">{ex(DOC['japan-entry-guide'],'Guide')}<div><h3>Free online consultation</h3><p>Tell us what you sell and who you want to reach. MICHINARI Inc. will talk with you online.</p><a class="btn go" href="@en-contact">Get a free online consultation</a></div></div><h2 id="{i}-next">Read next</h2><div class="g2 rel">{J(f"""{bx('@'+e['id'],EC_.ec(e['id'][3:]),'Guide',e['h'])}""" for e in rel)}</div><p class="crumb cb"><a href="@en">{NAME_EN}</a> &gt; <a href="@en-{pl}">{en_.T.get(c.P[pl],'')}</a> &gt; {h}</p></article><aside class="side ats">{toc(hs,1,' 2')}<a class="btn go" href="@en-contact">Free online consultation</a></aside></div></div>'''
    ng=''
    if i in FG.NG: hs.append((f'{i}-ng','よくある失敗と、避け方'));ng=f'<h2 id="{i}-ng">よくある失敗と、避け方</h2><div class="ng">'+J(f'<div><p><b>失敗</b>{x}</p><p><b>避け方</b>{y}</p></div>' for x,y in FG.NG[i])+'</div>'
    fid=f'{i}-faq';hs.append((fid,'よくある質問'));d=DOC[a['mid']]
    fb=f'''<div class="fb">{ex(d,'資料')}<div><h3>{PU.H}</h3><p>記事の内容を自社に当てはめて、最初の1つを一緒に決めます。</p><p class="row" style="margin:0"><a class="btn go" href="@contact">{PU.B}</a><a class="btn ol" href="{OPU}{d['u']}">先に資料を読む</a></p></div></div>'''
    rel=sorted([x for x in A if x['id']!=i],key=lambda x:-(2*(x['p']==a['p'])+3*(x['g']==a['g'])))[:4]
    LD[i]=[{"@context":"https://schema.org","@type":"Article","headline":h,"description":desc,"dateModified":UP.get(i,a.get("dt",DATE)).replace(".","-"),"author":{"@type":"Organization","name":OP,"url":OPU},"publisher":{"@type":"Organization","name":OP}},{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q_,"acceptedAnswer":{"@type":"Answer","text":t}} for q_,t in a['faq']]}]
    return f'''<div class="ar"><div class="ahw"><div class="in">{ahead(i,0,c.P[a['p']],h,a['d'],f'<span>{UP.get(i,a.get("dt",DATE))} 更新</span><span class="ch">{a["k"]}</span>')}</div></div><div class="in artg"><article class="body {a['p']}">{ans}
<div class="pk"><b>こんな悩みに答えます</b>{J(f'<div><i>{ic("p")}</i><span>{x}</span><b>{y}</b></div>' for x,y in a['pick'])}</div><div class="lr"><b>この記事で分かること</b><ul>{J(f'<li>{x}</li>' for x in a['learn'])}</ul></div>{toc(hs,0)}{rest}{ng}
<div class="keep"><div><b>小さく試す</b>{a['tr']}</div><div><b>社内に残す</b>{a['ke']}</div></div><h2 id="{fid}">よくある質問</h2><div class="fq">{J(f'<details{" open" if n==0 else ""}><summary>{x}</summary><p>{y}</p></details>' for n,(x,y) in enumerate(a['faq']))}</div>{src}<!--nx:{i}-->
{coask() if i in CO_ else fb}
<section class="wr"><h2>記事を書いた人</h2>{by(0)}<p>集客の仕事のやり方を、だれでも使える形にするためのメディアです。</p>{mr(al('about','運営と記事の約束'))}</section><p class="crumb cb"><a href="@top">トップ</a> ＞ <a href="@{a['p']}">{c.P[a['p']]}</a> ＞ {h}</p>
</article><aside class="side ats">{toc(hs,0," 2")}<a class="btn go" href="@contact">無料相談</a></aside></div></div><section class="rel gr"><div class="in"><h2 id="{i}-next">あわせて読みたい</h2><div class="g4 sw g4x">{J(map(card,rel))}</div>{mr(al(a['p'],c.P[a['p']]))}</div></section><section class="rel"><div class="in"><h2>新着記事</h2><div class="g3 sw">{J(card(x) for x in [y for y in newest() if y['id']!=i and y not in rel][:3])}</div>{mr(al('articles','記事をすべて見る'))}</div></section>'''
for a in A: P[a['id']]=(a['h'],a['d']+'。'+re.sub('<.*?>','',re.search(r'</b>(.*?)</div>',a['b'])[1])[:90],art(a['id'],a['h'],a['d'],a['b'],a),a['p'],'ja')
pgt=lambda h:re.sub(r'(<p class="crumb">(?:(?!</p>).)*</p>)(<h1>.*?</h1>)(<p class="lead"[^>]*>.*?</p>)?',r'<div class="pgt"><div class="w1x">\1\2\3</div></div>',h,count=1,flags=re.S)
for i,(t,d,h,n,l) in list(P.items()): P[i]=(t,d,pgt(h),n,l)
# ---- ほかの言語（日本語のページと同じ形。文は lang/*.txt）
AB={'en-'+k:(e['h'],e['p'],art(e['id'],e['h'],e['p'],D['body'][e['id']]['h'])) for e in EN for k in [e['id'][3:]]}  # 海外の会社向けに書いた記事
tr=lambda l,h,strict=False:l.page(h,TX,U.quote,strict)
JA=list(P)
for l in L_.ALL[1:]:
    for i in JA:
        j=l.id(i);t,d,h,n,_=P[i]
        if 'en-'+i in AB:
            t,d,h=AB['en-'+i];ecs=[];h=tr(l,re.sub(r'<span class="ec .*?</span></span><img[^>]*></span>|<figure class="fig.*?</figure>',lambda m:ecs.append(tr(l,m[0])) or '<!--ec-->',h,flags=re.S),True);h=re.sub('<!--ec-->',lambda m:ecs.pop(0),h)
            if l.code!='en': t,d=l.text(t,True),l.text(d,True)
            P[j]=(t,d,re.sub('<!--(?:sb|qf|nx|es):.*?-->',lambda m:tr(l,fill(m[0],False)),h),n,l.code);continue
        dot='。' if l.width=='full' else '. '
        if i in c.X: d=l.text(AI[i]['d'])+dot+l.text(re.sub('<.*?>','',re.search(r'</b>(.*?)</div>',AI[i]['b'])[1]))
        else: d=l.text(d)
        if i=='top': h=top(NEWX,True);t='{n}｜日本で事業を始めるための案内'.replace('{n}',NAME);d=l.text('日本で売れるかの確かめ方、規制、会社の設立、集客、採用を、海外の人に向けて順番に伝える無料の案内です。')
        if i=='trouble': h=pgt(trouble(True))
        if i=='articles': h=pgt(arts(True))
        if i=='contact': t,h='オンラインの無料相談',pgt(PU.contact(crumb('相談と問い合わせ'),LINE,OPU))
        if i=='updates': h=pgt(PU.updates(crumb('更新情報'),upd(NEWX[:12],True),stack))
        if i in ST.S: t=l.text(ST.S[i][1])+('｜' if l.width=='full' else ': ')+l.text('日本で始める6つの順番');l.T[t]=t
        P[j]=(l.text(t),d,tr(l,fill(h,False).replace('%JHR%',ST.JHR[1])),n,l.code)
        if i in LD: LD[j]=l.ld(LD[i])
for i in JA: t,d,h,n,l=P[i];P[i]=(t,d,fill(h,True).replace('%JHR%',ST.JHR[0]),n,l)
# ---- 下の階層の頭に置く、大きな英語（飾り。読み上げない）
BIG=dict(marketing='BASICS',ads='ADS & DATA',ai='AI',line='LINE & PR',btob='SALES',saiyo='HIRING',fdm='FDM',japan='JAPAN ENTRY',articles='ARTICLES',templates='TEMPLATES',check='CHECK',docs='DOCUMENTS',services='SERVICES',trouble='PROBLEMS',updates='UPDATES',lesson='LESSON',contact='CONTACT',about='ABOUT',talk='INTERVIEW',events='EVENTS',owner='OWNERS',staff='MARKETERS',overseas='OVERSEAS')|{k:f'STEP {n+1}' for n,k in enumerate(ST.K)}
for i,(t,d,h,n,l) in list(P.items()):
    w=BIG.get(L_.base(i))
    if w: P[i]=(t,d,re.sub(r'(<div class="pgt"><div class="w1x"><p class="crumb">(?:(?!</p>).)*</p>)',lambda m:m[1]+f'<p class="eh" aria-hidden="true">{w}</p>',h,count=1,flags=re.S),n,l)
# ---- 枠
def flds(): return [x for x in c.P.items() if x[0]=='japan' and not CUR[0]]+[x for x in c.P.items() if x[0]!='japan']  # 日本市場参入は、外国語では先頭、日本語では「もっと見る」
NAV=[('articles','記事'),('templates','ひな形'),('check','60秒診断'),('docs','資料')]
def head(nav):
    cur=lambda i:' aria-current="page"' if i==nav and not S else ''
    ln=lambda x:f'<a href="@{x[0]}"{cur(x[0])}>{x[1]}</a>' if isinstance(x,tuple) else filt('g:'+x,x)
    wh=[(k,AU.W[k][0]+'へ') for k in whos(not CUR[0])];go_=[(k,v[1]) for k,v in ST.S.items()]
    mn=J(map(ln,flds())) if CUR[0] else J(ln((k,v[0])) for k,v in ST.S.items())
    fj='' if CUR[0] else f'<details><summary>日本の会社向けの記事</summary>{J(map(ln,[x for x in c.P.items() if x[0]!="japan"]))}</details>'
    return f'<header class="top"><div class="in"><a class="brand" href="@top"><!--logo--><b>{E(NAME)}</b><span>運営：{OP}<i> {DIV}</i></span></a><nav class="mn" aria-label="おもなメニュー">{mn}<details class="lg mo"><summary>もっと見る</summary><ul>{J(f"<li>{ln(x)}</li>" for x in wh+[("updates","更新情報"),("trouble","困りごとから探す"),NAV[0]]+[("japan","日本市場参入")]*CUR[0]+NAV[1:]+[("services","できること")])}</ul></details></nav><button type="button" class="ic" id="mo-s" aria-label="記事を探す">{ic("s")}</button><a class="tl" href="@contact">無料相談</a><!--lang--><button type="button" class="ic" id="mo" aria-label="メニューを開く" aria-expanded="false" aria-controls="mm">{ic("m")}</button></div></header><div class="mm" id="mm" role="dialog" aria-modal="true" aria-label="メニュー" hidden><div><div class="t"><b>{E(NAME)}</b><button type="button" class="ic" id="mc" aria-label="メニューを閉じる">{ic("x")}</button></div><form id="hf" role="search">{ic("s")}<input type="search" id="hq" aria-label="言葉で探す" placeholder="検索：見積もり、AI、代理店"></form><nav class="whm" aria-label="何をしたいですか"><b>何をしたいですか</b>{J(map(ln,[(i,t) for i,t,_,_ in ST.JA] if CUR[0] else go_))}</nav><nav class="big" aria-label="すべてのメニュー">{J(map(ln,[("updates","更新情報"),("trouble","困りごとから探す"),("articles","すべての記事")]+wh+(flds() if CUR[0] else [])+NAV[1:]+[("services","できること")]))}{fj}<details><summary>もっと見る</summary>{J(map(ln,[("japan","日本市場参入")]*CUR[0]+list(c.G)+[("talk","社長の話"),("events","勉強会"),("lesson","マンツーマンレッスン"),("about","運営と記事の約束")]))}</details></nav><hr><!--langs--><p class="row"><a href="@contact">{PU.B}</a><a href="{LINE}">LINEで聞く</a></p></div></div>'
def foot():
    ul=lambda t,l:f'<div><b>{t}</b><ul>{J(f"<li>{x}</li>" for x in l)}</ul></div>';ln=lambda i,t:f'<a href="@{i}">{t}</a>';pp=f'<a href="{OPU}privacy/">プライバシーポリシー</a>'
    return ends()+f'<footer><div class="in"><div class="f3"><div class="fb1"><a class="brand" href="@top"><!--logo--><b>{E(NAME)}</b><span>運営：{OP} {DIV}</span></a></div><div class="fm"><p class="ci"><a href="@articles">すべての記事</a><a href="@about">運営と記事の約束</a></p><p>マーケティングを学びたい人のための、手順・比較・ひな形のメディア。</p><p>運営：<a href="{OPU}">{OP}</a> {DIV}</p><div class="fl3">{ul("読む",[ln(*x) for x in c.P.items()])}{ul("あなたに合う入口",[ln(k,AU.W[k][0]+"へ") for k in whos(False)]) if CUR[0] else ul("日本で始める順番",[ln(k,v[1]) for k,v in ST.S.items()]+[ln("overseas","海外の会社の方へ")])}{ul("使う",[ln("trouble","困りごとから探す"),ln("templates","ひな形"),ln("check","60秒診断"),ln("docs","無料の資料"),ln("events","勉強会"),ln("lesson","マンツーマンレッスン"),ln("updates","更新情報"),ln("services","できること")])}</div></div><div class="flg"><!--langs--></div></div><div class="fz"><p>{pp}{ln("talk","取材を受ける")}{ln("contact","相談と問い合わせ")}</p><p class="cp">© 2026 MICHINARI Inc.</p></div><a class="up" href="#top" data-up aria-label="上へもどる"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 15l7-7 7 7"/></svg></a></div></footer><p class="sc"><a href="@contact">{PU.B}</a><a href="{LINE}">LINEで聞く</a></p>'
GLOBE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M3 12h18M12 3c3 2.6 4 5.600 4 9s-1 6.400-4 9c-3-2.600-4-5.600-4-9s1-6.400 4-9"/></svg>'
def frame(f,l,i,*a):
    """見出しやフッターを、その言語の文と、ほかの言語の同じページへのリンクつきで返す"""
    CUR[0]=l.ja;h=f(*a);h=h if l.ja else tr(l,h);b=L_.base(i);T=lambda x:l.T.get(x,x)
    ul='<ul>'+J(f'<li><a href="@{x.id(b)}" lang="{x.tag}" hreflang="{x.tag}" data-l="{x.code}"{' aria-current="true"' if x is l else ''}>{x.name}</a></li>' for x in L_.ALL)+'</ul>'
    h=h.replace('<!--lang-->',f'<details class="lg"><summary aria-label="{T("言語を選ぶ")}">{GLOBE}<span class="n">{l.name}</span><span class="s">{l.short}</span></summary>{ul}</details>')
    h=h.replace('<!--logo-->',LOGO[not l.ja])
    return h.replace('<!--langs-->',f'<nav class="lgs" aria-label="{T("言語")}">{GLOBE}{ul}</nav>')
FAM=lambda l:('family=Zen+Kaku+Gothic+New:wght@500;700;900&' if l.ja else f'family=Noto+Sans+{l.font}:wght@500;700;900&') if l.font else ''
def font(*ls): return '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@500;600;700;900&'+('family=Archivo:wdth,wght@112,850&' if any(not l.ja for l in ls) else '')+J(map(FAM,ls))+'display=swap">'
ICON='<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" href="img/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/apple-touch-icon.png"><meta name="theme-color" content="#0b1423">'  # 元の絵は icon.py
css,js=open('style.css').read()+open('look.css').read(),open('site.js').read().replace('/*I18N*/{}',json.dumps({l.x:l.ui() for l in L_.ALL},ensure_ascii=False)).replace('/*LANGS*/{}',json.dumps({l.code:l.tag for l in L_.ALL}))
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+'/photo');os.makedirs(OUT+'/img')
for f in set(re.findall(r'src="((?:img|photo)/[^"]+)"',J(p[2] for p in P.values())+ends()))|({'img/og.png','img/og-en.png'} if BASE else set())|set(re.findall(r'url\((img/[^)]+)\)',css)): shutil.copy(f,f'{OUT}/{f}')  # 使う画像だけ
for f in ('icon.svg','apple-touch-icon.png','logo.svg','logo-japan.svg'): shutil.copy('img/'+f,OUT+'/img/'+f)
shutil.copy('img/favicon.ico',OUT+'/favicon.ico')
if S:
    secs=J(f'<section id="p-{i}" lang="{L_.BY[l].tag}" data-c="{l}" data-nav="{L_.BY[l].id(n) if n else ""}"{"" if i=="top" else " hidden"}>{fix(h,i)}</section>\n' for i,(t,d,h,n,l) in P.items())
    snap=open('preview.html').read()
    w=lambda f,*a:J(f'<div class="L" data-c="{l.code}" lang="{l.tag}"{"" if l.ja else " hidden"}>{fix(frame(f,l,l.id("top"),*a),"menu")}</div>' for l in L_.ALL)
    desc='集客と受注の手順を伝えるWebメディアの確認用サイト。記事、比較、ひな形、60秒診断を、目的、業種、言葉から探せる。記事の表紙が並ぶ読みもののサイト。'
    open(OUT+'/index.html','w').write(f'<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(NAME)}</title><meta name="claude:search" content="{desc}">{font(*L_.ALL)}<style>\n{css}</style></head><body data-single="1">\n<div class="pv"><div class="in">公開前の確認用です。Preview before launch.</div></div>{w(head,"")}\n<main>{secs}</main>{w(foot)}\n<script>{js}</script>{snap}</body></html>')
else:
    import hashlib;VER=hashlib.md5((css+js).encode()).hexdigest()[:8]
    open(OUT+'/style.css','w').write(css);open(OUT+'/site.js','w').write(js)
    for i,(t,d,h,n,l) in P.items():
        f='index.html' if i=='top' else i+'.html';u=f'{BASE}/{"" if i=="top" else f}';l=L_.BY[l];b=L_.base(i);ti=t if b=='top' else f'{t}｜{NAME}' if l.ja else f'{t} | {NAME_EN}'
        ogi='img/og.png' if l.ja else 'img/og-en.png'
        seo=f'<link rel="canonical" href="{u}"><meta property="og:url" content="{u}"><meta property="og:image" content="{BASE}/{ogi}">' if BASE else '<meta name="robots" content="noindex">'
        if BASE: seo+=J(f'<link rel="alternate" hreflang="{g}" href="{BASE}/{"" if x=="top" else x+".html"}">' for g,x in [(y.tag,y.id(b)) for y in L_.ALL]+[('x-default',b)])
        ld=J(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in LD.get(i,[]))
        open(f'{OUT}/{f}','w').write(f'<!DOCTYPE html>\n<html lang="{l.tag}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(ti)}</title><meta name="description" content="{E(d)}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:type" content="{"article" if i in LD else "website"}"><meta property="og:site_name" content="{E(l.media)}"><meta name="twitter:card" content="summary_large_image">{seo}{ICON}{font(l)}<link rel="stylesheet" href="style.css?v={VER}">{ld}</head><body>\n{fix(frame(head,l,i,n),i)}\n<main>{fix(h,i)}</main>\n{fix(frame(foot,l,i),i)}\n<script src="site.js?v={VER}"></script></body></html>')
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n' if BASE else 'User-agent: *\nDisallow: /\n')
    if BASE: open(OUT+'/googled6d272352f10d2fe.html','w').write('google-site-verification: googled6d272352f10d2fe.html')  # Search Console の持ち主の確認。消すと登録が外れる
    if BASE and not BASE.endswith('.github.io') and BASE.count('/')==2: open(OUT+'/CNAME','w').write(BASE.split('/')[2]+'\n')  # GitHub Pages の独自ドメイン
    if BASE: open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+J(f'<url><loc>{BASE}/{"" if i=="top" else i+".html"}</loc><lastmod>{ISO}</lastmod></url>' for i in P)+'</urlset>')
L_.report()
if not S: open(OUT+'/.nojekyll','w').close()  # GitHub Pages がそのまま配れるようにする
print(OUT,len(P),'pages')
