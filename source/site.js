{const G=i=>document.getElementById(i),all=(s,f)=>document.querySelectorAll(s).forEach(f),SINGLE=!!document.body.dataset.single;
// 目次
document.addEventListener('click',e=>{const a=e.target.closest('[data-go]');if(a){e.preventDefault();G(a.dataset.go).scrollIntoView({block:'start'})}});
// コピー
all('[data-copy]',b=>b.addEventListener('click',async()=>{const t=b.textContent,en=/^Copy/.test(t);try{await navigator.clipboard.writeText(G(b.dataset.copy).textContent);b.textContent=en?'Copied':'コピーしました'}catch{b.textContent=en?'Select the text to copy':'文を選んでコピーしてください'}setTimeout(()=>b.textContent=t,2000)}));
// タブ（data-tabs の中のボタンで、対象の子を出し分ける）
all('[data-tabs]',w=>{const items=[...G(w.dataset.tabs).children],bs=[...w.children],show=v=>{bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v));items.forEach(c=>c.hidden=v?!c.dataset.t.split(',').includes(v):c.dataset.all==='0')};bs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.v)));show('')});
// ここから下は言語ごとに動かす（英語版の id は末尾が -en）
const SET={};
for(const X of ['','-en']){const $=i=>G(i+X),L=(ja,en)=>X?en:ja,ART=X?'en-articles':'articles';
// 記事を探す
let setF=()=>{};
if($('arts')){const F={k:'',g:'',n:'',p:''},NM={k:'種類',p:'柱',g:'目的',n:'業種'},cs=[...$('arts').children];let max=12;
const has=(c,k,v)=>!v||c.dataset[k].split(',').includes(v),hit=(c,skip)=>Object.keys(F).every(k=>k===skip||has(c,k,F[k]))&&$('q').value.trim().toLowerCase().split(/\s+/).every(w=>!w||c.textContent.toLowerCase().includes(w)||c.dataset.w.toLowerCase().includes(w));
const draw=()=>{let n=0;cs.forEach(c=>{const ok=hit(c);if(ok)n++;c.hidden=!ok||n>max});$('hit').textContent=n?L(n+'件',n===1?'1 result':n+' results'):L('合うものがありません。言葉か条件を変えてください。','No results. Try another word or filter.');$('mr').hidden=n<=max;$('clr').hidden=!$('q').value&&!Object.values(F).some(Boolean);
for(const k in NM){const box=$('f-'+k);box.querySelectorAll('button').forEach(b=>{b.setAttribute('aria-pressed',F[k]===b.dataset.v);b.lastChild.textContent=cs.filter(c=>hit(c,k)&&has(c,k,b.dataset.v)).length})}};
$('fl').addEventListener('click',e=>{const b=e.target.closest('button');if(b){const{k,v}=b.dataset;F[k]=F[k]===v?'':v;max=12;draw()}});
const reset=()=>{for(const k in F)F[k]='';$('q').value='';max=12};
$('q').addEventListener('input',()=>{max=12;draw()});$('mr').addEventListener('click',()=>{max+=12;draw()});$('clr').addEventListener('click',()=>{reset();draw();$('q').focus()});
setF=f=>{reset();const i=f.indexOf(':'),k=f.slice(0,i),v=f.slice(i+1);if(k==='q')$('q').value=v;else if(k in F)F[k]=v;draw()};
if(innerWidth<1000)$('fl').open=false;setF(new URLSearchParams(location.search).get('f')||'q:');SET[ART]=setF}
// 全画面メニュー
const mm=$('mm'),menu=(o,f)=>{mm.hidden=!o;document.body.classList.toggle('lock',!!o);$('mo').setAttribute('aria-expanded',!!o);if(o)(f||$('mc')).focus()};
if(mm){$('mo').addEventListener('click',()=>menu(1));$('mo-s').addEventListener('click',()=>menu(1,$('hq')));$('mc').addEventListener('click',()=>{menu(0);$('mo').focus()});
mm.addEventListener('keydown',e=>{if(e.key==='Escape'){menu(0);$('mo').focus()}if(e.key==='Tab'){const l=[...mm.querySelectorAll('a,button,input,summary')].filter(x=>x.offsetParent),a=l[0],z=l[l.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
mm.addEventListener('click',e=>{if(e.target.closest('a'))menu(0)});
const st=$('strip');$('stn').addEventListener('click',()=>{const end=st.scrollLeft+st.clientWidth>=st.scrollWidth-4;st.scrollTo({left:end?0:st.scrollLeft+st.clientWidth*.7})})}
// トップの大きな写真（6秒ごとに切りかえ。止めるボタンつき）
if($('hero')){const h=$('hero'),ss=[...h.querySelectorAll('article')],bs=[...h.querySelectorAll('.sln button:not(.hp)')];let n=0,x0=0;
const show=i=>{n=(i+ss.length)%ss.length;ss.forEach((x,k)=>x.classList.toggle('on',k===n));bs.forEach((x,k)=>{x.classList.toggle('on',k===n);x.setAttribute('aria-pressed',k===n)})},
play=o=>{h.classList.toggle('run',o);$('hp').setAttribute('aria-label',o?L('自動の切りかえを止める','Stop the slideshow'):L('自動の切りかえを始める','Start the slideshow'));$('hp').querySelector('path').setAttribute('d',o?'M9 6v12M15 6v12':'M8 5l11 7-11 7z')};
bs.forEach((b,i)=>b.addEventListener('click',()=>{show(i);play(false)}));h.addEventListener('animationend',e=>{if(e.animationName==='pg')show(n+1)});$('hp').addEventListener('click',()=>play(!h.classList.contains('run')));
h.addEventListener('touchstart',e=>x0=e.touches[0].clientX,{passive:true});h.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50){show(n+(d<0?1:-1));play(false)}},{passive:true});
show(0);play(!matchMedia('(prefers-reduced-motion:reduce)').matches)}
if($('hf'))$('hf').addEventListener('submit',e=>{e.preventDefault();const f='q:'+$('hq').value.trim();if(SINGLE){setF(f);menu(0);if(location.hash==='#'+ART)scrollTo(0,0);location.hash=ART}else location.href=ART+'.html?f='+encodeURIComponent(f)});
// 60秒診断：受注に近い所から順に見て、最初に止まっている所を1つ出す
if($('dz')){const R=JSON.parse($('dzr').textContent),names=L(['見つけてもらう','問い合わせにつなげる','受注につなげる','社内で続ける'],['Get found','Get enquiries','Win the order','Keep it in-house']);
$('dz').addEventListener('submit',e=>{e.preventDefault();const v=[...Array(8)].map((_,i)=>$('dz').querySelector(`[name=q${i}]:checked`)?.value);const miss=v.findIndex(x=>!x);
if(miss>=0){$('dze').textContent=L(`${miss+1}問目がまだです。分からないときは「不明」を選んでください。`,`Question ${miss+1} is not answered yet. If you don’t know, choose “Not sure”.`);$('q'+miss+'-0').focus();return}$('dze').textContent='';
const ok=[0,1,2,3].map(s=>[0,1].map(j=>v[s*2+j]==='y')),bad=s=>ok[s].some(x=>!x),order=v[0]==='y'?[2,1,3,0]:[1,0,2,3],s=order.find(bad),r=R[s??0];
$('dzt').textContent=s===undefined?L('大きく止まっている所は見つかりませんでした','We didn’t find a place where you are badly stuck'):r.t;$('dzp').textContent=s===undefined?L('次に人を増やす準備ができています。見つけてもらう所を広げます。','You are ready to bring in more people. Work on getting found.'):r.p;$('dzs').textContent=r.s;
$('dzb').replaceChildren(...names.map((n,i)=>{const d=document.createElement('div');d.className='br';const l=document.createElement('span'),b=document.createElement('i');l.textContent=n;b.setAttribute('role','img');b.setAttribute('aria-label',L(`2問中${ok[i].filter(Boolean).length}問が「はい」`,`“Yes” to ${ok[i].filter(Boolean).length} of 2`));ok[i].slice().sort((a,b)=>b-a).forEach(y=>{const x=document.createElement('span');if(!y)x.className='n';b.append(x)});d.append(l,b);return d}));
$('dzo').querySelectorAll('[data-r]').forEach(c=>c.hidden=+c.dataset.r!==(s??0));$('dzo').hidden=false;$('dzo').scrollIntoView({block:'start'});$('dzt').focus({preventScroll:true})});
$('dza').addEventListener('click',()=>{$('dz').reset();$('dzo').hidden=true;$('q0-0').focus()});$('dzo').querySelectorAll('.ag').forEach(b=>b.addEventListener('click',()=>$('dza').click()))}}
// 1ファイル版だけの画面の切りかえ
if(SINGLE){document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const f=SET[a.getAttribute('href').slice(1)];if(f)f(a.dataset.f||'q:')});
const go=first=>{let v=location.hash.slice(1)||'top';if(!G('p-'+v))v='top';const s=G('p-'+v),en=s.lang==='en';all('main>section',x=>x.hidden=x!==s);all('.mn a,.bar a',a=>a.dataset.f?0:a.getAttribute('href')==='#'+(s.dataset.nav||v)?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));document.documentElement.lang=en?'en':'ja';all('a.lg',a=>a.setAttribute('href','#'+(en?(v==='en'?'top':v.slice(3)):(v==='top'?'en':'en-'+v))));if(first!==true)scrollTo({top:0,behavior:'instant'})};addEventListener('hashchange',go);go(true)}}
