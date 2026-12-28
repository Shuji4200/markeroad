"""路面の文字。道路に書かれた「止まれ」のように、文字を幅と高さいっぱいに引きのばす。
表紙の言葉は T に「行/行」で書く（2行まで。1行は2〜4文字がきれい）。訳は lang/*.txt の 〔 〕 の行。
SVGの textLength を使うので、書体が変わっても幅がずれない。"""
import re,html,unicodedata as ud
T={'fdm-fde':'FDM/FDE','fdm-jobs':'求人/3件','genba-cases':'4社','ads-2026':'2026/広告','target-cpa':'いくら/まで？','pmax-start':'P-MAX','customer-interview':'聞く/10問','case-study-making':'事例','after-exhibition':'名刺の/あと',
'where-to-ask':'どこに/頼む？','estimate-followup':'3回/連絡','first-30-days':'30日','first-month':'1か月','five-questions':'5問','ai-reply':'線引き','influencer':'3つ/決める','ai-search':'AIに/出る？','japan-test':'売れる？','handover':'残す','after-influencer':'投稿の/あと','search-record':'27本','distributor-questions':'10問',
'aio-aeo-llmo':'AIO/LLMO','fdm-cost':'費用/10社','fdm-companies':'8社','inquiry-response':'早く/返す','fdm-handover':'引き継ぐ','reform-followup':'リフォーム','construction-direct-orders':'直接/受注','staffing-application-response':'3日','video-production-orders':'動画','factory-inquiry':'町工場','ryokan-direct-booking':'直接/予約','vacant-house-consultation':'空き家','car-inspection-repeat':'車検','fdm-work-example':'FDM','abm-pmf':'PMF/ABM','btob-strategy':'1枚に','web-ad-types':'広告','sns-marketing':'SNS','first-3-months':'3か月','inhouse-marketing':'育てる','agency-not-working':'数字/5つ','hp-no-inquiry':'原因/7つ','ai-gyomu':'減らす','new-service':'5手順','before-hiring-marketer':'採用？/外注？','external-cmo':'CMO','cmo-vs-agency':'ちがい',
'growth-checklist':'集客/点検','fdm-guide':'FDM/資料','btob-strategy-sheet':'戦略','hp-checklist':'サイト/点検','marketing-3months':'3か月','ai-task-sheet':'書き出す','media-guide':'早見表','ai-search-guide':'AI/検索','japan-entry-guide':'日本/進出'}
# 0=黒地に白 1=オレンジ地に黒 2=白地に黒 3=黒地にオレンジ
VAR={'fdm-fde':1,'fdm-jobs':0,'genba-cases':3,'ads-2026':1,'target-cpa':2,'pmax-start':3,'customer-interview':1,'case-study-making':0,'after-exhibition':2,'influencer':1,'ai-search':3,'estimate-followup':0,'first-30-days':0,'where-to-ask':2,'five-questions':1,'first-month':2,'ai-reply':3,'handover':1,'japan-test':1,'distributor-questions':0,'ryokan-direct-booking':1,'factory-inquiry':0,'car-inspection-repeat':2,'construction-direct-orders':3,'vacant-house-consultation':1,'staffing-application-response':0,'growth-checklist':1,'hp-checklist':0,'marketing-3months':2}
def ec(i,v=None):
    if v is None: v=VAR.get(i,sum(map(ord,i))%4)
    return f'<span class="ec v{v}" aria-hidden="true"><span class="et">〔{T[i]}〕</span></span>'
CJK=re.compile(r'[\u1100-\u11ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]')
wid=lambda s:sum(1 if ord(c)>0x2e80 else .3 if c in " I1'.-" else .62 for c in s)
def row(s,cl='',st=''):
    """1行を、入れ物の幅と高さいっぱいにのばす"""
    s=s.strip()
    if CJK.search(s): f,y=109,94
    elif any(ud.combining(c) for c in ud.normalize('NFD',s)): s=s.upper();f,y=86,80
    else: s=s.upper();f,y=139,99
    return f'<svg class="rw{cl}" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"{st}><text x="0" y="{y}" font-size="{f}" textLength="100" lengthAdjust="spacingAndGlyphs">{html.escape(s)}</text></svg>'
UP='<svg class="up1" viewBox="0 0 60 100" preserveAspectRatio="none" aria-hidden="true"><path d="M30 0 60 48H41V100H19V48H0Z"/></svg>'
def fit(h):
    """訳したあとの文字を、路面の文字に変える"""
    un=html.unescape
    def cover(m):
        l=un(m[1]).split('/');return '<span class="et">'+''.join(row(x,'',f' style="flex:{10/max(wid(x),1.6):.2f}"') for x in l)+'</span>'
    def hero(m):
        a,b,c=un(m[1]).split('/');return f'<span class="r1">{"".join(row(x," on" if n==0 else "") for n,x in enumerate(a.split(";")))}</span><span class="r2">{row(b)}</span><span class="r3">{row(c)}{UP}</span>'
    h=re.sub(r'<span class="et">〔?([^<]*?)〕?</span>',cover,h)
    h=re.sub(r'<span class="hx">([^<]*)</span>',hero,h)
    def word(m):
        t=un(m[1]);same=un(re.sub('<[^>]+>','',m[2])).strip()==t.strip()
        return f'<div class="wd" aria-hidden="true">{row(t)}</div><h1{" class=vh" if same else ""}>{m[2]}</h1>'
    return re.sub(r'<div class="wd">([^<]*)</div>\s*<h1>(.*?)</h1>',word,h,flags=re.S)
