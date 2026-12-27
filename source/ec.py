"""表紙絵。道路の標識をもとにした、文字と絵の組み合わせ。色は目的（路線）ごとに決まる。
絵を足すときは IC に、120×120 の線画を1つ書く。 class: a=路線の色 y=黄 w=白 n=線だけ"""
import re
r=lambda x,y,w,h,c='w',q=6:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" class="{c}"/>'
p=lambda d,c='n':f'<path d="{d}" class="{c}"/>'
o=lambda x,y,q,c='w':f'<circle cx="{x}" cy="{y}" r="{q}" class="{c}"/>'
man=lambda x,y,c='a':o(x,y,13)+p(f'M{x-22} {y+46}c0-38 44-38 44 0z',c)
IC=dict(
scale=p('M60 18v84M34 104h52M22 34h76')+p('M8 70l14-34 14 34z','y')+p('M84 70l14-34 14 34z','a')+o(60,18,7),
cal=r(14,24,92,80)+r(14,24,92,24,'a')+p('M36 14v20M84 14v20')+p('M32 64h12M54 64h12M76 64h12M32 84h12')+o(60,84,10,'y')+o(82,84,10,'a'),
sheet=r(24,10,72,100)+p('M40 34h40M40 52h40')+p('M36 74l8 8 14-16M36 74')+r(62,68,22,20,'y',4)+p('M40 98h40'),
chat=p('M12 22h70a8 8 0 0 1 8 8v34a8 8 0 0 1-8 8H42L24 88V72H12a6 6 0 0 1-6-6V28a6 6 0 0 1 6-6z','w')+p('M54 58h54a6 6 0 0 1 6 6v28a6 6 0 0 1-6 6h-8v14L84 98H54a6 6 0 0 1-6-6V64a6 6 0 0 1 6-6z','y')+p('M24 40h48M62 78h38'),
phone=r(34,8,52,104,'w',10)+r(42,24,36,40,'a',3)+p('M44 78h20M44 90h30')+p('M88 24c12 0 20 8 20 18s-10 18-20 30c-10-12-20-20-20-30s8-18 20-18z','y')+o(88,43,6),
search=r(8,16,86,70)+p('M8 34h86')+p('M22 50h30M22 64h20')+o(74,68,23,'y')+p('M91 85l20 20'),
ship=p('M10 76h100l-16 30H26z','a')+r(28,50,22,26,'y',2)+r(50,50,22,26,'w',2)+r(72,50,22,26,'a',2)+r(50,24,22,26,'y',2)+p('M4 112c10-8 18-8 28 0s18 8 28 0 18-8 28 0 18 8 28 0'),
hand=r(34,10,54,58)+p('M46 28h30M46 42h30')+p('M8 78h24l18 8h22c10 0 10 14 0 14H52M72 94l26-14c10-5 16 6 8 12l-34 20H8z','y'),
chart=r(10,12,100,92)+r(26,66,16,26,'y',2)+r(52,50,16,42,'a',2)+r(78,32,16,60,'y',2)+p('M24 46l28-14 18 6 24-20'),
box=p('M60 12l46 22v52l-46 24-46-24V34z','w')+p('M60 58l46-24v52l-46 24z','a')+p('M14 34l46 24 46-24')+p('M36 22l46 24v18l-10-6-8 14','y'),
robot=r(22,32,76,60,'w',16)+p('M60 32V14')+o(60,12,7,'y')+o(44,58,8,'a')+o(76,58,8,'a')+p('M44 78h32')+p('M12 52v22M108 52v22')+p('M42 92l-6 18h48l-6-18','y'),
yen=o(48,52,38,'y')+p('M34 32l14 22 14-22M48 54v24M34 58h28M34 68h28')+o(88,88,22,'a')+p('M80 88h16'),
building=r(18,30,42,78,'a',3)+r(60,12,42,96,'w',3)+p('M30 46h6M44 46h6M30 64h6M44 64h6M30 82h6M44 82h6M74 30h6M88 30h6M74 48h6M88 48h6M74 66h6M88 66h6')+r(74,84,16,24,'y',2),
house=p('M10 58L60 14l50 44','y')+p('M22 50v58h76V50L60 16z','w')+r(50,72,22,36,'a',2)+p('M6 60L60 12l54 48')+r(30,60,14,14,'y',2),
people=man(34,40,'y')+man(86,40,'a')+man(60,54,'w'),
person=o(60,34,20)+p('M22 108c0-58 76-58 76 0z','a')+p('M60 66l-8 12 8 26 8-26z','y'),
video=r(8,22,104,72,'w',10)+p('M48 42l30 16-30 18z','y')+p('M8 104h104')+o(44,104,7,'a'),
factory=p('M10 108V54l28 18V54l28 18V20h20l4 88z','a')+p('M66 72V20h20l6 88H10')+r(24,84,14,12,'y',2)+r(48,84,14,12,'y',2)+p('M96 24c8-10 16 2 10 8'),
inn=p('M6 46C30 40 40 30 60 12c20 18 30 28 54 34l-8 8H14z','a')+r(20,54,80,54,'w',2)+r(48,66,24,42,'y',2)+p('M60 66v42M30 68v24M88 68v24'),
car=p('M8 84V64l14-6 14-28h46l18 28 12 6v20z','a')+p('M40 38h16v20H30zM64 38h14l12 20H64z','w')+o(34,86,13,'y')+o(86,86,13,'y')+p('M4 104h112'),
sign=p('M60 14v98','n')+p('M60 18h34l14 13-14 13H60z','a')+p('M60 54H26L12 67l14 13h34z','y')+p('M44 112h32'),
megaphone=p('M14 46h26l50-28v76L40 68H14z','a')+p('M22 68l8 34h16l-8-34','y')+p('M102 40l12-8M104 56h14M102 72l12 8'),
grow=p('M60 100V44')+p('M60 62C36 62 24 48 22 28c24 0 38 12 38 34z','y')+p('M60 50c0-22 14-34 38-36 0 22-14 36-38 36z','a')+p('M30 88h60l-8 24H38z','w'),
monitor=r(8,16,104,70,'w',8)+p('M8 34h104')+p('M48 86l-6 20h36l-6-20')+r(22,46,34,28,'y',3)+p('M68 50h30M68 62h30M68 74h18'),
bulb=p('M60 10c-24 0-38 16-38 36 0 18 14 24 18 40h40c4-16 18-22 18-40 0-20-14-36-38-36z','y')+r(42,86,36,20,'a',5)+p('M60 82V58l-10-10M60 58l10-10'),
check=r(18,16,84,94)+r(40,8,40,18,'a',5)+p('M32 46l7 7 12-14M32 74l7 7 12-14')+p('M62 48h26M62 76h26')+p('M34 98h50'))
IC['doc']=IC['sheet']
svg=lambda k:f'<svg class="ei" viewBox="0 0 120 120" aria-hidden="true">{IC[k]}</svg>'
ROAD='<svg class="er" viewBox="0 0 160 90" preserveAspectRatio="none" aria-hidden="true"><path d="M70 100C90 62 118 88 132 60S150 20 176 14"/><path d="M70 100C90 62 118 88 132 60S150 20 176 14" class="d"/></svg>'
# id: (文字, 絵)  記事は content.py の th と ic を使う
T={'aio-aeo-llmo':('AIO・AEO・|LLMOって何？','robot'),'fdm-cost':('FDMの費用、|10社を比べる','yen'),'fdm-companies':('FDMの会社|8社を比べる','scale'),'inquiry-response':('問い合わせ返信を|早くする','chat'),'fdm-handover':('外注から|社内へ引き継ぐ','hand'),'reform-followup':('リフォームの集客は|見積もりのあと','house'),'construction-direct-orders':('建設会社の|直接受注','building'),'staffing-application-response':('応募から|3日間の動き方','people'),'video-production-orders':('動画制作会社の|受注','video'),'factory-inquiry':('町工場の|新しい取引先','factory'),'ryokan-direct-booking':('旅館・ホテルの|直接予約','inn'),'vacant-house-consultation':('空き家の|相談を増やす','house'),'car-inspection-repeat':('車検の|入庫を増やす','car'),'fdm-work-example':('FDMは|何をする人？','people'),'abm-pmf':('PMFとABM、|どちらから？','sign'),'btob-strategy':('BtoB戦略を|1枚にまとめる','sheet'),'web-ad-types':('Web広告の|種類と選び方','megaphone'),'sns-marketing':('SNSの|選び方','phone'),'first-3-months':('最初の3か月で|やること','cal'),'inhouse-marketing':('担当を育てる|6か月','grow'),'agency-not-working':('代理店に聞く|5つの数字','chart'),'hp-no-inquiry':('問い合わせが|来ない7つの原因','monitor'),'ai-gyomu':('AIで減らせる|業務','robot'),'new-service':('新サービスを|つくる5手順','bulb'),'before-hiring-marketer':('採用か、|外注か','sign'),'external-cmo':('外部CMOって|何？','person'),'cmo-vs-agency':('CMO、顧問、|代理店の違い','scale'),
'growth-checklist':('集客とAIの|チェックリスト','check'),'fdm-guide':('FDM|サービス資料','people'),'btob-strategy-sheet':('BtoB|戦略シート','sheet'),'hp-checklist':('ホームページ|チェックリスト','monitor'),'marketing-3months':('最初の3か月|ガイド','cal'),'ai-task-sheet':('AIで減らす業務|書き出しシート','robot'),'media-guide':('Web広告・SNS|早見表 2026','megaphone'),'ai-search-guide':('AI検索の|基本','search'),'japan-entry-guide':('日本進出|サービス資料','ship')}
VAR={'influencer':2,'estimate-followup':0,'first-30-days':2,'ai-search':1,'ai-reply':0,'where-to-ask':1,'first-month':1,'search-record':2,'handover':0,'five-questions':2,'japan-test':1}
def ec(i,g,k,th=None,ic=None,v=None):
    """i: 記事の名前 / g: 目的の番号（色） / k: 左上の札"""
    if th is None: th,ic=T[i]
    if v is None: v=VAR.get(i,sum(map(ord,i))%3)
    return f'<span class="ec v{v} l{g}" aria-hidden="true">{ROAD}{svg(ic)}<span class="ek">{k}</span><span class="et">{th.replace("|","<br>")}</span></span>'
wid=lambda s:sum(1 if ord(c)>0x2e80 else .6 if c.isupper() or c in 'MmWw' else .53 for c in s)
def fit(h):
    """文字の長さに合わせて大きさを決め、最後の行を目立たせる（訳したあとに呼ぶ）"""
    def f(m):
        l=m[1].split('<br>');n=min(9.4,55/max(max(map(wid,l)),1),36/len(l)/1.28)
        return f'<span class="et" style="font-size:{n:.2f}cqw">'+'<br>'.join(l[:-1]+[f'<b>{l[-1]}</b>'])+'</span>'
    h=re.sub(r'<span class="et">(.*?)</span>',f,h)
    return re.sub(r'<span class="h2l">(.*?)</span>',lambda m:'<br>'.join((x:=m[1].split('<br>'))[:-1]+[f'<b>{x[-1]}</b>']),h)
