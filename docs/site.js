{const G=i=>document.getElementById(i),all=(s,f)=>document.querySelectorAll(s).forEach(f),SINGLE=!!document.body.dataset.single,I18N={"": {"0": "コピーしました", "1": "文を選んでコピーしてください", "2": "{n}件", "3": "1件", "4": "合うものがありません。言葉か条件を変えてください。", "5": "自動の切りかえを止める", "6": "自動の切りかえを始める", "7": "{n}問目がまだです。分からないときは「不明」を選んでください。", "8": "大きく止まっている所は見つかりませんでした", "9": "次に人を増やす準備ができています。見つけてもらう所を広げます。", "10": "2問中{n}問が「はい」", "11": "見つけてもらう", "12": "問い合わせにつなげる", "13": "受注につなげる", "14": "社内で続ける"}, "-en": {"0": "Copied", "1": "Select the text to copy", "2": "{n} results", "3": "1 result", "4": "No results. Try another word or filter.", "5": "Stop the slideshow", "6": "Start the slideshow", "7": "Question {n} is not answered yet. If you don’t know, choose “Not sure”.", "8": "We didn’t find a place where you are badly stuck", "9": "You are ready to bring in more people. Work on getting found.", "10": "“Yes” to {n} of 2", "11": "Get found", "12": "Get enquiries", "13": "Win the order", "14": "Keep it in-house"}, "-hk": {"0": "已複製", "1": "請選取文字後複製", "2": "{n}項結果", "3": "1項結果", "4": "沒有符合的內容。請換個關鍵字或條件。", "5": "停止自動切換", "6": "開始自動切換", "7": "第{n}題還沒有回答。不清楚時請選「不清楚」。", "8": "沒有發現明顯卡住的地方", "9": "已經可以吸引更多人了。接下來擴大讓人找到你的地方。", "10": "2題中有{n}題為「是」", "11": "讓人找到你", "12": "帶來查詢", "13": "成功接單", "14": "公司內部持續做到"}, "-tw": {"0": "已複製", "1": "請選取文字後複製", "2": "{n}筆結果", "3": "1筆結果", "4": "沒有符合的內容。請換個關鍵字或條件。", "5": "停止自動切換", "6": "開始自動切換", "7": "第{n}題還沒有回答。不清楚時請選「不清楚」。", "8": "沒有發現明顯卡住的地方", "9": "已經可以吸引更多人了。接下來擴大讓人找到你的地方。", "10": "2題中有{n}題為「是」", "11": "讓人找到你", "12": "帶來詢問", "13": "成功接單", "14": "在公司內部持續"}, "-ko": {"0": "복사했습니다", "1": "문장을 선택해 복사해 주세요", "2": "{n}건", "3": "1건", "4": "맞는 결과가 없습니다. 단어나 조건을 바꿔 보세요.", "5": "자동 전환 멈추기", "6": "자동 전환 시작", "7": "{n}번 질문에 아직 답하지 않았습니다. 모르겠으면 \"모름\"을 선택하세요.", "8": "크게 막힌 곳은 찾지 못했습니다", "9": "사람을 늘릴 준비가 되어 있습니다. 찾아 주는 곳을 넓혀 보세요.", "10": "2개 중 {n}개가 \"예\"", "11": "발견되기", "12": "문의로 잇기", "13": "수주로 잇기", "14": "사내에서 이어 가기"}, "-zh": {"0": "已复制", "1": "请选中文字后复制", "2": "{n}条结果", "3": "1条结果", "4": "没有符合的内容。请换个关键词或条件。", "5": "停止自动切换", "6": "开始自动切换", "7": "第{n}题还没有回答。不清楚时请选“不清楚”。", "8": "没有发现明显卡住的地方", "9": "已经可以吸引更多人了。接下来扩大让人找到你的地方。", "10": "2题中有{n}题为“是”", "11": "让人找到你", "12": "带来咨询", "13": "促成订单", "14": "在公司内部延续"}, "-vi": {"0": "Đã sao chép", "1": "Hãy chọn đoạn chữ rồi sao chép", "2": "{n} kết quả", "3": "1 kết quả", "4": "Không có kết quả phù hợp. Hãy đổi từ khóa hoặc điều kiện.", "5": "Dừng tự động chuyển", "6": "Bật tự động chuyển", "7": "Câu {n} chưa được trả lời. Nếu không biết, hãy chọn \"Không rõ\".", "8": "Không thấy chỗ nào bị tắc nhiều", "9": "Bạn đã sẵn sàng đón thêm người. Hãy mở rộng những nơi giúp bạn được tìm thấy.", "10": "{n} trên 2 câu trả lời \"Có\"", "11": "Được tìm thấy", "12": "Có khách hỏi", "13": "Chốt đơn", "14": "Duy trì trong công ty"}},LANGS={"ja": "ja", "en": "en", "hk": "zh-Hant-HK", "tw": "zh-Hant-TW", "ko": "ko", "zh": "zh-Hans", "vi": "vi"};
// 目次
document.addEventListener('click',e=>{const a=e.target.closest('[data-go]');if(a){e.preventDefault();G(a.dataset.go).scrollIntoView({block:'start'})}});
// コピー
all('[data-copy]',b=>b.addEventListener('click',async()=>{const t=b.textContent,W=I18N[(b.dataset.copy.match(/-([a-z]{2})$/)||[''])[0]]||I18N[''];try{await navigator.clipboard.writeText(G(b.dataset.copy).textContent);b.textContent=W[0]}catch{b.textContent=W[1]}setTimeout(()=>b.textContent=t,2000)}));
// タブ（data-tabs の中のボタンで、対象の子を出し分ける）
all('[data-tabs]',w=>{const items=[...G(w.dataset.tabs).children],bs=[...w.children],show=v=>{bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));items.forEach(c=>c.hidden=v?!c.dataset.t.split(',').includes(v):c.dataset.all==='0')};bs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.v)));show('')});
// ここから下は言語ごとに動かす（id の末尾が -en や -ko。文は lang/*.txt から入る）
const SET={};
for(const X in I18N){const $=i=>G(i+X),W=(k,n)=>I18N[X][k].replace('{n}',n),ART=X?X.slice(1)+'-articles':'articles';
// 記事を探す
let setF=()=>{};
if($('arts')){const F={k:'',g:'',n:'',p:''},NM={k:'種類',p:'柱',g:'目的',n:'業種'},cs=[...$('arts').children];let max=12;
const has=(c,k,v)=>!v||c.dataset[k]===v||c.dataset[k].split(',').includes(v),hit=(c,skip)=>Object.keys(F).every(k=>k===skip||has(c,k,F[k]))&&$('q').value.trim().toLowerCase().split(/\s+/).every(w=>!w||c.textContent.toLowerCase().includes(w)||c.dataset.w.toLowerCase().includes(w));
const draw=()=>{let n=0;cs.forEach(c=>{const ok=hit(c);if(ok)n++;c.hidden=!ok||n>max;c.classList.toggle('lg',ok&&n===1&&!$('q').value&&!Object.values(F).some(Boolean))});$('hit').textContent=n?W(n===1?3:2,n):W(4);$('mr').hidden=n<=max;$('clr').hidden=!$('q').value&&!Object.values(F).some(Boolean);
for(const k in NM){const box=$('f-'+k);box.querySelectorAll('button').forEach(b=>{b.setAttribute('aria-pressed',F[k]===b.dataset.v);b.lastChild.textContent=cs.filter(c=>hit(c,k)&&has(c,k,b.dataset.v)).length})}};
for(const w of [$('fl'),$('f-k')])w.addEventListener('click',e=>{const b=e.target.closest('button');if(b){const{k,v}=b.dataset;F[k]=F[k]===v?'':v;max=12;draw()}});
const reset=()=>{for(const k in F)F[k]='';$('q').value='';max=12};
$('q').addEventListener('input',()=>{max=12;draw()});$('mr').addEventListener('click',()=>{max+=12;draw()});$('clr').addEventListener('click',()=>{reset();draw();$('q').focus()});
setF=f=>{reset();const i=f.indexOf(':'),k=f.slice(0,i),v=f.slice(i+1);if(k==='q')$('q').value=v;else if(k in F)F[k]=v;draw()};
setF(new URLSearchParams(location.search).get('f')||'q:');SET[ART]=setF}
// 全画面メニュー
const mm=$('mm'),menu=(o,f)=>{mm.hidden=!o;document.body.classList.toggle('lock',!!o);$('mo').setAttribute('aria-expanded',!!o);if(o)(f||$('mc')).focus()};
if(mm){$('mo').addEventListener('click',()=>menu(1));$('mo-s').addEventListener('click',()=>menu(1,$('hq')));$('mc').addEventListener('click',()=>{menu(0);$('mo').focus()});
mm.addEventListener('keydown',e=>{if(e.key==='Escape'){menu(0);$('mo').focus()}if(e.key==='Tab'){const l=[...mm.querySelectorAll('a,button,input,summary')].filter(x=>x.offsetParent),a=l[0],z=l[l.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
mm.addEventListener('click',e=>{if(e.target.closest('a'))menu(0)});
}
// 言葉で探す（トップと全画面メニュー）
for(const [fm,inp] of [['hf','hq'],['sf','sq']])if($(fm))$(fm).addEventListener('submit',e=>{e.preventDefault();const f='q:'+$(inp).value.trim();if(SINGLE){setF(f);if(mm)menu(0);if(location.hash==='#'+ART)scrollTo(0,0);location.hash=ART}else location.href=ART+'.html?f='+encodeURIComponent(f)});
// 60秒診断：受注に近い所から順に見て、最初に止まっている所を1つ出す
if($('dz')){const R=JSON.parse($('dzr').textContent),names=[11,12,13,14].map(k=>W(k));
$('dz').addEventListener('submit',e=>{e.preventDefault();const v=[...Array(8)].map((_,i)=>$('dz').querySelector(`[name=q${i}]:checked`)?.value);const miss=v.findIndex(x=>!x);
if(miss>=0){$('dze').textContent=W(7,miss+1);$('q'+miss+'-0').focus();return}$('dze').textContent='';
const ok=[0,1,2,3].map(s=>[0,1].map(j=>v[s*2+j]==='y')),bad=s=>ok[s].some(x=>!x),order=v[0]==='y'?[2,1,3,0]:[1,0,2,3],s=order.find(bad),r=R[s??0];
$('dzt').textContent=s===undefined?W(8):r.t;$('dzp').textContent=s===undefined?W(9):r.p;$('dzs').textContent=r.s;
$('dzb').replaceChildren(...names.map((n,i)=>{const d=document.createElement('div');d.className='br';const l=document.createElement('span'),b=document.createElement('i');l.textContent=n;b.setAttribute('role','img');b.setAttribute('aria-label',W(10,ok[i].filter(Boolean).length));ok[i].slice().sort((a,b)=>b-a).forEach(y=>{const x=document.createElement('span');if(!y)x.className='n';b.append(x)});d.append(l,b);return d}));
$('dzo').querySelectorAll('[data-r]').forEach(c=>c.hidden=+c.dataset.r!==(s??0));$('dzo').hidden=false;$('dzo').scrollIntoView({block:'start'});$('dzt').focus({preventScroll:true})});
$('dza').addEventListener('click',()=>{$('dz').reset();$('dzo').hidden=true;$('q0-0').focus()});$('dzo').querySelectorAll('.ag').forEach(b=>b.addEventListener('click',()=>$('dza').click()))}}
// 読んでいる所を、目次と上の線で知らせる
{const bar=document.createElement('i');bar.id='pg';document.body.append(bar);let t=0;
const f=()=>{t=0;const a=[...document.querySelectorAll('article.body')].find(x=>x.offsetParent);if(!a){bar.style.width=0;return}
const r=a.getBoundingClientRect();bar.style.width=Math.min(100,Math.max(0,(innerHeight*.5-r.top)/r.height*100))+'%';
let c='';a.querySelectorAll('h2[id]').forEach(h=>{if(h.getBoundingClientRect().top<160)c=h.id});all('.side .toc a',x=>x.classList.toggle('on',x.dataset.go===c))};
const q=()=>t||(t=requestAnimationFrame(f));addEventListener('scroll',q,{passive:true});addEventListener('resize',q);addEventListener('hashchange',()=>setTimeout(q,50));q()}
all('[data-up]',a=>a.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();scrollTo({top:0})}));
// 上のメニュー：下へ読み進めるとかくれ、上へ戻すと出る
{let y=scrollY;addEventListener('scroll',()=>{const n=scrollY;if(Math.abs(n-y)<6)return;all('.top',t=>t.classList.toggle('hide',n>y&&n>240&&!t.contains(document.activeElement)&&!t.querySelector('details[open]')));y=n},{passive:true});all('.top',t=>t.addEventListener('focusin',()=>t.classList.remove('hide')))}
// 画面に入った部分を、下からそっと出す
if('IntersectionObserver'in window&&!SINGLE&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const o=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');o.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px'});all('.sec>.in>*,.ends section,.ctab .in',e=>{if(e.getBoundingClientRect().top>innerHeight){e.classList.add('rv');o.observe(e)}})}
// スマホでは、しぼり込みを閉じておく
if(innerWidth<761)document.querySelectorAll('.fl').forEach(d=>d.open=false);
// 言語のメニュー（外を押すか Esc で閉じる）
const shut=t=>all(':is(.lg,.gd)[open]',d=>{if(!t||!d.contains(t)||t.closest('a'))d.open=false});document.addEventListener('click',e=>shut(e.target));document.addEventListener('keydown',e=>{if(e.key==='Escape')all(':is(.lg,.gd)[open]',d=>{d.open=false;d.firstElementChild.focus()})});
// 1ファイル版だけの画面の切りかえ
if(SINGLE){document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const f=SET[a.getAttribute('href').slice(1)];if(f)f(a.dataset.f||'q:')});
const go=first=>{let v=location.hash.slice(1)||'top';if(!G('p-'+v))v='top';const s=G('p-'+v),c=s.dataset.c,b=c==='ja'?v:v.slice(3)||'top';all('main>section',x=>x.hidden=x!==s);all('.mn a,.bar a',a=>a.dataset.f?0:a.getAttribute('href')==='#'+(s.dataset.nav||v)?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));document.documentElement.lang=s.lang;all('.L',x=>x.hidden=x.dataset.c!==c);all('a[data-l]',a=>{const k=a.dataset.l;a.setAttribute('href','#'+(k==='ja'?b:b==='top'?k:k+'-'+b))});if(first!==true)scrollTo({top:0,behavior:'instant'})};addEventListener('hashchange',go);go(true)}}

/* アクセス解析（GA4）。相談とLINEのボタンが押された数 */
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a||typeof gtag!=='function')return;const h=a.href;if(/lin\.ee/.test(h))gtag('event','line_click');else if(/michinari-inc\.jp\/(contact|en\/contact|japan\/contact)/.test(h))gtag('event','contact_click');else if(/contact\.html/.test(h))gtag('event','cta_click')});
