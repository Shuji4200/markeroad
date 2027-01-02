"""メディアの3つの役目のページ。1 海外の会社からの直接の相談 2 クライアントにも送れる更新情報 3 マンツーマンのレッスンの案内。
CHG は「変わったこと」の一覧。記事の本文に出典つきで書いてあることだけを、新しい日付が上になるように足す。
(日付, 何が変わるか, すること, 記事)"""
J=''.join
CHG={
'日本の決まり':[
 ('2027.02.03','外為法の新しい決まりが、全部当てはまる','日本の会社に出資する予定があれば、届け出がいるかを確かめる','japan-rules'),
 ('2027.01.04','改正された外為法が始まる','海外の会社どうしの取引でも、日本の会社が関わるかを見る','japan-rules'),
 ('2026.10.01','東京都の最低賃金が、1時間1,280円になった','求人と、今の給料を1時間あたりに直して比べる','hiring-japan'),
 ('2026.01.01','取適法（前の下請法）が始まった','仕事を頼むとき、内容を書いて渡し、払う日を決める','collaboration'),
 ('2025.12.25','決まった製品を海外から直接売る会社も、届け出の対象になった','日本の中で連絡を受ける「国内管理人」を選ぶ','japan-rules'),
 ('2025.10.16','在留資格「経営・管理」の条件が、3,000万円以上の資本金などに変わった','古い条件で準備していないかを見直す','startup-visa')],
'広告と媒体':[
 ('2027.04.01','Amazonの販売手数料と、倉庫の料金が一部変わる','売っている商品の、新しい料率を管理画面で見る','japan-ec'),
 ('2027.02.01','楽天市場の毎月の出店料が上がる','月の売上から、続けるプランを計算し直す','japan-ec'),
 ('2027年2月','Googleの動的検索広告が、AI Maxに自動で切りかわる','使っているかを確かめ、先に試す','ads-2026'),
 ('2026.10.26','それまでのLINE広告の配信が止まった','「LINEヤフー広告 ディスプレイ広告」に移し、必要な報告書を保存する','ads-2026'),
 ('2026.10.01','LINE公式アカウントの追加メッセージが、月20万通まで1通3円になった','先月の通数を見て、送る相手を分ける','line-official'),
 ('2026.09.14','LINEヤフーの検索広告に、近い言葉へ広げる機能が入った','検索された言葉を月1回見る','ads-2026'),
 ('2026.08.17','Google広告で、予算が足りないときの目標単価の動きが変わった','目標を今の実績に合わせる','ads-2026'),
 ('2026.08.11','日本で、ChatGPTの広告が始まった','急がず、仕組みだけ知っておく','ads-2026')]}
SEEN='2026.12.30'
ENQ='''【はじめに】
・会社の名前と国：
・商品と、サイトの住所：

【日本でしたいこと】
・日本で売りたい相手：
・今どこまで進んでいるか：
・始めたい時期：

【聞きたいこと】
・いちばん知りたいこと（1つ）：'''
LS=[('マーケティングの全体を知る','集客と販売が、どうつながるかを読みます。','marketing-toha'),('デジタルの方法を比べる','7つの方法から、最初の1つを選びます。','digital-marketing'),('お客さまの話を聞く','買った理由を、本人の言葉で集めます。','customer-interview'),('数字の見方を覚える','1件いくらかかったかを計算します。','ads-numbers')]
def hero(cr,h,l,chip=''): return f'<div class="band" style="padding-top:0"><div class="in">{cr}<h1>{h}</h1><p class="lead" style="font-size:19px">{l}</p>{chip}</div></div>'
# 相談の案内。言葉はここだけで直す。時間、返事までの日数、話せる言葉は、修司さんに確かめるまで書かない
H='オンラインで、無料で相談できます'
PJ='株式会社MICHINARIが、オンラインでお話を聞きます。頼むことが決まっていなくても大丈夫です。'
PF='株式会社MICHINARIが、オンラインでお話を聞きます。海外からでも相談できます。'
B='オンラインで無料相談する'
TIC='<ul class="tic"><li>相談は無料</li><li>オンライン</li><li>見積もりまで無料</li></ul>'
def ask(h,p,b,i='contact'): return f'<section class="ask"><div><h2>{h}</h2><p>{p}</p></div><a class="btn go" href="@{i}">{b}</a></section>'
def asko(): return ask(H,PF,B)
def updates(cr,new,stack):
    t=lambda k:stack('<table class="stack chg"><thead><tr><th>いつ</th><th>変わること</th><th>すること</th></tr></thead><tbody>'+J(f'<tr><td><b>{d}</b></td><td>{a}</td><td>{b}<span class=nx><a href="@{i}">くわしく読む</a></span></td></tr>' for d,a,b,i in CHG[k])+'</tbody></table>')
    return hero(cr,'更新情報','日本の決まりと広告の変更のうち、公式のページで確かめたものを、することと一緒にのせています。')+f'<div class="band"><div class="in"><h2>日本の決まり</h2>{t("日本の決まり")}</div></div><div class="band"><div class="in"><h2>広告と媒体</h2>{t("広告と媒体")}<p class="nt" style="margin-top:14px"><span>確かめた日</span> <span>{SEEN}</span><br><span>出典は、それぞれの記事にあります。</span></p></div></div><div class="band soft"><div class="in"><h2>新しい記事と、直した記事</h2><div style="margin-top:18px">{new}</div></div></div>'
def lesson(cr,line,cont): return hero(cr,'海外で学ぶ人のための、マンツーマンレッスン','海外にいる日本人に向けて、WEBマーケティングを1対1で学ぶレッスンを準備しています。始まる日と料金は、決まりしだいのせます。','<p style="margin:10px 0 0"><span class="ch">準備中</span></p>')+f'''<div class="band"><div class="in"><h2>待つ間に、自分で学べる順番</h2><p class="lead">このメディアの記事は、会員登録なしで読めます。</p><ol class="st">{J(f'<li><b>{a}</b>{b}<span class="rl"><a href="@{i}">記事を読む</a></span></li>' for a,b,i in LS)}</ol></div></div><div class="band soft"><div class="in"><h2>レッスンの案内がほしい方へ</h2><p class="lead">LINEか相談ページで「レッスンの案内希望」と、次の3つを送ってください。</p><ul style="padding-left:1.4em;margin:14px 0 20px"><li>今住んでいる国</li><li>学びたいこと</li><li>今の仕事と、マーケティングの経験</li></ul><p class="row"><a class="btn go" href="{line}">LINEで送る</a><a class="btn" href="{cont}">相談ページから送る</a></p></div></div>'''
def contact(cr,line,op,ja=False):
    more='<ul style="padding-left:1.4em;margin:14px 0 0"><li>今、いちばん困っていること（<a href="@check">60秒診断</a>の結果でも大丈夫です）</li><li>問い合わせや注文が、月に何件くらいか</li><li>集客をしている人と、使える時間</li></ul>' if ja else '<pre id="t-enquiry">%%enquiry%%</pre><button type="button" class="btn" data-copy="t-enquiry">相談の文をコピー</button>'
    note='<p class="nt" style="margin-top:20px">取材、協賛、記事のまちがいの連絡も、同じフォームで受けます。</p>'
    en=f'<section class="tp" lang="en" style="margin-top:28px"><h3 style="font-size:21px">Talk to us in English</h3><p>For companies planning to sell in Japan.</p><p><a class="btn" href="@en-contact">Free online consultation</a></p></section>' if ja else ''
    return hero(cr,'オンラインの無料相談',PJ if ja else PF)+f'''<div class="band cpg"><div class="in"><section class="ask big"><div><h2>まず、フォームから送ってください</h2><p>会社の名前、お名前、メール、サイトの住所、気になるサービスを書くだけです。</p>{TIC}</div><p class="bs"><a class="btn go" href="{op}contact/">無料相談を申し込む</a><a class="btn ol" href="{line}">LINEで聞く</a></p></section></div></div><div class="band"><div class="in"><h2>相談の流れ</h2><ol class="st"><li><b>フォームで送る</b>くわしい内容は、空いたままでも大丈夫です。</li><li><b>日時を決める</b>MICHINARIから返事をして、話す日時を決めます。</li><li><b>オンラインで話す</b>今の状況を聞き、最初にすることを一緒に決めます。</li></ol></div></div><div class="band soft"><div class="in enq"><h2>先に書いておくと早いこと</h2><p class="lead">なくても申し込めます。フォームの「相談の内容」に書いてください。</p>{more}{note}{en}</div></div>'''
