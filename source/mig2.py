import re
b=open('build.py').read()
def r(a,c,n=1):
    global b
    assert b.count(a)>=1,a[:80]; b=b.replace(a,c) if n==0 else b.replace(a,c,n)
r("import content as c,photos as ph_","import content as c,photos as ph_,english as en_")
r("NAME,OP,OPU,BASE=CF['name'],CF['operator']","NAME,NAME_EN,OP,OPU,BASE=CF['name'],CF['name_en'],CF['operator']")
# 英語の記事ページ
r('''rel=[e for e in EN if e['id']!=i];hs2=hs''','''rel=[e for e in EN if e['id']!=i];pl=AI[i[3:]]['p']''')
r('''<p class="crumb"><a href="@en">Guides</a> &gt; {h}</p>''','''<p class="crumb"><a href="@en">{NAME_EN}</a> &gt; <a href="@en-{pl}">{en_.T[c.P[pl]]}</a> &gt; {h}</p>''')
r('''<aside class="side">{toc(hs,1,' ')}</aside>''','''<aside class="side">{tr(rank)}{tr(promo)}{toc(hs,1,' (side)')}</aside>''')
r("ahead(i,1,'Guide',h,","ahead(i,1,en_.T[c.P[AI[i[3:]]['p']]],h,")
b=re.sub(r"P\['en'\]=\(.*\n",'',b)
r("for a in A: P[a['id']]=","tr=lambda h:en_.page(h,TX,utm_quote=U.quote,single=S)\nfor a in A: P[a['id']]=")
# 英語版：日本語のページから同じ形で作る
r("# ---- 枠\n",'''# ---- 英語版（日本語のページと同じ形。文は en/*.txt）
JA=[i for i in P if P[i][4]=='ja'];HAVE={e['id'] for e in EN}
for i in JA:
    j=en_.eid(i)
    if j in HAVE: P[j]=P[j][:3]+(P[i][3],'en');continue
    t,d,h,n,_=P[i]
    if i in c.X: d=en_.text(AI[i]['d'])+'. '+en_.text(re.sub('<.*?>','',re.search(r'</b>(.*?)</div>',AI[i]['b'])[1]))
    else: d=en_.text(d)
    if i=='top': h=h.replace(bx('@en-japan-test',th('en-japan-test'),'English',ENT['en-japan-test']['h'],ENT['en-japan-test']['p'],chip('Guide')),card(AI['influencer']))
    P[j]=(en_.text(t),d,tr(h),n,'en')
    if i in LD: LD[j]=en_.ld(LD[i],OPU)
# ---- 枠
''')
r(",('en','English')]\nSVG","]\nSVG")
b=re.sub(r"    if en: return f'<header.*\n",'',b);b=re.sub(r"    if en: return f'<footer.*\n",'',b)
r("def head(en,nav):","def head(nav):");r("def foot(en):","def foot():")
r('''<a class="tl" href="@contact">相談する</a><button''','''<a class="tl" href="@contact">相談する</a><!--lang--><button''')
r(''',("en","English")]))}</details>''',''']))}</details>''')
r('''<hr><p class="row"><a href="@contact">相談する</a>''','''<hr><p class="row"><!--lang--><a href="@contact">相談する</a>''')
r(''',ln("en","English guides")])''',''',"<!--lang-->"])''')
r('''FONT='<link''','''GLOBE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0M3 12h18M12 3c3 2.6 4 5.600 4 9s-1 6.400-4 9c-3-2.600-4-5.600-4-9s1-6.400 4-9"/></svg>'
def frame(f,en,i,*a):
    """見出しやフッターを、その言語の文と、もう一方の言語の同じページへのリンクつきで返す"""
    h=f(*a);h=tr(h) if en else h;to=en_.jid(i) if en else en_.eid(i)
    return h.replace('<!--lang-->',f'<a class="lg" href="@{to}" lang="{"ja" if en else "en"}" hreflang="{"ja" if en else "en"}">{GLOBE}{"日本語" if en else "English"}</a>')
FONT='<link''')
b=re.sub(r'again=.*\n','',b);r(".read()+again",".read()")
r('data-nav="{n}"','data-nav="{en_.eid(n) if l=="en" and n else n}"')
r('''fix(x,"menu")}</div>\'''','''fix(x,"menu")}</div>\'''')
r('''{w(0,head(0,""))}{w(1,head(1,""))}''','''{w(0,frame(head,0,"top",""))}{w(1,frame(head,1,"en",""))}''')
r('''{w(0,foot(0))}{w(1,foot(1))}''','''{w(0,frame(foot,0,"top"))}{w(1,frame(foot,1,"en"))}''')
r('''<span>公開前の確認用です。媒体名「{E(NAME)}」は仮の名前です。</span>''','''<span class="L-ja">公開前の確認用です。媒体名「{E(NAME)}」は仮の名前です。</span><span class="L-en" hidden>Preview before launch. The name “{E(NAME_EN)}” is a working title.</span>''')
r('''f'{t}｜{NAME}\'''','''f'{t} | {NAME_EN}' if en else f'{t}｜{NAME}\'''')
r('''<meta name="robots" content="noindex">\'\n''','''<meta name="robots" content="noindex">\'
        if BASE: seo+=J(f'<link rel="alternate" hreflang="{g}" href="{BASE}/{"" if x=="top" else x+".html"}">' for g,x in (('ja',en_.jid(i)),('en',en_.eid(i)),('x-default',en_.jid(i))))\n''')
r('content="{E(NAME)}"><meta name="twitter','content="{E(NAME_EN if en else NAME)}"><meta name="twitter')
r('{fix(head(en,n),i)}','{fix(frame(head,en,i,n),i)}');r('{fix(foot(en),i)}','{fix(frame(foot,en,i),i)}')
r("print(OUT,","en_.report()\nprint(OUT,")
b=b.replace("i in c.EN_TH","i in ENT")
r("ogi=f'photo/{i}.webp' if i in c.X or i in ENT else","ogi=f'photo/{i}.webp' if i in c.X or i in ENT else f'photo/{i[3:]}.webp' if i[3:] in c.X else")
open('build.py','w').write(b)
s=open('site.js').read()
def q(a,c):
    global s
    assert a in s,a[:70]; s=s.replace(a,c)
q("{const $=i=>document.getElementById(i),all","{const G=i=>document.getElementById(i),all")
q("$(a.dataset.go)","G(a.dataset.go)");q("$(b.dataset.copy)","G(b.dataset.copy)");q("$(w.dataset.tabs)","G(w.dataset.tabs)")
q("// 記事を探す\nlet setF=()=>{};","// ここから下は言語ごとに動かす（英語版の id は末尾が -en）\nconst SET={};\nfor(const X of ['','-en']){const $=i=>G(i+X),L=(ja,en)=>X?en:ja,ART=X?'en-articles':'articles';\n// 記事を探す\nlet setF=()=>{};")
q("n?n+'件':'合うものがありません。言葉か条件を変えてください。'","n?L(n+'件',n===1?'1 result':n+' results'):L('合うものがありません。言葉か条件を変えてください。','No results. Try another word or filter.')")
q("setF(new URLSearchParams(location.search).get('f')||'q:')}","setF(new URLSearchParams(location.search).get('f')||'q:');SET[ART]=setF}")
q("o?'自動の切りかえを止める':'自動の切りかえを始める'","o?L('自動の切りかえを止める','Stop the slideshow'):L('自動の切りかえを始める','Start the slideshow')")
q("location.hash==='#articles')scrollTo(0,0);location.hash='articles'}else location.href='articles.html?f='","location.hash==='#'+ART)scrollTo(0,0);location.hash=ART}else location.href=ART+'.html?f='")
q("names=['見つけてもらう','問い合わせにつなげる','受注につなげる','社内で続ける']","names=L(['見つけてもらう','問い合わせにつなげる','受注につなげる','社内で続ける'],['Get found','Get enquiries','Win the order','Keep it in-house'])")
q("document.querySelector(`[name=q${i}]:checked`)","$('dz').querySelector(`[name=q${i}]:checked`)")
q("$('q'+miss+'-0')","$('q'+miss+'-0')")
q("`${miss+1}問目がまだです。分からないときは「不明」を選んでください。`","L(`${miss+1}問目がまだです。分からないときは「不明」を選んでください。`,`Question ${miss+1} is not answered yet. If you don’t know, choose “Not sure”.`)")
q("'大きく止まっている所は見つかりませんでした'","L('大きく止まっている所は見つかりませんでした','We didn’t find a place where you are badly stuck')")
q("'次に人を増やす準備ができています。見つけてもらう所を広げます。'","L('次に人を増やす準備ができています。見つけてもらう所を広げます。','You are ready to bring in more people. Work on getting found.')")
q("`2問中${ok[i].filter(Boolean).length}問が「はい」`","L(`2問中${ok[i].filter(Boolean).length}問が「はい」`,`“Yes” to ${ok[i].filter(Boolean).length} of 2`)")
q("all('[data-r]',c=>","$('dzo').querySelectorAll('[data-r]').forEach(c=>")
q("$('q0-0').focus()})}\n","$('q0-0').focus()});$('dzo').querySelectorAll('.ag').forEach(b=>b.addEventListener('click',()=>$('dza').click()))}}\n")
q("if(a.dataset.f)setF(a.dataset.f);else if(a.getAttribute('href')==='#articles')setF('q:')","const f=SET[a.getAttribute('href').slice(1)];if(f)f(a.dataset.f||'q:')")
q("if(!$('p-'+v))v='top';const s=$('p-'+v)","if(!G('p-'+v))v='top';const s=G('p-'+v)")
q("if(first!==true)scrollTo","all('a.lg',a=>a.setAttribute('href','#'+(en?(v==='en'?'top':v.slice(3)):(v==='top'?'en':'en-'+v))));if(first!==true)scrollTo")
open('site.js','w').write(s)
