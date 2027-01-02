"""英語版だけに足す内容。海外の人が「digital marketing in Japan」「b2b sales strategies Japan」で探しているため（2027-01-02）。
PLUS=記事ごとの題名、説明、足す節、よくある質問。BOX=入口のページに置く案内。金額は、同じサイトの記事で確かめたものだけを使う。"""
import re,json
D_='2 January 2027'
LP='<a href="https://webtan.impress.co.jp/n/2024/07/05/47298">Study of landing page costs (Web Tantosha Forum, in Japanese)</a>'
LT='<a href="https://imitsu.jp/cost/hp-design/article/landing">Typical landing page costs (Aimitsu, June 2026, in Japanese)</a>'
AG='<a href="https://whitedish.co.jp/web-ads-cost/">Prices and minimums by ad type (WHITE DISH, December 2026, in Japanese)</a>'
LI='<a href="https://www.lycbiz.com/jp/service/line-official-account/plan/">Plans and prices (LY Corporation, in Japanese)</a>'
PR='<a href="https://tayori.com/q/prtimes-faq/detail/295440/">Plans and prices (PR TIMES, in Japanese)</a>'
EX='<a href="https://imitsu.jp/cost/event-planning/article/exhibition">Guide to trade show costs (Aimitsu, in Japanese)</a>'
def tb(h,*r): return '<table class="stack"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}' + '</td>' for x in y)+'</tr>' for y in r)+'</tbody></table>'
def ask(h,p): return f'<section class="ask co7"><div><h3>{h}</h3><p>{p}</p></div><a class="btn go" href="@en-contact">Get a free online consultation</a></section>'
PLUS={
'en-japan-digital':dict(
 title='Digital marketing in Japan (2027): channels, costs and your first 90 days',
 desc='What digital marketing in Japan costs, which channels people use, and what to do in the first 90 days. With a sample budget in yen, search and social media shares, and a plan you can copy.',
 before='Decide whether to continue after 90 days',sid='japan-digital-cost-en',h='What it costs to start digital marketing in Japan',
 body='<p>You do not need a large budget to test the market. The biggest first cost is usually the Japanese page, not the ads.</p>'
 +tb(['What you pay for','Typical cost in Japan','How to keep it small'],
  ['A Japanese landing page','Middle price ¥400,000. From ¥10,000 to ¥100,000 with a template','Write the text yourself and ask only for the design'],
  ['Google Ads','No minimum. You set a daily budget','Use 10 search words, not 100'],
  ['Running the ads for you','About 20% of ad spend, often at least ¥50,000 to ¥100,000 a month','Under ¥200,000 a month, run them yourself and ask for advice'],
  ['LINE Official Account','Free for 200 messages a month, then ¥5,000 or ¥15,000 a month','Start it after you have buyers to stay in touch with'],
  ['A press release on PR TIMES','¥30,000 each','Send one only when you have real news'])
 +f'<p class="nt">LINE and press release prices are before tax. Based on: {LP}, {LT}, {AG}, {LI}, {PR}</p>'
 +'<p>Here is a sample budget for 90 days, with search ads at ¥3,000 a day for 60 days.</p>'
 +tb(['','You do most of it','You ask for help'],
  ['Japanese page','¥100,000','¥400,000'],['Search ads, 60 days','¥180,000','¥180,000'],['Help with ads, 2 months','¥0','¥100,000 to ¥200,000'],['Total','<b>¥280,000</b>','<b>¥680,000 to ¥780,000</b>'])
 +'<p class="nt">This is an example to show the sum. It is not a quote from us or from any company, and it does not include translation.</p>'
 +'<p>To set your own number, see <a href="@en-ad-budget">how to set an ad budget from what you can spend per enquiry</a>.</p>'
 +ask('Not sure which channel to test first?','Tell us your product and who you want to reach. In a free online call, we choose the first step with you.'),
 faq=[('How much does digital marketing in Japan cost?','A 90-day test can start from about ¥280,000 if you write the page and run the ads yourself, or about ¥680,000 to ¥780,000 with help. This is a sample with a ¥180,000 ad budget. The Japanese page is usually the largest first cost.'),
  ('Which digital channels work best in Japan?','It depends on who you sell to. For people who are already looking, start with search on Google and Bing. To become known, use YouTube or Instagram. LINE is used by 92.9% of people, but it is better for staying in touch than for finding new customers.')]),
'en-japan-btob':dict(
 title='B2B sales strategies for Japan: 5 ways in, costs and the road to a contract',
 desc='Five B2B sales strategies for Japan compared by cost and fit, then six stages from first contact to contract. With what "ringi" approvers look at and a one-page template for internal approval.',
 before='Where to find the first companies to meet',sid='japan-btob-ways-en',h='Five B2B sales strategies for Japan, compared',
 body='<p>Choose one way to meet companies, and one document that helps them decide. Doing all five at once makes it hard to see what worked.</p>'
 +tb(['Strategy','Typical cost in Japan','Choose it when','First step'],
  ['Search ads and a Japanese page','Page: middle price ¥400,000. Ads: you set the budget','Buyers already have words for their problem','List 10 words they would search'],
  ['Trade shows','¥600,000 to ¥900,000 for the smallest space and its building work. Travel and staff are extra','People need to see or touch it','Visit once before you exhibit'],
  ['Online seminars','Mostly your own time','It takes explaining to see the value','Pick one problem, not your product, as the theme'],
  ['A Japanese sales partner','A share of sales, agreed in writing','You cannot answer in Japanese every day','Ask how many similar products they sell'],
  ['Press releases','¥30,000 each on PR TIMES, before tax','You have news such as a first customer in Japan','Write what is new and when it starts'])
 +f'<p class="nt">When to choose each one is our own view. Based on: {LP}, {EX}, {PR}</p>'
 +'<ol class="st"><li><b>You have no customers in Japan yet</b><p>Start with a trade show visit or a partner, and bring one case study from home in Japanese.</p></li><li><b>You get some enquiries from Japan</b><p>Fix the Japanese page and show a price range first. More ads come later.</p></li><li><b>Talks stop at "we will consider it"</b><p>Do not look for more leads yet. Give your contact one page for internal approval.</p></li></ol>'
 +ask('Want to know which way fits your product?','Tell us what you sell and where talks stop today. In a free online call, we choose the first step with you.'),
 faq=[('What is the best B2B sales strategy for Japan?','There is no single best one. If buyers already search for the problem, start with a Japanese page and search ads. If they need to see the product, use a trade show. If you cannot reply in Japanese every day, look for a sales partner.'),
  ('How much should we budget to start B2B sales in Japan?','A trade show costs about ¥600,000 to ¥900,000 for the smallest space and its building work, before travel and staff. A Japanese landing page has a middle price of ¥400,000, and you set the ad budget yourself.')]),
'en-digital-marketing':dict(
 title='What is digital marketing? Seven methods and where to start, with notes for Japan',
 desc='Seven digital marketing methods compared, the order a small company should start in, and what changes if you are selling in Japan from abroad.',
 before='Use AI first for drafts and sorting',sid='digital-marketing-japan-en',h='If you are selling in Japan from abroad',
 body='<p>The order is the same: be ready, get found, then try one ad. Four things change in Japan.</p>'
 +tb(['','What is different in Japan','What to do'],
  ['Search','Google has about 67%, but Bing has about 25%','Check that you appear on both'],
  ['Social media','LINE is used by 92.9% of people and YouTube by 81.5%','Use YouTube to be known, LINE to stay in touch'],
  ['Website','Buyers look for a price and who runs the company','Put product, price and company details in Japanese'],
  ['Selling to companies','Approval often goes round on a document called "ringi"','Give your contact one page to pass around'])
 +'<p class="nt">Based on: <a href="https://gs.statcounter.com/search-engine-market-share/all/japan/">Search engine market share in Japan (StatCounter)</a>, <a href="https://www.soumu.go.jp/menu_news/s-news/01iicp01_02000130.html">FY2025 survey on media use (Ministry of Internal Affairs and Communications, in Japanese)</a></p>'
 +'<p>For costs and a 90-day plan, read <a href="@en-japan-digital">digital marketing in Japan</a>. If you sell to companies, read <a href="@en-japan-btob">B2B sales strategies for Japan</a>.</p>'
 +ask('Planning to sell in Japan?','Tell us your product and who you want to reach. In a free online call, we choose the first step with you.'),
 faq=[('Does digital marketing work the same way in Japan?','The basic order is the same, but the channels and the page change. About one search in four is on Bing, LINE is used by 92.9% of people, and buyers expect a price and company details in Japanese.')])}
def box(h,p,*l): return f'<div class="band" style="padding-top:0"><div class="in"><section class="ask co7"><div><h2>{h}</h2><p>{p}</p><p>'+'<br>'.join(f'<a href="@{i}" style="color:inherit;font-weight:700;text-decoration:underline">{t}</a>' for i,t in l)+'</p></div><a class="btn go" href="@en-contact">Get a free online consultation</a></section></div></div>'
BOX={'en-marketing':box('Selling in Japan from abroad?','Start with these two. They cover the channels, the costs and the first 90 days.',('en-japan-digital','Digital marketing in Japan: channels, costs and your first 90 days'),('en-japan-btob','B2B sales strategies for Japan: 5 ways in and the road to a contract')),
'en-btob':box('Selling to companies in Japan?','See which way in fits your product, and what a Japanese company needs before it can say yes.',('en-japan-btob','B2B sales strategies for Japan: 5 ways in and the road to a contract'),('en-japan-expo','Japan trade shows 2027: dates by industry and what a booth costs'))}
def put(P,LD,stack):
    def one(s,a,b,n=1):
        assert s.count(a)>=1,('見つからない',a[:80]);return s.replace(a,b) if n==0 else s.replace(a,b,n)
    for i,x in PLUS.items():
        t,d,h,n,l=P[i]
        m=re.search(rf'<h2 id="([\w-]+)">{re.escape(x["before"])}</h2>',h);assert m,(i,x['before'])
        h=one(h,m[0],f'<h2 id="{x["sid"]}">{x["h"]}</h2>'+stack(x['body'])+m[0])
        a=f'<a href="#{m[1]}" data-go="{m[1]}">';h=one(h,a,f'<a href="#{x["sid"]}" data-go="{x["sid"]}">{x["h"]}</a>'+a,0)  # 目次は2か所
        f=''.join(f'<details><summary>{q}</summary><p>{w}</p></details>' for q,w in x['faq']);h=one(h,'<div class="fq">','<div class="fq">'+f)
        ex={}
        for u,w in re.findall(r'<a href="(https?://[^"]+)">(.*?)</a>',x['body']):
            if f'<li><a href="{u}"' not in h: ex[u]=w
        e=''.join(f'<li><a href="{u}">{w}</a> ({u.split("/")[2]})</li>' for u,w in ex.items())
        k=h.index('<div class="src">');k=h.rindex('</ul>',k,h.index('</div>',k));h=h[:k]+e+h[k:]
        if i=='en-digital-marketing': h=one(h,'Updated 29 December 2026','Updated '+D_);h=h.replace('Sources (checked 29 December 2026)','Sources (checked '+D_+')')
        LD[i][0]=dict(LD[i][0],dateModified='2027-01-02');LD[i][1]=dict(LD[i][1],mainEntity=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":w}} for q,w in x['faq']]+LD[i][1]['mainEntity'])
        P[i]=(x['title'],x['desc'],h,n,l)
    for i,b in BOX.items():
        t,d,h,n,l=P[i];m=re.search(r'</div></div></div></div>',h);P[i]=(t,d,h[:m.end()]+b+h[m.end():],n,l)
    for i in [k for k in P if k.startswith('en-')]:  # リンクの前の空白が抜けている英文を直す
        t,d,h,n,l=P[i];P[i]=(t,d,re.sub(r'([a-z,])<a href=',r'\1 <a href=',h),n,l)
