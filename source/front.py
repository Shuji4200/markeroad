# トップの並び（2027-01-01）。build.py の中で読み込む。並びを変えるときは、下の top() の順番を入れかえる
GRP=[('集客する','知ってもらい、問い合わせをもらうための方法です。',['ads','line']),('売る・人を採る','問い合わせを受注や採用につなげるための方法です。',['btob','saiyo']),('仕組みをつくる','はじめ方を決めて、社内で続けるための方法です。',['marketing','ai','fdm']),('日本で始める','海外から日本に来る会社と、日本で会社をつくる人のための方法です。',['japan'])]
WD=dict(ads=[('広告費','ad-budget'),('LP','lp-guide'),('Google広告','google-ads'),('Meta広告','meta-ads'),('TikTok広告','tiktok-ads'),('X広告','x-ads'),('GA4','ga4'),('Search Console','search-console'),('P-MAX','pmax-start'),('目標CPA','target-cpa')],
 line=[('LINE公式アカウント','line-official'),('プレスリリース','press-release'),('SNS','sns-users'),('インフルエンサー','influencer-tiers'),('展示会','after-exhibition'),('Googleビジネスプロフィール','google-business')],
 btob=[('見積もり','estimate-followup'),('導入事例','case-study-making'),('顧客インタビュー','customer-interview'),('TikTok Shop','tiktok-shop')],
 saiyo=[('求人媒体','job-media'),('求人','hiring-japan'),('FDMの求人','fdm-jobs')],
 marketing=[('マーケティングとは','marketing-toha'),('代理店','where-to-ask'),('引き継ぎ','handover'),('用語集','glossary')],
 ai=[('AIの選び方','ai-tools'),('AI検索対策','geo-llmo'),('ChatGPT','ai-search'),('返信','ai-reply'),('AIのルール','ai-shikumi')],
 fdm=[('FDE','fdm-fde'),('成功事例','genba-cases'),('FDMの求人','fdm-jobs')],
 japan=[('デジタルマーケティング','japan-digital'),('BtoB営業','japan-btob'),('ネット通販','japan-ec'),('展示会','japan-expo'),('会社設立','company-setup'),('在留資格','startup-visa'),('輸入の決まり','japan-rules'),('協業','collaboration'),('アライアンス','alliance'),('M&A','business-ma')])  # 箱の中の行（言葉、記事）
TEN=['marketing-toha','digital-marketing','first-30-days','where-to-ask','sns-users','google-ads','geo-llmo','ai-shikumi','ads-numbers','lead-leak']
KT=['手順','解説','比較']
own=lambda ab:[r for r in ALL if r[5] is card] if ab else ALL
n_=lambda f,ab:sum(1 for r in own(ab) if f(r))
fn_=lambda i,ab:len(fart(i))+(0 if ab else sum(1 for r in ALL if r[4]==i and r[5] is not card))  # 分野のページに出る本数
def zt(t,p='',l='',e=''): return f'<div class="zt">{f"""<p class="ze" aria-hidden="true">{e}</p>""" if e else ""}<h2>{t}</h2>{f"<p>{p}</p>" if p else ""}{l}</div>'
dt_=lambda a:UP.get(a['id'],a.get('dt',DATE))
kt=lambda a:f'<span class="zk"><i>{a["k"]}</i><time>{a.get("dt",DATE)}</time></span>'
def zc(a,cl='zc'): return f'<a class="{cl}" href="@{a["id"]}">{ea(a)}{kt(a)}<b>{a["h"]}</b></a>'
def zhero(ab,ids):
    h,p=('日本での事業を、<br>順番に調べる','7つの言語で読める、無料の案内です。制度や数字には、出典と確かめた日をのせています。') if ab else ('マーケティングを、<br><em>道順</em>で学ぶ','何から始めるか迷わないように、マーケの手順を順番に並べました。記事もひな形も、会員登録なしで読めます。')
    use=[];l=[]
    for k in KT+['']:  # 種類ごとに、いちばん新しい1本
        a=next(a for a in newest() if (a['k']==k if k else a['k'] not in KT) and a['id'] not in use and (not ab or a['id'] in ids or not k));use.append(a['id']);l.append(a)
    l.sort(key=lambda a:a.get('dt',DATE),reverse=True)
    num=[('扱う分野',len(c.P),'articles'),('記事',len(own(ab)),'articles'),('ひな形',len(TT),'templates'),('対応言語',len(L_.ALL),'')]
    return f'''<section class="zh"><div class="in"><div><p class="zl"><i>{"海外の会社と、日本で起業する人" if ab else "はじめての担当者と、中小企業"}</i><span>のためのメディア</span></p><h1>{h}</h1><p class="zp">{p}</p><ul class="zn">{J(f'<li><b>{n}</b><span>{t}</span></li>' for t,n,_ in num)}</ul><p class="zq">言葉で探す</p>{sbox(ab)}<p class="oft"><b>よく見るページ</b>{J(f'<a href="@{i}">{t}</a>' for i,t in (ST.OFTEN if ab else ST.OFTENJ))}</p></div><div class="z4"><h2><i>NEW</i>種類ごとの最新記事</h2><div>{J(map(zc,l))}</div></div></div></section>'''
def zstrip(ids): a=AI[ids[0]];return f'<section class="zs"><div class="in"><b>更新情報</b><time>{dt_(a)}</time><a href="@{a["id"]}">{a["h"]}</a>{al("updates","すべて見る")}</div></section>'
def zban(): return f'<section class="zb"><div class="in"><div><h2>どこから直すかを、60秒で決める</h2><p>8つの質問に答えると、最初に直す所と読む記事が出ます。</p></div><a class="btn go" href="@check">診断を始める</a></div></section>'
def znew(ab,ids):
    nw=[AI[i] for i in ids]+[a for a in newest() if a['id'] not in ids] if ab else newest()
    def pn(k,l): a,r=l[0],l[1:6];return f'<div class="zw"{" hidden data-all=0" if k else ""} data-t="{k or "*"}"><a class="zf" href="@{a["id"]}">{ea(a)}{kt(a)}<b>{a["h"]}</b><span>{a["d"]}</span></a><div>{J(zc(x,"zr") for x in r)}</div></div>'
    tb=J(f'<button type="button" data-v="{k}" aria-pressed="{"false" if k else "true"}">{k or "すべて"}</button>' for k in ['']+KT)
    return f'''<section class="zz znw"><div class="in">{zt("新着",l=al("articles","記事をすべて見る"),e="NEW")}<div class="ztb" data-tabs="znp">{tb}</div><div class="zg"><div id="znp">{J(pn(k,[a for a in nw if not k or a["k"]==k]) for k in [""]+KT)}</div><aside><section><h3>記事の約束</h3><ul><li>数字には、出典と確かめた日を書きます。</li><li>やめたことや、やり直したことも書きます。</li><li>お金や商品を受け取った記事には、題名の近くに「PR」と書きます。</li></ul>{al("about","運営と記事の約束")}</section></aside></div></div></section>'''
def zfind(ab):
    def cat_(i): return f'<section class="zcat{" zw1" if i=="japan" else ""}"><a class="zh3" href="@{i}"><i>{im(f"img/il-{FD.ICO[i]}.svg",224,182)}</i><b>{c.P[i]}</b><em>{fn_(i,ab)}</em></a><ul>{J(f"""<li><a href="@{k}"><span>{t}</span></a></li>""" for t,k in WD[i])}</ul></section>'
    g=sorted(GRP,key=lambda x:x[0]!='日本で始める') if ab else GRP
    ind='' if ab else f'<div class="zi"><h3>業種から探す</h3><p>{J(filt("n:"+n,f"<span>{n}</span><span class=c>{IN[n]}</span>") for n in sorted(IN,key=lambda n:-IN[n]))}</p></div>'
    w=f'<div class="zi"><h3>立場から探す</h3><p>{J(f"""<a href="@{k}">{AU.W[k][0]}</a>""" for k in whos(ab))}</p></div>'
    return f'<section class="zz zfi" id="find"><div class="in">{zt("目的から探す","したいことを選ぶと、読む順番と記事が出ます。数字は記事の数です。",e="FIND")}{J(f"""<div class="zgr n{len(l)}"><h3>{t}</h3><p>{d}</p><div>{J(map(cat_,l))}</div></div>""" for t,d,l in g)}{ind}{w}{mr(al("articles","記事をすべて見る"))}</div></section>'
def zroad():
    pt=[(13,78,'search'),(37,54,'mail'),(62,42,'board'),(87,18,'baton')]
    return f'''<section class="zz zro"><div class="in"><div class="zrd"><svg viewBox="0 0 640 400" aria-hidden="true"><path d="M-20 352C120 372 150 300 196 246S330 236 388 190S500 130 556 84S640 20 680 -10" fill="none" stroke="#111" stroke-width="58"/><path d="M-20 352C120 372 150 300 196 246S330 236 388 190S500 130 556 84S640 20 680 -10" fill="none" stroke="#ffd91a" stroke-width="5" stroke-dasharray="24 18"/></svg>{J(f"""<a href="{"articles.html?f="+U.quote("g:"+c.G[n])}" data-f="g:{c.G[n]}" style="--x:{x}%;--y0:{y}%"><i>{im(f"img/il-{g}.svg",224,182,0)}</i><b>{c.G[n]}</b></a>""" for n,(x,y,g) in enumerate(pt))}</div><div><p class="ze" aria-hidden="true">ABOUT</p><h2>集客から受注まで、<br>1本の道筋で分かる</h2><p>見つけてもらう所から、社内で続ける所までを4つの段に分けています。今止まっている段を選ぶと、読む記事が出ます。</p>{mr(al("about","運営と記事の約束")+al("trouble","困りごとから探す"))}</div></div></section>'''
def zco(): return f'''<section class="zz zco"><div class="in"><div>{im("img/pp-company.svg",800,500)}<div><p class="ze" aria-hidden="true">COMPANY</p><h2>運営会社</h2><p>株式会社MICHINARIの道筋事業部が運営しています。</p><ul>{J(f"""<li><a href="@{i}">{t}</a></li>""" for i,t in (("about","運営と記事の約束"),("services","できること"),("docs","無料の資料"),("lesson","マンツーマンレッスン"),("updates","更新情報"),("contact","相談と問い合わせ")))}</ul></div></div></div></section>'''
def zpick(ab): l=[a for a in newest() if a['k']=='比較'][:4];return f'<section class="zz"><div class="in">{zt("比べて決める","頼み先や方法のちがいを、表で比べられる記事です。",filt("k:比較","比較の記事を見る",AL),e="COMPARE")}<div class="z8">{J(map(zc,l))}</div></div></section>'
def zcase(): return f'<section class="zz zca"><div class="in">{zt("現場を直して、数字が変わった会社","中小企業白書などの公開情報から、課題と解決をまとめました。MICHINARIの支援先ではありません。",al("genba-cases","4社の事例を読む"),e="CASE STUDIES")}<div class="zcl">{J(f"""<a href="@genba-cases">{EC_.pc(p,v)}<div><b>{n}</b><strong>{t}</strong><span class="zk"><i>{g}</i></span><dl><div><dt>課題</dt><dd>{q}</dd></div><div><dt>解決</dt><dd>{s}</dd></div></dl></div></a>""" for n,g,t,q,s,p,v in CASE)}</div></div></section>'
def zten(ab):
    l=list(ORD)[:10] if ab else TEN
    return f'<section class="zz zte"><div class="in">{zt("最初に読む10本","読まれた数の順位ではありません。編集部が、はじめての人が読む順番に並べました。",e="START HERE")}<ol>{J(f"""<li><a href="@{i}"><span><i>{AI[i]["k"]}</i><b>{AI[i]["h"]}</b></span>{ea(AI[i])}</a></li>""" for i in l)}</ol></div></section>'
def ztool(): return f'<section class="zz"><div class="in">{zt("そのまま使えるひな形","会員登録も入力もいりません。コピーして、自社の言葉に直して使えます。",al("templates","ひな形をすべて見る"),e="TEMPLATES")}<div class="z3 zto">{J(f"""<a href="@{t["a"]}"><i>{c.G[t["g"]]}</i><b>{t["n"]}</b><span>{im(f"img/il-{g}.svg",224,182)}</span></a>""" for t,g in zip([t for k in ("lead-leak","ads-numbers","ai-shikumi") for t in TT if t["a"]==k],("board","chart","ai")))}</div></div></section>'
def zlast(ab,ids): l=([AI[i] for i in ids]+[a for a in newest() if a["id"] not in ids])[6:14] if ab else newest()[6:14];return f'<section class="zz zla"><div class="in">{zt("ほかの新しい記事",e="ARTICLES")}<div class="z8">{J(map(zc,l))}</div><p class="zmo"><a class="btn" href="@articles"><span>記事の一覧を見る</span><em>{len(own(ab))}</em></a></p></div></section>'
def zprob(ab): return f'<section class="zz zpr"><div class="in">{zt("困りごとから探す","近いものを選ぶと、よくある原因と、直す手順が分かります。",al("trouble","すべて見る"),e="PROBLEMS")}{tiles(ab)}</div></section>'
def zstep(): return f'<section class="zz zst"><div class="in">{zt("日本で始める6つの順番","1から6まで、順番に読むと、日本で始める準備ができます。",e="SIX STEPS")}{six(SIX)}</div></section>'
def zmed(): return f'<section class="zz"><div class="in">{zt("日本で、どの媒体を使うか","したいことから選びます。全部を同時に始める必要はありません。",e="MEDIA IN JAPAN")}{media()}</div></section>'
def guide(): return f'<details class="gd"><summary aria-label="案内"><img src="img/icon.svg" alt="" width="40" height="40"><b>案内</b></summary><div><b>どこから見ますか</b>{J(f"""<a href="@{k}">{AU.W[k][0]}</a>""" for k in whos(not CUR[0]))}<a href="@trouble">困りごとから探す</a><a href="@check">60秒診断</a><a href="@contact">{PU.B}</a></div></details>'
def top(ids,ab=False):
    return J([zhero(ab,ids),zstrip(ids),zstep() if ab else zroad(),znew(ab,ids),zfind(ab),zmed() if ab else zcase(),'' if ab else zpick(ab),zten(ab),zprob(ab),'' if ab else ztool(),zlast(ab,ids),zco()])
