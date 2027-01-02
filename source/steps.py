"""日本で商売を始める6つの順番と、記事の頭の早見表。トップの6つの入口、外国語版のメニュー、go-〇〇 のページ、記事の「次に読む」はここから作る"""
# id: メニューの短い名前, 入口の名前, 絵, ひとこと, 前書き, すること3つ, 記事（読む順）
S={
'go-test':('まず試す','売れるか試す','search','小さく試して、反応を見る','会社をつくる前に、買う人がいるかを小さく確かめます。',['だれの、どんな困りごとを助けるかを1文にする','日本語のページを1枚つくり、反応を見る','進む、直す、やめるを、先に決めた件数で決める'],['japan-test','japan-expo','customer-interview']),
'go-rules':('日本の決まり','決まりを確かめる','doc','許可、輸入、表示、在留資格','商品と売り方で、いる許可や表示が変わります。在庫を用意する前に確かめます。',['商品に許可がいるかを、窓口に聞く','日本語の表示と、通販の表示を確かめる','日本で働く人の在留資格を確かめる'],['japan-rules','startup-visa']),
'go-partner':('相手探し','組む相手を探す','team','協業、アライアンス、M&A','日本の会社と組むと、早く始められることがあります。小さな仕事から試します。',['相手が得をすることを1文で書く','30日で終わる小さな仕事から始める','続けるときの形を、契約で決める'],['japan-btob','distributor-questions','collaboration','alliance','business-ma']),
'go-setup':('会社設立','会社をつくる','house','形の選び方、順番、税金','日本で続けると決めたら、会社の形を選んで登記します。',['株式会社か、合同会社かを選ぶ','資本金、代表者、住所を決める','登記と、税金の届け出をする'],['company-setup','llc-kk']),
'go-customers':('集客','お客さまを集める','mega','検索、SNS、LINE、ネットの店','買う人が今どこを見ているかで、使う媒体を選びます。',['媒体を1つか2つにしぼる','問い合わせや注文を数えられるようにする','1か月続けて、次にすることを決める'],['japan-digital','japan-ec','online-marketing','google-business','google-ads','meta-ads','tiktok-ads','x-ads','tiktok-shop','influencer-marketing','geo-llmo']),
'go-hire':('人を採る','日本で人を採る','job','求人の書き方と、応募への返し方','来てほしい人を決め、仕事の中身を伝え、応募に早く返します。',['今活躍している人の、入る前の仕事と理由を書く','1日の流れ、給料、休みを具体的に書く','応募が来たら、24時間以内に連絡する'],['hiring-japan']),
}
K=list(S);OF={a:k for k in reversed(K) for a in S[k][6]}
# 日本語版のトップの6つの入口: 行き先, 名前, 絵, ひとこと
JA=[('marketing','何から始めるか決める','sign','言葉の意味、頼み先、最初の30日'),('go-setup','会社をつくる','house','形の選び方、順番、税金'),('ads','広告を出す','chart','始め方、設定、数字の見方'),('btob','問い合わせを受注にする','board','売り方別の手順と、返信、連絡'),('ai','AIを仕事に使う','ai','任せる仕事と、AI検索'),('saiyo','人を採る','job','求人の書き方と、応募への返し方')]
# 大切な数字: 名前, 数字, 記事。もとの記事を直したら、ここも直す
KK,LL,SUB,VISA=('株式会社の登記の税金','15万円から','company-setup'),('合同会社の登記の税金','6万円から','llc-kk'),('子会社をつくる期間','約2〜3か月','company-setup'),('経営・管理の在留資格の資本金','3,000万円以上','startup-visa')
NUM=[KK,LL,SUB,VISA];NUMJ=[KK,LL,('TikTok Shopの販売手数料','7〜12％','tiktok-shop'),('TikTok広告の1日の予算','50米ドル以上','tiktok-ads')]
NUMD='2026.12.29'
OFTEN=[('llc-kk','合同会社と株式会社'),('startup-visa','在留資格'),('japan-rules','輸入の決まり'),('tiktok-shop','TikTok Shop')]
OFTENJ=[('marketing-toha','マーケティングとは'),('google-ads','Google広告'),('geo-llmo','AI検索'),('company-setup','会社設立')]
# 公式ページ（日本語, 英語）。英語は2026年12月30日に開いて確かめた
JETRO=('https://www.jetro.go.jp/invest/setting_up/','https://www.jetro.go.jp/en/invest/setting_up/section1.html')
JVISA=('https://www.jetro.go.jp/invest/setting_up/','https://www.jetro.go.jp/en/invest/setting_up/section2.html')
JHR=('https://www.jetro.go.jp/invest/setting_up/','https://www.jetro.go.jp/en/invest/setting_up/section4.html')
R3=('見直す日','7日後、14日後、30日後');BUD=('費用','1日の予算を自分で決める');FREE=('費用','無料で使える')
# 外国語版の出典の頭に出す、英語の公式ページ。2026年12月30日に中身を確かめた
JE='https://www.jetro.go.jp/en/invest/setting_up/'
E11,E12,E13=('Types of operation in Japan (JETRO)',JE+'section1/page1.html'),('Comparison of types of business operation (JETRO)',JE+'section1/page2.html'),('Registering a business in Japan (JETRO)',JE+'section1/page3.html')
MJK=('Procedures for establishing a stock company (Ministry of Justice)','https://www.moj.go.jp/EN/MINJI/m_minji06_00001.html')
FEF=('Overview of the amended FEFTA (Ministry of Finance)','https://www.mof.go.jp/policy/international_policy/gaitame_kawase/fdi/260916_koukaiyou_gaiyou_eigo.pdf')
JFT=('Guidelines on distribution systems and business practices (JFTC)','https://www.jftc.go.jp/en/legislation_gls/210122.pdf')
EN={'japan-digital':[('Setting up business in Japan (JETRO)','https://www.jetro.go.jp/en/invest/setting_up/')],'japan-ec':[('Selling in Japan (Amazon)','https://sell.amazon.com/global-selling/japan')],'japan-expo':[('Online Trade Fair Database (JETRO)','https://www.jetro.go.jp/en/database/j-messe/')],'company-setup':[E11,E12,E13,MJK],'llc-kk':[E12,E13,MJK],'startup-visa':[('Promoting acceptance of foreign entrepreneurs (JETRO)',JE+'section2/page12.html')],
'japan-rules':[FEF,('Imported food safety (Ministry of Health, Labour and Welfare)','https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/shokuhin/yunyu_kanshi/index_00017.html'),('Product safety rules for overseas sellers (METI)','https://www.meti.go.jp/policy/consumer/seian/shouan/contents/tokuteiyunyu_kaisei_English.pdf')],
'collaboration':[JFT],'alliance':[JFT,FEF],'business-ma':[FEF],
'hiring-japan':[('Recruitment (JETRO)',JE+'section4/page2.html'),('Labor contracts (JETRO)',JE+'section4/page3.html'),('Japan’s social security system (JETRO)',JE+'section4/page9.html')]}
# 記事の頭の早見表。数字は、その記事の本文にあるものだけを使う
Q={
'line-official':[('無料で送れる数','月200通'),('有料のプラン','5,000円、15,000円（税別、毎月）'),('送る回数','月に2回から')],
'ai-tools':[('個人の料金','Plus 3,000円、Pro 20ドル、AI Pro 2,900円'),('会社の料金','1人、月1,900円から25ドル（税別）'),('決めるまで','1週間')],
'press-release':[('PR TIMESの料金','1回3万円（税別）'),('登録の審査','約1営業日'),('題名の長さ','50字から65字')],
'job-media':[('無料で出せる所','ハローワーク、Indeed、自社のページ'),('転職サイト','4週間で25万円前後から'),('人材紹介','年収の約30％')],
'lp-guide':[('部品','8つ'),('費用','真ん中の金額は40万円'),('書いてもらう項目','5つまで')],
'ad-budget':[('計算','1件に使えるお金 × ほしい件数'),('中小企業の平均','売上の約0.5％'),('代理店の手数料','広告費の20％が目安')],
'japan-digital':[('検索の割合','Google 67.05％、Bing 24.98％（2026年12月）'),('最初に使う数','検索1つ、SNS1つ'),('試す期間','90日')],
'japan-btob':[('決まるまで','3か月から5か月がいちばん多い（300万円以上）'),('買う側が見る情報','値段、困りごとの答え、事例'),('渡すもの','社内の承認で使える1枚')],
'japan-ec':[('毎月の費用','4,850円から18万1,000円'),('市場の大きさ','15兆8,233億円（2025年、物の通販）'),('変わる日','楽天 2027年2月1日、Amazon 2027年4月1日')],
'japan-expo':[('多い時期','2月と3月'),('費用の目安','いちばん小さい場所で60万円から90万円'),('申し込み','半年以上前')],
'sns-users':[('調べた人','13歳から79歳の1,800人'),('調べた時期','2025年12月1日から7日'),('公表','2026年6月26日、総務省')],
'sns-map':[('のせた数','32のサービス、8つのグループ'),('選んだ基準','日本の会社が集客や採用で使うもの')],
'influencer-tiers':[('比べた会社','日本語の記事5社、英語の記事1社'),('分け方','フォロワーの数で5つ'),('守ること','広告だと分かる表示を入れる')],
'hiring-japan':[('費用','ハローワークは無料'),('最低賃金','東京は1時間1,280円、全国の平均は1,177円'),('届け出','社会保険は5日以内、労働保険は10日以内'),('聞く先','ハローワーク、社会保険労務士'),JHR],
'japan-test':[('期間','約6週間が目安'),('用意するもの','日本語のページ1枚と、少ない広告費')],
'distributor-questions':[('使うとき','仕入れや契約の前'),('先に決めること','どちらの会社が手続きをするか')],
'customer-interview':[('人数','まず3人'),('時間','1人30分')],
'japan-rules':[('期間','先の届け出がいるときは、原則30日は始められない'),('聞く先','商品ごとの役所の窓口、行政書士、弁護士')],
'startup-visa':[('資本金','3,000万円以上'),('働く人','常勤の職員が1人以上'),('準備の期間','スタートアップビザで最長2年'),('聞く先','行政書士、自治体の窓口'),JVISA],
'collaboration':[('期間','30日の小さな仕事から'),('先に決めること','お金、担当、やめ方など7つ'),('聞く先','弁護士（契約）')],
'alliance':[('期間','半年から1年の契約が目安'),('聞く先','弁護士（契約）')],
'business-ma':[('期間','相手探しだけで数か月から1年'),('費用','公的な窓口の相談は無料'),('聞く先','公的な相談窓口、弁護士、税理士')],
'company-setup':[('登記の税金','株式会社は15万円から、合同会社は6万円から'),('費用の目安','専門家に払うお金も入れて約100万円（海外の会社の子会社）'),('期間','約2〜3か月'),('聞く先','司法書士、税理士'),JETRO],
'llc-kk':[('登記の税金','株式会社は15万円から、合同会社は6万円から'),('公証人','株式会社だけ'),('聞く先','司法書士'),JETRO],
'online-marketing':[('担当','まず1人'),('時間','週に2時間から')],
'google-ads':[BUD,('1か月の上限','1日の予算の約30.4倍')],
'google-ads-setup':[BUD,('1か月の上限','1日の予算の約30.4倍'),R3],
'google-business':[FREE,('本人の確認','はがきは、ふつう14日以内に届く')],
'meta-ads':[BUD,('期間','最初の7日は変えずに見る')],
'meta-ads-setup':[BUD,('期間','最初の7日は変えずに見る'),R3],
'tiktok-ads':[('1日の予算','キャンペーンは50米ドル以上、広告セットは20米ドル以上')],
'tiktok-ads-setup':[('1日の予算','キャンペーンは50米ドル以上、広告セットは20米ドル以上'),('審査','ふつう24時間以内'),R3],
'x-ads':[('費用','広告費と、認証の料金'),('始める条件','アカウントの認証')],
'x-ads-setup':[('費用','広告費と、認証の料金'),('始める条件','アカウントの認証'),R3],
'tiktok-shop':[('販売手数料','商品の種類により7〜12％'),('審査','ふつう1〜5日')],
'influencer-marketing':[('守ること','広告だと分かる表示を入れる'),('個人への支払い','受け取りから60日以内')],
'influencer':[('守ること','広告だと分かる表示を入れる'),('個人への支払い','受け取りから60日以内')],
'geo-llmo':[('期間','4週間で1周')],
'ga4':[FREE,('入れる日','広告を出す1か月前まで')],
'search-console':[FREE,('見る回数','月に1回')],
'after-exhibition':[('連絡する日','当日、3日後、2週間後'),('数える日','3か月後')],
}
