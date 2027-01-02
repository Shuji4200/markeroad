"""記事の表紙（アイキャッチ）と、下の階層の頭。表紙は pop.py のアメリカンポップの絵だけ（題名と分野は、すぐ下にそれぞれの言葉で出る）。
表紙の題名は T に「行/行」で書く（2行。1行は11文字までがきれい）。訳は lang/*.txt の 〔 〕 の行。"""
import re,html
import th as TH
T={'line-official':'LINE公式アカウント/料金と作り方',
'ai-tools':'ChatGPT、Claude、/Geminiの選び方',
'press-release':'プレスリリース/書き方と料金',
'job-media':'求人媒体の/選び方',
'lp-guide':'LPの作り方/8つの部品',
'ad-budget':'広告費の相場と/予算の決め方',
'japan-digital':'日本の/デジタルマーケティング',
'japan-btob':'日本の/BtoB営業の進め方',
'japan-ec':'日本の/ネット通販の比較2027',
'japan-expo':'日本の/展示会2027',
'sns-users':'SNSの/媒体別ユーザー',
'sns-map':'SNS/カオスマップ2027',
'influencer-tiers':'インフルエンサー/5つの呼び名',
'hiring-japan':'日本で/人を採る方法',
'company-setup':'日本での/会社設立の方法',
'llc-kk':'合同会社とは？/株式会社とのちがい',
'startup-visa':'日本で起業するときの/在留資格',
'japan-rules':'日本で売る前に/確かめる規制',
'collaboration':'協業とは？/始める前に決めること',
'alliance':'アライアンスとは？/4つの形の選び方',
'business-ma':'事業のM&Aとは？/買う、売るの順番',
'sme-digital':'お金をかける前に/直す3つのこと',
'ads-checklist':'広告を始める前の/準備リスト',
'account-access':'広告アカウントの/権限の渡し方',
'conversion-tag':'計測タグと/コンバージョンとは？',
'ga4':'GA4とは？/はじめての設定',
'search-console':'Search Consoleとは？/登録の方法',
'google-business':'Googleビジネス/プロフィールとは？',
'glossary':'はじめての用語集/30の言葉',
'marketing-toha':'マーケティングとは？/最初に知ること',
'digital-marketing':'デジタルマーケティング/何から始める？',
'online-marketing':'オンラインマーケティング/どうつなげる？',
'geo-llmo':'AI検索対策とは？/GEOとLLMO',
'tiktok-shop':'TikTok Shopとは？/手数料と始め方',
'influencer-marketing':'インフルエンサー/マーケティングとは？',
'google-ads':'Google広告とは？/しくみと費用',
'meta-ads':'Meta広告とは？/しくみと6つの目的',
'tiktok-ads':'TikTok広告とは？/しくみと費用',
'x-ads':'X広告とは？/出すための条件',
'google-ads-setup':'Google広告の設定方法/公開までの6手順',
'meta-ads-setup':'Meta広告の設定方法/公開までの6手順',
'tiktok-ads-setup':'TikTok広告の設定方法/公開までの6手順',
'x-ads-setup':'X広告の設定方法/公開までの6手順',
'ai-shikumi':'社内でAIを使う/4週間の進め方',
'ads-numbers':'広告の成果が落ちた！/5つの数字で原因を探す',
'lead-leak':'商談にならない理由は/どの段にある？',
'fdm-fde':'FDEとは？/FDMとのちがい',
'fdm-jobs':'FDMの求人/3件を読み比べ',
'genba-cases':'現場を直して/数字が変わった4社',
'ads-2026':'2026年の広告/変わったことまとめ',
'target-cpa':'広告費はいくらまで？/目標CPAの決め方',
'pmax-start':'はじめてのP-MAX/始める前に決めること',
'customer-interview':'決め手が分かる/顧客インタビュー',
'case-study-making':'商談で使える/導入事例のつくり方',
'after-exhibition':'展示会の名刺/だれから連絡する？',
'where-to-ask':'集客はどこに頼む？/6つの頼み先を比較',
'estimate-followup':'見積もりの返事が来ない/催促のメールはいつ？',
'first-30-days':'急に集客の担当に！/最初の30日',
'first-month':'FDMは最初の/1か月で何を見る？',
'five-questions':'問い合わせのあとを見直す/5つの質問',
'ai-reply':'AIに返信を任せる前の/3つの線引き',
'influencer':'インフルエンサーに/頼む前に決めること',
'ai-search':'ChatGPTに/自社が出てこない？',
'japan-test':'日本で売れるか/小さく確かめる',
'handover':'外注が終わっても/社内に残す方法',
'after-influencer':'投稿が終わったら/見る数字と残すもの',
'search-record':'コラム27本/最初の月の検索結果',
'distributor-questions':'海外の商品を扱う前に/聞く10のこと',
'aio-aeo-llmo':'AIO・AEO・/LLMOって何？',
'fdm-cost':'FDMの費用、/10社を比べる',
'fdm-companies':'FDMの会社/8社を比べる',
'inquiry-response':'問い合わせ返信を/早くする',
'fdm-handover':'外注から/社内へ引き継ぐ',
'reform-followup':'リフォームの集客は/見積もりのあと',
'construction-direct-orders':'建設会社の/直接受注',
'staffing-application-response':'応募から/3日間の動き方',
'video-production-orders':'動画制作会社の/受注',
'factory-inquiry':'町工場の/新しい取引先',
'ryokan-direct-booking':'旅館・ホテルの/直接予約',
'vacant-house-consultation':'空き家の/相談を増やす',
'car-inspection-repeat':'車検の/入庫を増やす',
'fdm-work-example':'FDMは/何をする人？',
'abm-pmf':'PMFとABM、/どちらから？',
'btob-strategy':'BtoB戦略を/1枚にまとめる',
'web-ad-types':'Web広告の/種類と選び方',
'sns-marketing':'SNSの/選び方',
'first-3-months':'最初の3か月で/やること',
'inhouse-marketing':'担当を育てる/6か月',
'agency-not-working':'代理店に聞く/5つの数字',
'hp-no-inquiry':'問い合わせが/来ない7つの原因',
'ai-gyomu':'AIで減らせる/業務',
'new-service':'新サービスを/つくる5手順',
'before-hiring-marketer':'採用か、/外注か',
'external-cmo':'外部CMOって/何？',
'cmo-vs-agency':'CMO、顧問、/代理店の違い',
'growth-checklist':'集客とAIの/チェックリスト',
'fdm-guide':'FDM/サービス資料',
'btob-strategy-sheet':'BtoB/戦略シート',
'hp-checklist':'ホームページ/チェックリスト',
'marketing-3months':'最初の3か月/ガイド',
'ai-task-sheet':'AIで減らす業務/書き出しシート',
'media-guide':'Web広告・SNS/早見表 2026',
'ai-search-guide':'AI検索の/基本',
'japan-entry-guide':'日本進出/サービス資料'}
PL=lambda c='',st='':f'<svg class="pl{c}" viewBox="0 0 100 100" aria-hidden="true"{st}><path d="M22 12 88 50 22 88Z"/></svg>'
LAB={}  # 表紙の札。build.py が分野と種類を入れる
def ec(i,v=None):
    """大きな題名は文字、絵は img/th-*.svg（th.py）。行ごとに大きさを変え、大事な行に印（k）を付ける"""
    t,p,k,g=TH.IT[i][:4];a=TH.C_[p]
    return f'<span class="ec th t{t} k{k}" aria-hidden="true" style="--d:{a[0]};--m:{a[1]};--h:{a[1] if a[2]==TH.YE else '#e0531a' if p=='pur' else a[2]}"><img src="img/th-{i}.webp" alt="" width="800" height="450" loading=lazy><span class="ew"><span class="tg">{g}</span><span class="et">〔{T[i]}〕</span></span></span>'
def pc(p,v): return f'<span class="ec" aria-hidden="true"><img src="img/pp-{p}.svg" alt="" width="800" height="500" loading=lazy></span>'  # 事例の絵（pop.py の PP_）
wid=lambda s:sum(1.04 if ord(c)>0x2e80 else .34 if c in " Iil1'.-" else .76 if c.isupper() else .66 for c in s)
# 下の階層の頭に出す英語（見出しは、そのすぐ下に各言語で出る）
EN={'記事を探す':'Articles','ひな形':'Templates','60秒診断':'Check','社長の話':'Interview','できること':'Service','資料':'Document','勉強会':'Events','運営と記事の約束':'About','相談と問い合わせ':'Contact','FDM':'FDM','広告運用':'Ads','BtoBマーケ':'BtoB','マーケティング':'Marketing','日本市場参入':'Japan'}
big=lambda e:f'<span class="en" aria-hidden="true" data-a="{e[0]}" data-b="{e[1:]}"></span>'
def brk(x,mx=10.5):
    """長い外国語の行を、言葉の切れ目で、同じくらいの長さに分ける"""
    n=-(-wid(x)//mx);w=x.split(' ')
    if wid(x)<=12 or len(w)<2 or re.search(r'[ぁ-んァ-ヶ一-龥]',x): return [x]
    import itertools
    n=int(min(n,len(w),3))
    cut=min(itertools.combinations(range(1,len(w)),n-1),key=lambda c:max(wid(' '.join(w[a:b])) for a,b in zip((0,)+c,c+(len(w),))))
    return [' '.join(w[a:b]) for a,b in zip((0,)+cut,cut+(len(w),))]
def fit(h):
    """訳したあとの表紙の言葉を、行ごとに枠に合う大きさにする"""
    def one(m):
        k=int(m[1]);l=[x.strip() for x in html.unescape(m[3]).split('/')];k=min(k,len(l)-1)
        r=[(j==k,y) for j,x in enumerate(l) for y in brk(x)];c=f' l{len(r)}' if len(r)>2 else ''
        return m[0][:m.start(2)-m.start()]+m[2]+f'<span class="et{c}">'+''.join(f'<span{" class=k" if q else ""} style="--n:{max(3,wid(x)):.2f}">{html.escape(x)}</span>' for q,x in r)+'</span>'
    return re.sub(r'<span class="ec th t\w k(\d)"(.*?)<span class="et">〔?([^<]*?)〕?</span>',lambda m:one(m),h)
