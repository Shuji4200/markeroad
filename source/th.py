"""記事の表紙（サムネイル）。題名は HTML の文字で、言葉ごとに訳が入る。絵は Tech Pic（https://tech-pic.com/）のイラスト。
python3 th.py で img/th-*.webp をつくり直す。1行が1枚。  id|型|色|大きく見せる行|札|絵
  型 a うすい地  b 濃い地に白い箱の言葉  c 方眼の地に帯  d クリームの地に色の言葉
  絵 Tech Pic の番号。+ は重ねる（左が後ろの物、右が前の人）。- は左右を逆にする
きまり: Tech Pic を無料で使えるのは、1つのサイトで20点まで（2027-01-02 に https://tech-pic.com/about で確認）。下の TP の20点から選び、21点目は足さない。
もとの画像は配らない決まりなので、公開の場所（GitHub）に置かない。置き場所は環境変数 TP か /mnt/project-files/media-site/materials/tech-pic 。"""
import os,base64,io,random
TP=[1,4,15,39,42,436,437,439,441,447,453,457,474,553,431,466,273,462,139,131]
PEOPLE={15,437,439,441,453,553,436}
DIR=os.environ.get('TP','/mnt/project-files/media-site/materials/tech-pic')
NV='#14284b';YE='#ffc93c'
# 色: 文字の濃い色, 主役の色, 目立つ色, うすい地, 中くらいの地
C_=dict(blu=(NV,'#1f5fc4','#e8590c','#e6effb','#cfdff5'),tea=('#12393d','#14807a','#e8590c','#dff0ee','#c3e1dd'),red=('#33202a','#d63a2b',YE,'#fbe9e5','#f5d3cb'),org=('#3d2716','#d9660a','#1f5fc4','#fdeedd','#f9d9b8'),
 grn=('#17382a','#26865a','#e8590c','#e3f2e8','#c7e3d2'),pur=('#15323f','#0b6f88','#e8590c','#e1f0f4','#c2e0e8'),nvy=(NV,'#2b4a86',YE,'#e9edf5','#d0d9ea'))
D_='''line-official|d|grn|0|はじめての人へ|273+439
ai-tools|b|pur|1|結局どれがいい？|457
press-release|a|org|0|審査で止まらない|39
job-media|c|tea|1|どこに出せばいい？|437
lp-guide|a|blu|0|ひな形つき|462+439
ad-budget|b|blu|1|いくら使えばいい？|431+437
japan-digital|a|red|1|海外の会社へ|466
japan-btob|c|nvy|1|海外の会社へ|436
japan-ec|d|red|1|4つの売り場|139+553
japan-expo|b|red|1|業種ごとに分かる|42
sns-users|a|blu|1|数字で分かる|273+-15
sns-map|c|pur|1|32サービス|42
influencer-tiers|d|pur|0|人数で分ける|273+553
hiring-japan|a|tea|1|海外の会社へ|447
company-setup|b|nvy|1|順番と費用|139+436
llc-kk|c|blu|0|どちらを選ぶ？|453
startup-visa|a|red|1|順番を確かめる|466+439
japan-rules|c|org|1|売る前に読む|466+439
collaboration|d|tea|0|始める前に読む|436
alliance|b|tea|0|4つの形|42
business-ma|a|nvy|0|はじめての人へ|-436
sme-digital|c|org|1|中小企業の方へ|139+15
ads-checklist|a|blu|1|チェック表つき|462+439
account-access|b|tea|1|パスワードは渡さない|462+453
conversion-tag|c|blu|1|いまさら聞けない|4
ga4|a|org|0|はじめての人へ|-4
search-console|b|grn|0|はじめての人へ|462+15
google-business|d|grn|0|お店の方へ|139+439
glossary|d|blu|0|いまさら聞けない|15
marketing-toha|a|red|0|いまさら聞けない|1
digital-marketing|b|blu|1|いまさら聞けない|4
online-marketing|d|blu|0|入口から受注まで|39
geo-llmo|b|pur|0|いまさら聞けない|457
tiktok-shop|d|red|0|はじめての人へ|139+553
influencer-marketing|a|pur|0|いまさら聞けない|273+553
google-ads|a|blu|0|いまさら聞けない|462+-15
meta-ads|a|blu|0|いまさら聞けない|4
tiktok-ads|d|pur|0|いまさら聞けない|462+553
x-ads|b|nvy|0|いまさら聞けない|273+437
google-ads-setup|c|blu|1|画面の順に分かる|4
meta-ads-setup|c|pur|1|画面の順に分かる|462+439
tiktok-ads-setup|c|red|1|画面の順に分かる|-4
x-ads-setup|c|nvy|1|画面の順に分かる|462+15
ai-shikumi|a|pur|0|社内で続く|42
ads-numbers|b|red|1|あわてる前に読む|474
lead-leak|c|red|1|どこで止まる？|453
fdm-fde|a|nvy|0|いまさら聞けない|447
fdm-jobs|c|tea|1|求人を分析|439
genba-cases|d|org|1|本当にあった話|139+441
ads-2026|b|blu|1|最新の情報|39
target-cpa|a|grn|1|計算の表つき|431+453
pmax-start|c|blu|0|はじめての人へ|462+437
customer-interview|d|tea|1|質問10こつき|447
case-study-making|a|org|1|ひな形つき|436
after-exhibition|c|grn|1|当日に決める|1
where-to-ask|b|org|0|迷ったら読む|453
estimate-followup|d|blu|0|文のひな形つき|273+453
first-30-days|d|org|0|あわてなくて大丈夫|474
first-month|a|nvy|1|現場で見ること|1
five-questions|c|nvy|1|社長の方へ|437
ai-reply|b|pur|1|始める前に読む|273+453
influencer|c|pur|1|頼む前に読む|447
ai-search|b|nvy|1|なぜ？|273+437
japan-test|d|red|1|少ないお金で|466
handover|a|tea|1|引き継ぎの表つき|436
after-influencer|c|org|1|次につなげる|462+553
search-record|a|grn|1|実際の数字|462+15
distributor-questions|c|red|1|契約の前に読む|466+453
aio-aeo-llmo|b|pur|0|いまさら聞けない|457
fdm-cost|c|org|1|2026年の調べ|431+439
fdm-companies|c|blu|1|2026年の調べ|139+439
inquiry-response|d|red|1|返事は早いほどいい|273+439
fdm-handover|a|nvy|1|社内に残す|42
reform-followup|c|grn|1|工務店の方へ|131+441
construction-direct-orders|b|org|1|建設会社の方へ|441
staffing-application-response|a|tea|1|人材会社の方へ|447
video-production-orders|d|pur|1|動画制作会社の方へ|4
factory-inquiry|b|tea|1|製造業の方へ|441
ryokan-direct-booking|d|org|1|宿の方へ|131+439
vacant-house-consultation|a|grn|1|不動産の方へ|131+15
car-inspection-repeat|c|blu|1|整備工場の方へ|273+441
fdm-work-example|a|blu|1|1日の仕事が分かる|-4
abm-pmf|c|pur|1|順番が大事|1
btob-strategy|b|nvy|1|そのまま使える|1
web-ad-types|a|blu|1|全部を比べる|462+439
sns-marketing|d|pur|1|自社に合うのは？|273+15
first-3-months|a|grn|1|順番に進める|39
inhouse-marketing|d|tea|1|社内で進める|42
agency-not-working|b|red|1|任せきりにしない|474
hp-no-inquiry|b|blu|1|なぜ？|474
ai-gyomu|a|pur|0|時間をつくる|457
new-service|d|org|1|思いつきで終わらない|15
before-hiring-marketer|c|tea|1|決める前に読む|453
external-cmo|a|nvy|0|いまさら聞けない|39
cmo-vs-agency|c|nvy|1|だれに頼む？|437
growth-checklist|d|blu|1|無料で使える|462+553
fdm-guide|b|red|1|3分で分かる|447
btob-strategy-sheet|a|nvy|1|無料で使える|1
hp-checklist|c|tea|1|無料で使える|462+439
marketing-3months|d|grn|1|無料で読める|553
ai-task-sheet|b|pur|0|無料で使える|457
media-guide|a|org|1|無料で読める|462+15
ai-search-guide|c|pur|0|無料で読める|273+439
japan-entry-guide|a|red|1|海外の会社へ|466+436'''
IT={l.split('|')[0]:l.split('|')[1:] for l in D_.split('\n')}
U={}
def pic(k,solo=0):
    """まわりの余白を切った画像と、横÷縦。solo は頭の上の線のもやもやを消して人だけにする"""
    k=abs(k);assert k in TP;f=f'{DIR}/{k}.png'
    if solo and k in(437,453): k+=1000
    if k not in U:
        from PIL import Image
        m=Image.open(f).convert('RGBA')
        if k>1000:
            from PIL import ImageDraw,ImageChops,ImageFilter
            z=m.getchannel('A').point(lambda v:255 if v>40 else 0);x0,y0,x1,y1=z.getbbox();x=next(x for x in range(x1-1,x0,-1) if z.getpixel((x,(y0+y1)//2)))
            ImageDraw.floodfill(z,(x-3,(y0+y1)//2),128);z=z.point(lambda v:255 if v==128 else 0).filter(ImageFilter.MaxFilter(5));m.putalpha(ImageChops.multiply(m.getchannel('A'),z))
        m=m.crop(m.getbbox());b=io.BytesIO();m.save(b,'PNG');U[k]=('data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),m.size[0]/m.size[1])
    return U[k]
def im(k,cx,top,h,solo=0):
    u,r=pic(k,solo);w=h*r
    return f'<img src="{u}" style="left:{cx-w/2:.0f}px;top:{top:.0f}px;width:{w:.0f}px;height:{h:.0f}px{";transform:scaleX(-1)" if k<0 else ""}">'
def fitin(k,cx,bot,W,H):
    r=pic(k)[1];h=min(H,W/r);return im(k,cx,bot-h,h)
def scene(i):
    t,p,_,_,q=IT[i];q=[int(x) for x in q.split('+')];c=t=='c';bot=424 if not c else 412
    if len(q)==2:
        a,b=q;phone=a in(273,462)
        y=0 if not c else 50
        if abs(b)==436: return (im(a,536,70,215) if a!=466 else im(a,590,70+y,170))+im(b,688 if a!=466 else 650,(92 if a!=466 else 170)+y,520)
        if phone: back=im(a,566,60 if not c else 112,352 if not c else 300)
        elif a==431: back=fitin(a,562,bot-14,200,230)
        else: back=fitin(a,592,(330 if a!=466 else 300)+y*.9,262,262 if not c else 210)
        if b==553: return back+im(b,706,62 if not c else 118,372 if not c else 310)
        return back+im(b,716,74 if not c else 122,560 if phone or a==431 else 540,a!=431)
    k=q[0]
    if abs(k)==436: return im(k,632,60 if not c else 116,560)
    if k==553: return im(k,640,40 if not c else 108,390 if not c else 320)
    if abs(k) in PEOPLE: return im(k,640,54 if not c else 114,600 if not c else 540)
    if k==466: return im(k,628,(118 if not c else 166),186)
    return fitin(k,628,bot-10 if not c else bot-6,334,360 if not c else 300)
def cover(i):
    t,p=IT[i][:2];A,B,D,L,M=C_[p]
    if t=='a': bg=f'<div style="inset:0;background:{L}"></div><div style="left:446px;top:0;width:354px;height:450px;background:{M}"></div>'
    if t=='b': bg=f'<div style="inset:0;background:{B}"></div><div style="left:450px;top:34px;width:400px;height:400px;border-radius:50%;background:{L}"></div>'
    if t=='c': bg=f'<div style="inset:0;background:{M} linear-gradient(#fff 1px,transparent 1px) 0 0/25px 25px"></div><div style="inset:0;background:linear-gradient(90deg,#fff 1px,transparent 1px) 0 0/25px 25px"></div><div style="left:22px;top:28px;width:756px;height:398px;background:#fff"></div>'
    if t=='d': bg=f'<div style="inset:0;background:#fff8e1"></div><div style="left:470px;top:-60px;width:420px;height:580px;background:{YE};transform:skewX(-9deg)"></div>'
    clip='position:absolute;inset:0;overflow:hidden' if t!='c' else 'position:absolute;left:0;top:0;width:778px;height:426px;overflow:hidden'
    return f'<div class="v">{bg}<div style="{clip}">{scene(i)}</div></div>'
if __name__=='__main__':
    import sys,subprocess
    from PIL import Image
    ids=sys.argv[1:] or list(IT);os.makedirs('_th',exist_ok=True)
    open('_th/p.html','w').write('<meta charset=utf-8><style>body{margin:0}.v{width:800px;height:450px;position:relative;overflow:hidden}.v div,.v img{position:absolute}</style>'+''.join(cover(i) for i in ids))
    js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:800,height:450},deviceScaleFactor:1.5});await p.goto('file://'+process.cwd()+'/_th/p.html');await p.waitForTimeout(500);const e=await p.$$('.v');const n=process.argv.slice(1);for(let i=0;i<e.length;i++)await e[i].screenshot({path:'_th/'+n[i]+'.png'});await b.close()})()"
    subprocess.run(['node','-e',js]+ids,check=True);s=0
    for i in ids: Image.open(f'_th/{i}.png').convert('RGB').save(f'img/th-{i}.webp',quality=84,method=6);s+=os.path.getsize(f'img/th-{i}.webp')
    print('th',len(ids),s//1024,'KB')
