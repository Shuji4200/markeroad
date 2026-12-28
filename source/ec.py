"""記事の表紙（アイキャッチ）と、下の階層の頭。表紙は「分野の札＋大きな言葉＋絵」。絵は il.py にある。
表紙の言葉は T に「行/行」で書く（2行まで。1行は2〜4文字がきれい）。訳は lang/*.txt の 〔 〕 の行。"""
import re,html
from il import USE
T={'ai-shikumi':'4週間/AI','ads-numbers':'5つの/数字','lead-leak':'漏れ/4段','fdm-fde':'FDM/FDE','fdm-jobs':'求人/3件','genba-cases':'4社','ads-2026':'2026/広告','target-cpa':'いくら/まで？','pmax-start':'P-MAX','customer-interview':'聞く/10問','case-study-making':'事例','after-exhibition':'名刺の/あと',
'where-to-ask':'どこに/頼む？','estimate-followup':'3回/連絡','first-30-days':'30日','first-month':'1か月','five-questions':'5問','ai-reply':'線引き','influencer':'3つ/決める','ai-search':'AIに/出る？','japan-test':'売れる？','handover':'残す','after-influencer':'投稿の/あと','search-record':'27本','distributor-questions':'10問',
'aio-aeo-llmo':'AIO/LLMO','fdm-cost':'費用/10社','fdm-companies':'8社','inquiry-response':'早く/返す','fdm-handover':'引き継ぐ','reform-followup':'リフォーム','construction-direct-orders':'直接/受注','staffing-application-response':'3日','video-production-orders':'動画','factory-inquiry':'町工場','ryokan-direct-booking':'直接/予約','vacant-house-consultation':'空き家','car-inspection-repeat':'車検','fdm-work-example':'FDM','abm-pmf':'PMF/ABM','btob-strategy':'1枚に','web-ad-types':'広告','sns-marketing':'SNS','first-3-months':'3か月','inhouse-marketing':'育てる','agency-not-working':'数字/5つ','hp-no-inquiry':'原因/7つ','ai-gyomu':'減らす','new-service':'5手順','before-hiring-marketer':'採用？/外注？','external-cmo':'CMO','cmo-vs-agency':'ちがい',
'growth-checklist':'集客/点検','fdm-guide':'FDM/資料','btob-strategy-sheet':'戦略','hp-checklist':'サイト/点検','marketing-3months':'3か月','ai-task-sheet':'書き出す','media-guide':'早見表','ai-search-guide':'AI/検索','japan-entry-guide':'日本/進出'}
# 表紙の型 0=赤いわく 1=赤 2=方眼 3=紺 4=桃色 5=上に色の帯。となり同じにならないように並べる
VAR={k:v for v,l in enumerate(("customer-interview ads-numbers japan-test estimate-followup search-record factory-inquiry fdm-cost hp-checklist cmo-vs-agency sns-marketing","ads-2026 five-questions fdm-fde case-study-making reform-followup growth-checklist aio-aeo-llmo first-3-months","fdm-jobs first-month influencer distributor-questions car-inspection-repeat fdm-companies btob-strategy-sheet hp-no-inquiry web-ad-types","target-cpa lead-leak where-to-ask after-exhibition ai-search ryokan-direct-booking marketing-3months external-cmo abm-pmf japan-entry-guide","genba-cases ai-shikumi ai-reply first-30-days after-influencer staffing-application-response media-guide inhouse-marketing agency-not-working","pmax-start handover construction-direct-orders fdm-guide vacant-house-consultation btob-strategy inquiry-response ai-gyomu")) for k in l.split()}
PL=lambda c='',st='':f'<svg class="pl{c}" viewBox="0 0 100 100" aria-hidden="true"{st}><path d="M22 12 88 50 22 88Z"/></svg>'
LAB={}  # 表紙の札。build.py が分野と種類を入れる
def ec(i,v=None):
    if v is None: v=VAR.get(i,sum(map(ord,i))%6)
    p,k,*s=LAB.get(i,('','資料'))
    return f'<span class="ec v{v}" aria-hidden="true"><span class="ew"><span class="el">{f"<b>{p}</b>" if p else ""}<i>{k}</i></span><span class="et">〔{T[i]}〕</span>{f'<span class="es">{s[0]}</span>' if s else ''}</span><img src="img/il-{USE[i]}.svg" alt="" width="224" height="182" loading=lazy></span>'
def pc(p,v): return f'<span class="ec v{v} pc" aria-hidden="true"><img src="img/il-{p}.svg" alt="" width="224" height="182" loading=lazy></span>'  # 言葉のない絵だけの枠
wid=lambda s:sum(1.04 if ord(c)>0x2e80 else .34 if c in " Iil1'.-" else .76 if c.isupper() else .66 for c in s)
# 下の階層の頭に出す英語（見出しは、そのすぐ下に各言語で出る）
EN={'記事を探す':'Articles','ひな形':'Templates','60秒診断':'Check','社長の話':'Interview','できること':'Service','資料':'Document','勉強会':'Events','運営と記事の約束':'About','相談と問い合わせ':'Contact','FDM':'FDM','広告運用':'Ads','BtoBマーケ':'BtoB','マーケティング':'Marketing','日本市場参入':'Japan'}
big=lambda e:f'<span class="en" aria-hidden="true" data-a="{e[0]}" data-b="{e[1:]}"></span>'
def fit(h):
    """訳したあとの表紙の言葉を、枠に合う大きさにする"""
    def cover(m):
        l=re.sub(r'(?<=[ぁ-ん])/|/(?=[ぁ-ん])','',html.unescape(m[1])).split('/');n=max(4.2,sum(map(wid,l))+.3*(len(l)-1))
        return f'<span class="et" style="--n:{n:.2f};--l:{max(len(l),1.35)}">'+''.join(f'<span>{html.escape(x.strip())}</span>' for x in l)+'</span>'
    return re.sub(r'<span class="et">〔?([^<]*?)〕?</span>',cover,h)
