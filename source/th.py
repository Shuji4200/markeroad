"""記事の表紙（サムネイル）。大きな題名は HTML の文字で、言葉ごとに訳が入る。絵は SVG。
python3 th.py で img/th-*.svg をつくり直す。1行が1枚。
  id|型|色|大きく見せる行|札|場面|中身|印|人
型 a うすい地に絵  b 濃い地に白い箱の言葉  c 方眼の地に帯  d 紙ふぶきの地に色の言葉
場面 L パソコンと人  P スマホと人  S 立つ人  O 物と人  B 建物と人  D 2人と物  W 発表の板と人
人 かみ（m p b l t o g h c）＋しぐさ（T 考える P 指をさす S 手で示す H 書類 C よろこぶ D 立つ A 電話）"""
import os,base64
from hito import *
C_=dict(blu=(NV,BL,OR,'#e2edfe','#c9dcfc'),tea=('#14444a',TE,OR,'#dcf1ee','#bfe3de'),red=('#3a1d2b',RD,YE,'#feeae6','#fbd3cb'),org=('#4a2c17','#ee7f22','#2b62e3','#fff1df','#ffdcb5'),
 grn=('#173f33','#2f9d68',OR,'#e3f5e8','#c4e8d0'),pur=('#2a2458','#6a55d8','#ffb02e','#edeafe','#d6cffb'),nvy=('#14284b','#31549c',YE,'#e8edf6','#cdd8ea'))
D_='''line-official|d|grn|0|はじめての人へ|P|chat|chat,heart,cal|lS
ai-tools|b|pur|1|結局どれがいい？|S||ai,chat,doc,find|mT
press-release|a|org|0|審査で止まらない|O|news|mega,news,team,check|oH
job-media|c|tea|1|どこに出せばいい？|O|sgn|user,find,mail|pT
lp-guide|a|blu|0|ひな形つき|L|lp|star,doc,yen,check,mail|oP
ad-budget|b|blu|1|いくら使えばいい？|O|coins|yen,chart,target|mT
japan-digital|a|red|1|海外の会社へ|B|fuji|globe,phone,find,cart|lS
japan-btob|c|nvy|1|海外の会社へ|D|hand|bldg,doc,cal|gD,pD
japan-ec|d|red|1|4つの売り場|P|shop|cart,bag,truck|tC
japan-expo|b|red|1|業種ごとに分かる|O|expo|cal,pin,flag|lS
sns-users|a|blu|1|数字で分かる|L|rows|heart,play,chat,star,user|oS
sns-map|c|pur|1|32サービス|O|net|heart,chat,play|pP
influencer-tiers|d|pur|0|人数で分ける|O|steps|heart,star,user|tC
hiring-japan|a|tea|1|海外の会社へ|D|id|user,doc,check|lD,gD
company-setup|b|nvy|1|順番と費用|B|co|doc,key,yen|gD
llc-kk|c|blu|0|どちらを選ぶ？|O|scale|bldg,yen,doc|mT
startup-visa|a|red|1|順番を確かめる|O|pass|globe,bldg,check|lH
japan-rules|c|org|1|売る前に読む|O|sheet|lock,box,check|oH
collaboration|d|tea|0|始める前に読む|D|puz|hand,doc,check|mD,lD
alliance|b|tea|0|4つの形|D|puz|hand,bldg,flag|gD,oD
business-ma|a|nvy|0|はじめての人へ|D|hand|bldg,yen,doc|gD,mD
sme-digital|c|org|1|中小企業の方へ|B|shop|phone,find,chat|cH
ads-checklist|a|blu|1|チェック表つき|O|sheet|check,mega,yen|oP
account-access|b|tea|1|パスワードは渡さない|O|lock|key,user,mail|mT
conversion-tag|c|blu|1|いまさら聞けない|L|form|target,chart,check|pP
ga4|a|org|0|はじめての人へ|L|bars|chart,user,clock,find|oS
search-console|b|grn|0|はじめての人へ|L|search|find,chart,check|mT
google-business|d|grn|0|お店の方へ|P|map|pin,star,shop|cS
glossary|d|blu|0|いまさら聞けない|O|book|q,bulb,find|tC
marketing-toha|a|red|0|いまさら聞けない|O|funnel|find,heart,cart,user|mT
digital-marketing|b|blu|1|いまさら聞けない|L|rows|phone,mail,find,chart|lS
online-marketing|d|blu|0|入口から受注まで|O|net|phone,mail,cart|pP
geo-llmo|b|pur|0|いまさら聞けない|P|chat|ai,find,chat|oT
tiktok-shop|d|red|0|はじめての人へ|P|video|cart,play,tag|tC
influencer-marketing|a|pur|0|いまさら聞けない|P|video|heart,star,mega|lP
google-ads|a|blu|0|いまさら聞けない|L|search|find,mega,yen,target|mP
meta-ads|a|blu|0|いまさら聞けない|L|rows|FB,mega,IG,db,cart|mT,oH
tiktok-ads|d|pur|0|いまさら聞けない|P|video|play,mega,heart|pP
x-ads|b|nvy|0|いまさら聞けない|P|chat|mega,chat,check|mT
google-ads-setup|c|blu|1|画面の順に分かる|L|form|check,mega,yen|oH
meta-ads-setup|c|pur|1|画面の順に分かる|L|form|FB,IG,check|lP
tiktok-ads-setup|c|red|1|画面の順に分かる|L|form|play,check,yen|tS
x-ads-setup|c|nvy|1|画面の順に分かる|L|form|chat,check,yen|pP
ai-shikumi|a|pur|0|社内で続く|O|gear|ai,team,cal,check|lP
ads-numbers|b|red|1|あわてる前に読む|L|down|down,yen,find|mT
lead-leak|c|red|1|どこで止まる？|O|funnel|mail,user,q|oT
fdm-fde|a|nvy|0|いまさら聞けない|D|puz|gear,team,ai|mD,lD
fdm-jobs|c|tea|1|求人を分析|O|lens|bag,doc,yen|oH
genba-cases|d|org|1|本当にあった話|B|fac|up,shop,chat|hC
ads-2026|b|blu|1|最新の情報|W|bars|news,mega,cal|lS
target-cpa|a|grn|1|計算の表つき|O|coins|target,yen,chart|mP
pmax-start|c|blu|0|はじめての人へ|O|gear|target,play,mail|pT
customer-interview|d|tea|1|質問10こつき|D|talk|chat,pen,heart|lD,gD
case-study-making|a|org|1|ひな形つき|O|sheet|star,pen,user|oP
after-exhibition|c|grn|1|当日に決める|O|cards|mail,clock,user|mT
where-to-ask|b|org|0|迷ったら読む|O|sgn|team,bldg,pen|pT
estimate-followup|d|blu|0|文のひな形つき|O|mail|clock,mail,q|oT
first-30-days|d|org|0|あわてなくて大丈夫|O|cal|flag,doc,check|lC
first-month|a|nvy|1|現場で見ること|O|lens|team,doc,chat|mH
five-questions|c|nvy|1|社長の方へ|O|sheet|q,mail,clock|gT
ai-reply|b|pur|1|始める前に読む|L|chat|ai,mail,user|lS
influencer|c|pur|1|頼む前に読む|P|video|heart,doc,yen|oT
ai-search|b|nvy|1|なぜ？|P|chat|ai,q,find|mT
japan-test|d|red|1|少ないお金で|B|fuji|box,target,yen|lP
handover|a|tea|1|引き継ぎの表つき|D|box|doc,key,check|mD,oD
after-influencer|c|org|1|次につなげる|O|steps|heart,chart,doc|tP
search-record|a|grn|1|実際の数字|L|bars|find,up,doc|pS
distributor-questions|c|red|1|契約の前に読む|O|cont|box,globe,q|gT
aio-aeo-llmo|b|pur|0|いまさら聞けない|O|robo|find,ai,q|oT
fdm-cost|c|org|1|2026年の調べ|O|coins|yen,doc,find|mT
fdm-companies|c|blu|1|2026年の調べ|B|co|find,team,check|lH
inquiry-response|d|red|1|返事は早いほどいい|O|mail|clock,mail,check|pC
fdm-handover|a|nvy|1|社内に残す|D|box|doc,team,key|pD,lD
reform-followup|c|grn|1|工務店の方へ|B|house|yen,mail,clock|hH
construction-direct-orders|b|org|1|建設会社の方へ|B|site|bldg,find,hand|hD
staffing-application-response|a|tea|1|人材会社の方へ|O|cal|user,phone,clock|lA
video-production-orders|d|pur|1|動画制作会社の方へ|L|video|play,mail,yen|tC
factory-inquiry|b|tea|1|製造業の方へ|B|fac|gear,mail,find|hP
ryokan-direct-booking|d|org|1|宿の方へ|B|inn|cal,phone,heart|lS
vacant-house-consultation|a|grn|1|不動産の方へ|B|house|key,chat,find|oP
car-inspection-repeat|c|blu|1|整備工場の方へ|O|car|cal,car,mail|cP
fdm-work-example|a|blu|1|1日の仕事が分かる|W|rows|team,chart,chat|mP
abm-pmf|c|pur|1|順番が大事|O|scale|target,heart,q|pT
btob-strategy|b|nvy|1|そのまま使える|W|lp|target,bldg,flag|lS
web-ad-types|a|blu|1|全部を比べる|L|rows|mega,play,find,yen|oP
sns-marketing|d|pur|1|自社に合うのは？|P|shop|heart,chat,play|tP
first-3-months|a|grn|1|順番に進める|O|steps|cal,flag,up|mP
inhouse-marketing|d|tea|1|社内で進める|W|bars|user,bulb,up|lS
agency-not-working|b|red|1|任せきりにしない|L|down|q,chart,yen|gT
hp-no-inquiry|b|blu|1|なぜ？|L|lp|q,find,mail|mT
ai-gyomu|a|pur|0|時間をつくる|O|robo|clock,doc,mail|lC
new-service|d|org|1|思いつきで終わらない|O|bulb|bulb,user,flag|pP
before-hiring-marketer|c|tea|1|決める前に読む|O|scale|user,bldg,yen|gT
external-cmo|a|nvy|0|いまさら聞けない|W|bars|team,flag,chart|gS
cmo-vs-agency|c|nvy|1|だれに頼む？|O|sgn|user,team,bldg|oT
growth-checklist|d|blu|1|無料で使える|O|sheet|check,ai,up|lC
fdm-guide|b|red|1|3分で分かる|O|cont|team,doc,chart|mH
btob-strategy-sheet|a|nvy|1|無料で使える|O|sheet|target,bldg,pen|pP
hp-checklist|c|tea|1|無料で使える|L|lp|check,find,mail|oP
marketing-3months|d|grn|1|無料で読める|O|cal|flag,up,check|tC
ai-task-sheet|b|pur|0|無料で使える|O|sheet|ai,clock,pen|lH
media-guide|a|org|1|無料で読める|L|rows|mega,heart,play,yen|mS
ai-search-guide|c|pur|0|無料で読める|P|chat|ai,find,bulb|lP
japan-entry-guide|a|red|1|海外の会社へ|B|fuji|globe,bldg,flag|gP'''
IT={l.split('|')[0]:l.split('|')[1:] for l in D_.split('\n')}
HR=dict(m=('m',H1),p=('p',H2),b=('b',H1),l=('l',H2),t=('t',H3),o=('bob',H1),g=('g',H1),h=('helm',H1),c=('cap',H1))
PS=dict(T=('think','f'),P=('point','w'),S=('side','s'),H=('hold','s'),C=('cheer','w'),D=('stand','s'),A=('call','s'))
def man(code,pal,j=0,legs=0,dark=0,lk=0):
    a=C_[pal];h,hc=HR[code[0]];p,m=PS[code[1]]
    c=(a[1],lt(a[1],.42),a[0])[j%3] if not dark else (lt(a[1],.45),W,a[2])[j%3]
    we='suit'
    if code[0]=='h': we='work'
    elif code[0]=='c': we='apron'
    elif code[0] in 'tl' and code[1] in 'CSP': we='knit';c=a[2] if not dark else lt(a[2],.1)
    if p=='think' and j%2: m='o'
    o=hito(p,h,hc,c,we,m,-lk if p=='point' and lk>=0 else lk,legs,tie=a[2])
    return f'<g transform="scale(-1 1)">{o}</g>' if p=='point' and lk>=0 else o
B64={}
def brand(k,x,y,r):
    """公式の画像をそのまま。Facebook と Instagram だけ（規約に同意ずみ）"""
    f={'FB':'lg-facebook.svg','IG':'lg-instagram.png'}[k];t='svg+xml' if f[-3:]=='svg' else 'png'
    if k not in B64: B64[k]=base64.b64encode(open(f'img/{f}','rb').read()).decode()
    return f'<image x="{x-r*.62}" y="{y-r*.62}" width="{r*1.24}" height="{r*1.24}" href="data:image/{t};base64,{B64[k]}"/>'
def node(k,x,y,r,f): return C(x,y+3,r+1,'#1b3f8a',' opacity=".13"')+C(x,y,r)+brand(k,x,y,r) if k in('FB','IG') else nd(k,x,y,r,f)
def obj(k,a,ic):
    """大きな物。だいたい 210×230、まん中が原点"""
    A,B,D=a[:3];lc=lambda w=LN:w
    if k=='news': return G(0,0,1,R(-98,-112,206,236,'#0d2a5e',8,' opacity=".13"'),R(-104,-120,206,236,W,8),R(-88,-104,174,26,A,3),R(-60,-95,118,8,W,4),R(-88,-66,84,70,lt(B,.6),4),G(-46,-31,1.25,I('mega',B)),J(R(10,-64+i*18,(76,64,72,50)[i],7,'#a9b6cd',3) for i in range(4)),J(R(-88,18+i*18,(174,160,174,120)[i],7,LN,3) for i in range(4)),R(-88,92,70,12,D,4),t=-6)
    if k=='sgn': return G(0,40,1.5,sgn(a,[(ic[0],B),(ic[1],D),(ic[2],A)]))
    if k=='coins': return coins(-70,104,5)+coins(-16,110,9)+coins(40,106,13)+G(-14,-50,1.9,R(-34,-46,68,92,A,8),R(-26,-37,52,20,'#d6ecd9',3),J(R(-26+i*18,-10+j*16,14,11,(D if (i,j)==(2,2) else W),3) for i in range(3) for j in range(3)),t=-8)
    if k=='expo': return P('M-120 116V-60H120V116Z',W)+J(P(f'M{-132+i*33}-104H{-99+i*33}V-60A16.5 14 0 0 1 {-132+i*33}-60Z',(B,W)[i%2]) for i in range(8))+R(-100,-28,200,46,lt(B,.75),5)+J(G(-62+i*62,-5,.9,I(x,(B,D,A)[i])) for i,x in enumerate(ic))+R(-112,44,224,72,A,4)+R(-60,70,120,12,W,6)
    if k=='net': return J(P(f'M0 0L{x} {y}',s=3,c=lt(B,.3),x=' stroke-dasharray="6 8"') for x,y in((-96,-78),(96,-86),(-108,46),(100,56),(0,118),(0,-122)))+G(0,0,1.9,C(0,0,28,B),I('team',W))+J(nd(q,x,y,30,f) for q,x,y,f in zip(('heart','play','chat','star','cart','phone'),(-96,96,-108,100,0,0),(-78,-86,46,56,112,-118),(D,A,B,D,A,B)))
    if k=='steps': return G(-112,112,1,steps(a,5,230,190))+P('M-110 40Q0 10 92-112',s=7,c=A)+P('M70-112L98-124L96-92Z',A)
    if k=='id': return G(0,0,1,R(-80,-64,160,200,'#0d2a5e',12,' opacity=".13"'),R(-86,-70,160,200,W,12),R(-86,-70,160,42,B,12),R(-86,-44,160,16,B,0),R(-28,-82,44,20,A,6),G(-6,26,1.9,I('user',lt(B,.25))),R(-56,78,100,10,'#8492ad',5),R(-44,98,76,8,LN,4))
    if k=='scale': return P('M0-104V96',s=11,c=A)+P('M-92-74L92-92',s=9,c=A)+C(0,-104,11,D)+R(-52,92,104,16,A,6)+P('M-92-74L-130 22H-54ZM92-92L54 4H130Z',s=3,c=A)+P('M-136 22H-48Q-54 56-92 56T-136 22Z',B)+P('M48 4H136Q130 38 92 38T48 4Z',D)+nd(ic[0],-92,0,27,B)+nd(ic[1],92,-18,27,D)
    if k=='pass': return G(-34,6,1,R(-66,-94,140,196,'#0d2a5e',10,' opacity=".13"'),R(-72,-100,140,196,B,10),C(-2,-22,36,'none',f' stroke="{D}" stroke-width="5"'),P('M-38-22H34M-2-58C-26-36-26-8-2 14C22-8 22-36-2-58',s=4,c=D),R(-36,38,68,9,D,4),R(-24,56,44,7,D,3),t=-8)+G(66,46,.62,sheet(a,4,ck=3),t=10)
    if k=='sheet': return G(0,0,1.36,sheet(a,5,ck=3),t=-5)+G(86,64,1.7,I('pen',A))
    if k=='lock': return P('M-46-20V-58A46 46 0 0 1 46-58V-20',s=20,c=A)+R(-82,-24,164,132,D if D!=YE else B,16)+C(0,32,17,W)+P('M0 32V66',s=13,c=W)
    if k=='book': return P('M0 92Q-50 66-124 78V-84Q-50-98 0-70Z',W)+P('M0 92Q50 66 124 78V-84Q50-98 0-70Z','#f1f5fc')+P('M0 92Q-50 66-124 78L-130 92Q-50 84 0 106Q50 84 130 92L124 78Q50 66 0 92Z',B)+J(P(f'M{-104} {-50+i*22}Q-60 {-58+i*22}-22 {-44+i*22}M22 {-44+i*22}Q60 {-58+i*22} 104 {-50+i*22}',s=6,c=(D if i==0 else LN)) for i in range(5))
    if k=='funnel': return J(C(x,y,9,f) for x,y,f in((-54,-126,D),(-18,-112,B),(22,-128,D),(56,-114,A)))+G(0,-6,1.35,funnel(a))+C(0,92,10,D)+C(0,118,10,D)
    if k=='gear': return G(-26,-14,4.6,I('gear',B))+G(70,62,2.9,I('gear',D),t=18)+G(-26,-14,1.5,C(0,0,25),I('ai' if 'ai' in ic else 'up',A))
    if k=='lens': return G(-28,-2,1.2,sheet(a,5,ck=-1))+G(30,26,.92,lens(a,58,G(-46,-34,1,R(0,0,66,10,B,5),R(0,22,90,10,D,5),R(0,44,52,10,LN,5))))
    if k=='cards': return J(G(x,y,1,R(-68,-38,142,84,'#0d2a5e',6,' opacity=".12"'),R(-72,-42,142,84,W,6),R(-72,-42,10,84,f,3),C(-34,-8,13,lt(f,.5)),R(-10,-20,62,9,'#8492ad',4),R(-10,-4,46,7,LN,3),R(-46,20,98,7,LN,3),t=t) for x,y,t,f in((-24,-70,-12,A),(26,-16,7,D),(-18,58,-5,B)))
    if k=='mail': return R(-102,-38,216,142,'#0d2a5e',8,' opacity=".13"')+P('M-108-44L0-120L108-44Z',dk(B,.16))+R(-78,-94,156,120,W,5)+J(R(-60,-74+i*20,(90,120,104)[i],8,('#8492ad',LN,LN)[i],4) for i in range(3))+P('M-108-44L0 34L108-44V98H-108Z',B)+P('M-108 98L-22 18M108 98L22 18',s=4,c=dk(B,.14))+C(96,-60,24,D)+P('M96-71V-58L104-52',s=5,c=W)
    if k=='cal': return G(0,4,1.42,cal(a,(5,6,7,11)))
    if k=='cont': return G(0,0,1.42,sheet(a,4,ck=-1),R(-44,46,34,22,lt(D,.5),3),C(36,58,13,'none',f' stroke="{RD}" stroke-width="4"'),t=4)+G(-82,66,1.8,I('pen',A),t=-70)
    if k=='car': return G(0,26,1,P('M-130 34V-10Q-130-26-112-30L-84-34L-54-76Q-48-84-38-84H42Q52-84 58-76L86-34L114-28Q130-24 130-8V34Q130 42 122 42H-122Q-130 42-130 34Z',B),P('M-66-34L-42-68H-4V-34ZM8-34V-68H38L62-34Z','#e6f1ff'),R(-130,2,22,13,YE,4),R(108,2,22,13,RD,4),P('M4-26V36',s=3,c=dk(B)),J(C(x,42,26,'#1e2b47')+C(x,42,11,'#c6d1e4') for x in(-74,74)))
    if k=='robo': return R(-70,-96,140,112,W,26)+R(-54,-76,108,66,A,18)+C(-22,-43,9,D)+C(22,-43,9,D)+P('M-12-24Q0-16 12-24',s=4,c=D)+P('M0-96V-118',s=7,c=A)+C(0,-124,10,D)+R(-84,-62,16,40,B,7)+R(68,-62,16,40,B,7)+R(-52,24,104,84,W,18)+G(0,64,1.1,I('ai',B))+P('M-52 46L-88 82M52 46L88 20',s=17,c=lt(B,.3))
    if k=='bulb': return J(P(f'M{104*math.cos(t):.0f} {-34+104*math.sin(t):.0f}L{126*math.cos(t):.0f} {-34+126*math.sin(t):.0f}',s=8,c=D) for t in [math.radians(180+i*36) for i in range(6)])+P('M-34 52C-34 22-74 0-74-38A74 72 0 0 1 74-38C74 0 34 22 34 52Z',YE)+P('M-18 50L-22-8L0 10L22-8L18 50',s=6,c='#c98b12')+R(-34,58,68,15,A,6)+R(-28,78,56,13,A,6)+P('M-50-46Q-44-82-12-90',s=9,c=W)
    if k=='talk': return P('M-112-96H34Q46-96 46-84V-20Q46-8 34-8H-56L-84 20V-8H-100Q-112-8-112-20V-84Q-112-96-100-96Z',B)+J(C(-66+i*34,-52,8) for i in range(3))+P('M-26 14H104Q116 14 116 26V80Q116 92 104 92H92V116L66 92H-26Q-38 92-38 80V26Q-38 14-26 14Z',W)+R(-16,34,106,9,D,4)+R(-16,54,78,9,LN,4)
    if k=='hand': return G(0,0,1,C(0,0,96,W),G(0,4,3.4,I('hand',B)))
    if k=='puz': return G(-4,0,1.15,puz(a))
    if k=='box': return G(0,0,4.1,I('box',D if D!=YE else B))
def scene(i):
    T,pal,e,tag,sc,k,ic,mn=IT[i];M5=C_[pal][4];a=C_[pal][:3];ic=ic.split(',');mn=mn.split(',');A,B,D=a[:3];dark=T=='b';ca=(W,lt(B,.72)) if dark else (B,D)
    nf=(B,D if D!=YE else A,A);seed=sum(map(ord,i))
    def arc(P_,r=25,hub=None):
        o=''
        if T=='c': P_=[(x,y+72 if y<140 else y) for x,y in P_];r=min(r,23)
        if hub: o+=J(P(f'M{hub[0]} {hub[1]}L{x} {y}',s=2.2,c=(W if dark else lt(B,.35)),x=' stroke-dasharray="4 6"') for x,y in P_)
        return o+J(node(q,x,y,r,nf[j%3]) for j,(q,(x,y)) in enumerate(zip(ic,P_)))
    if sc=='L':
        PP=[(520,92),(590,58),(662,92),(736,60),(762,128)][:max(3,len(ic))]
        if len(ic)==3: PP=[(528,84),(610,52),(690,84)]
        if len(ic)==4: PP=[(506,98),(576,58),(650,58),(722,98)]
        g_=arc(PP,26,(610,170))+G(588,404,1,laptop(k,a if not dark else (A,B,D),[x if x not in('FB','IG') else 'heart' for x in ic]+['doc','user'],254,168))
        if k=='rows' and 'FB' in ic: g_=arc(PP,26,(610,170))+G(588,404,1,laptop(k,a,['mega','user','db','cart'],254,168))
        if len(mn)>1: return g_+G(682,302,1.04,man(mn[0],pal,0,dark=dark))+G(762,326,.96,man(mn[1],pal,1,dark=dark))
        return g_+G(734,290,1.12,man(mn[0],pal,0,dark=dark))
    if sc=='P': return arc([(482,78),(484,372),(738,84)],27)+G(602,236 if T!='c' else 262,1.28 if T!='c' else 1.12,phone(k,a,ic+['bag','tag','star']),t=-7)+G(724,302,1.06,man(mn[0],pal,1 if T!='d' else 0,dark=dark))
    if sc=='S': return E(660,414,92,15,lt(B,.3),' opacity=".7"')+arc([(548,112),(524,232),(762,92),(770,214)],27)+G(660,132,.84,man(mn[0],pal,0,1,dark=dark))
    if sc=='O':
        c=T=='c';PP=[(486,84),(590,50),(700,64)] if mn[0][1]=='C' else [(500,86),(628,54),(752,82)]
        if c: PP=[(484,62),(606,54),(744,62)]
        return C(580,268 if not c else 300,142 if not c else 122,M5 if not dark else lt(B,.16))+arc(PP,24)+G(580,272 if not c else 302,1.02 if not c else .84,obj(k,a,ic))+G(726,296 if not c else 308,1.1 if not c else 1.02,man(mn[0],pal,0 if T!='d' else 1,dark=dark))
    if sc=='B': return arc([(490,96),(584,60),(680,66),(756,104)][:len(ic)] if k not in('co','site') else [(510,82),(606,54),(716,78)],25)+E(630,430,190,16,lt(B,.35),' opacity=".55"')+G({'fuji':604,'co':570,'site':600}.get(k,588),428,{'fuji':1.25,'co':1.5 if T!='c' else 1.2,'site':1.15}.get(k,1.28 if T!='c' else 1.14),bld(k,(NV,'#5b84d8',OR) if k=='fuji' else a if not dark else (A,lt(B,.35),D)))+G(728,300,1.06,man(mn[0],pal,0,dark=dark))
    if sc=='D': return arc([(530,80),(618,52),(706,80)],25)+C(618,232,98,M5 if not dark else lt(B,.16))+G(618,222,.8,obj(k,a,ic))+G(514,322,.98,man(mn[0],pal,0,dark=dark,lk=1))+G(726,322,.98,man(mn[1],pal,1,dark=dark,lk=-1))
    if sc=='W': return arc([(504,56),(606,42),(708,56)],23)+G(606,206,1.06,board(k,a,ic+['doc','star'],230,164))+G(724,296,1.1,man(mn[0],pal,0,dark=dark))
def cover(i):
    T,pal=IT[i][:2];a=C_[pal];A,B,D,L,M=a;N[0]=0;s=sum(map(ord,i))
    if T=='a': bg=f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{lt(L,.55)}"/><stop offset="1" stop-color="{M}"/></linearGradient>'+R(0,0,800,450,'url(#g)',0)+C(640,470,250,W,' opacity=".38"')+C(90,-40,170,W,' opacity=".5"')
    if T=='b': bg=f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{lt(B,.06)}"/><stop offset="1" stop-color="{dk(B,.28)}"/></linearGradient>'+R(0,0,800,450,'url(#g)',0)+(G(360,190,12,P('M-9-6C-9-20 11-18 9-6C8 2 0 2 0 9',s=6.5,c=A),C(0,19,4.2,A)).replace('<g ','<g opacity=".16" ',1) if s%2 else C(400,225,210,A,' opacity=".13"')+C(400,225,150,A,' opacity=".13"'))
    if T=='c': bg=R(0,0,800,450,M,0)+P('M0 0'+J(f'M{x} 0V450' for x in range(20,800,26))+J(f'M0 {y}H800' for y in range(20,450,26)),s=1.2,c=W)+R(26,62,760,372,mix(B,'#ffffff',.35),16)+R(22,56,760,370,lt(L,.72),14)
    if T=='d':
        q=[(RD,BL,YE,GR)[j%4] for j in range(26)]
        bg=R(0,0,800,450,'#fffaea',0)+C(640,250,230,L)+J((C(x,y,5,f) if j%3==0 else R(x,y,11,6,f,1,f' transform="rotate({j*47%180} {x} {y})"')) for j,f in enumerate(q) for x,y in [((j*137+s*7)%790,(j*53+s*3)%120 if j%2 else 330+(j*41+s)%115)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450">{bg}{scene(i)}</svg>'
if __name__=='__main__':
    import sys
    n=0
    for i in (sys.argv[1:] or IT): s=cover(i);n+=len(s);open(f'img/th-{i}.svg','w').write(s)
    print('th',len(sys.argv[1:] or IT),n//1024,'KB')
