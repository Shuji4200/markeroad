"""表紙と大きな見出し。銀の道の絵（img/road-*.webp。covers.mjs で作る）の上に、短い言葉をのせる。
表紙の言葉は T に「行/行」で書く（2行まで。1行は2〜4文字がきれい）。訳は lang/*.txt の 〔 〕 の行。"""
import re,html
T={'where-to-ask':'どこに/頼む？','estimate-followup':'3回/連絡','first-30-days':'30日','first-month':'1か月','five-questions':'5問','ai-reply':'線引き','influencer':'3つ/決める','ai-search':'AIに/出る？','japan-test':'売れる？','handover':'残す','after-influencer':'投稿の/あと','search-record':'27本','distributor-questions':'10問',
'aio-aeo-llmo':'AIO/LLMO','fdm-cost':'費用/10社','fdm-companies':'8社','inquiry-response':'早く/返す','fdm-handover':'引き継ぐ','reform-followup':'リフォーム','construction-direct-orders':'直接/受注','staffing-application-response':'3日','video-production-orders':'動画','factory-inquiry':'町工場','ryokan-direct-booking':'直接/予約','vacant-house-consultation':'空き家','car-inspection-repeat':'車検','fdm-work-example':'FDM','abm-pmf':'PMF/ABM','btob-strategy':'1枚に','web-ad-types':'広告','sns-marketing':'SNS','first-3-months':'3か月','inhouse-marketing':'育てる','agency-not-working':'数字/5つ','hp-no-inquiry':'原因/7つ','ai-gyomu':'減らす','new-service':'5手順','before-hiring-marketer':'採用？/外注？','external-cmo':'CMO','cmo-vs-agency':'ちがい',
'growth-checklist':'集客/点検','fdm-guide':'FDM/資料','btob-strategy-sheet':'戦略','hp-checklist':'サイト/点検','marketing-3months':'3か月','ai-task-sheet':'書き出す','media-guide':'早見表','ai-search-guide':'AI/検索','japan-entry-guide':'日本/進出'}
# 地の色 0=黒 1=銀 2=白 3=こい銀
VAR={'influencer':0,'ai-search':1,'estimate-followup':2,'first-30-days':1,'where-to-ask':0,'five-questions':0,'first-month':2,'ai-reply':1,'handover':0,'japan-test':3,'distributor-questions':1}
IMG={'influencer':0,'ai-search':5,'estimate-followup':8,'first-30-days':2,'where-to-ask':9,'five-questions':1,'first-month':6,'ai-reply':10,'handover':7,'japan-test':11,'distributor-questions':3,'ryokan-direct-booking':3,'factory-inquiry':5,'car-inspection-repeat':0,'construction-direct-orders':8,'vacant-house-consultation':6,'staffing-application-response':11,'growth-checklist':2,'hp-checklist':1,'marketing-3months':9}
road=lambda n:f'<img src="img/road-{n}.webp" alt="" width="960" height="720" loading="lazy">'
def ec(i):
    n=sum(map(ord,i));return f'<span class="ec v{VAR.get(i,n%4)}" aria-hidden="true">{road(IMG.get(i,n%12))}<span class="et">〔{T[i]}〕</span></span>'
wid=lambda s:sum(1 if ord(c)>0x2e80 else .32 if c in " I1'.-" else .68 for c in s)
def fit(h):
    """訳したあとの言葉を、長さに合わせた大きさにする"""
    def cover(m):
        l=[x.strip() for x in html.unescape(m[1]).split('/')];w=max(map(wid,l))
        return f'<span class="et" style="--z:{min(27 if len(l)==1 else 16.5,84/w):.1f}">{" <br>".join(map(html.escape,l))}</span>'
    h=re.sub(r'<span class="et">〔?([^<]*?)〕?</span>',cover,h)
    h=re.sub(r'<h1 class="hl">(.*?)</h1>',lambda m:f'<h1 class="hl" style="--z:{min(11.6,92.8/wid(html.unescape(m[1]))):.2f}">{m[1]}</h1>',h)
    def word(m):
        t=html.unescape(m[1]);same=html.unescape(re.sub('<[^>]+>','',m[2])).strip()==t.strip()
        w=f'<div class="wd" aria-hidden="true" style="--z:{min(11,56/wid(t)):.2f}"><b>{m[1]}</b></div>'
        return w+f'<h1{" class=vh" if same else ""}>{m[2]}</h1>'
    return re.sub(r'<div class="wd">([^<]*)</div>\s*<h1>(.*?)</h1>',word,h,flags=re.S)
