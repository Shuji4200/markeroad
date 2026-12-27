// 銀の道（立体）。トップの <canvas data-road> に描く。表紙の絵も同じ形から作る（covers.mjs）
import * as T from './three.module.min.js';
export {T};
export function scene(R){
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
// 写りこむ部屋（白い照明と黒い壁）
const env=new T.Scene();env.background=new T.Color(.42,.43,.45);
for(const[w,h,d,x,y,z,k]of[[30,.2,30,0,-9,0,.02],[9,.2,14,0,10,0,7],[.2,12,3,-11,1,3,9],[.2,14,1.2,11,0,-2,11],[.2,16,7,11.5,0,7,.01],[12,5,.2,0,0,-12,.02],[1.4,14,.2,4,0,-11.8,8],[16,3,.2,0,-3,12,.015],[5,9,.2,-6,3,12,4]]){const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(k,k,k*1.03)}));m.position.set(x,y,z);env.add(m)}
const sc=new T.Scene();sc.environment=new T.PMREMGenerator(R).fromScene(env,.012).texture;
// ねじれながら進む道
const K=26,cv=new T.CatmullRomCurve3([...Array(K)].map((_,i)=>{const a=i/K*Math.PI*2;return new T.Vector3(Math.sin(a)*4.7+Math.sin(a*2)*.7,Math.sin(a*2)*1.75,Math.cos(a)*2.3+Math.cos(a*3)*.5)}),true);
const N=900,Q=40,w=.92,h=.15,F=cv.computeFrenetFrames(N,true),pow=(v,n)=>Math.sign(v)*Math.abs(v)**n,prof=j=>{const a=j/Q*Math.PI*2;return[pow(Math.cos(a),.42)*w,pow(Math.sin(a),.62)*h]};
const fr=[...Array(N)].map((_,i)=>{const u=i/N,r=u*Math.PI*2+.4,n=F.normals[i],b=F.binormals[i];return[cv.getPointAt(u),b.clone().multiplyScalar(Math.cos(r)).addScaledVector(n,Math.sin(r)),n.clone().multiplyScalar(Math.cos(r)).addScaledVector(b,-Math.sin(r))]});
const build=(f,q,i0,i1)=>{const v=[],ix=[];for(let i=i0;i<=i1;i++){const[p,X,Y]=fr[i%N];for(let j=0;j<q;j++){const[x,y]=f(j);v.push(p.x+X.x*x+Y.x*y,p.y+X.y*x+Y.y*y,p.z+X.z*x+Y.z*y)}}for(let i=0;i<i1-i0;i++)for(let j=0;j<q;j++){const a=i*q+j,b=i*q+(j+1)%q,c=a+q,d=b+q;ix.push(a,b,c,b,d,c)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();return g};
const g=new T.Group();sc.add(g);const body=build(prof,Q,0,N);{const n=body.attributes.normal,e=N*Q;for(let j=0;j<Q;j++){const x=n.getX(j)+n.getX(e+j),y=n.getY(j)+n.getY(e+j),z=n.getZ(j)+n.getZ(e+j),l=Math.hypot(x,y,z)||1;for(const k of[j,e+j])n.setXYZ(k,x/l,y/l,z/l)}}
g.add(new T.Mesh(body,new T.MeshPhysicalMaterial({color:0xe9ecf0,metalness:1,roughness:.09,envMapIntensity:1.15,side:2})));
const dm=new T.MeshStandardMaterial({color:0x08090b,metalness:.5,roughness:.35,side:2});for(let i=0;i<N;i+=20)for(const s of[1,-1])g.add(new T.Mesh(build(j=>[[-.052,s*(h+.004)],[.052,s*(h+.004)],[.052,s*(h+.012)],[-.052,s*(h+.012)]][j],4,i,i+11),dm));
return{sc,g,cam:new T.PerspectiveCamera(34,1,.1,200)}}
// ページの canvas で動かす
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
function start(c){
const R=new T.WebGLRenderer({canvas:c,antialias:true,alpha:true,powerPreference:'high-performance'});R.setPixelRatio(Math.min(devicePixelRatio,2));
const{sc,g,cam}=scene(R),box=c.parentElement;let W=0,H=0,mx=0,my=0,cu=null,rx=0,ry=0,on=false,raf=0,l=0;
const size=()=>{if(c.clientWidth===W&&c.clientHeight===H)return;W=c.clientWidth;H=c.clientHeight;if(!W||!H)return;R.setSize(W,H,false);cam.aspect=W/H;cam.updateProjectionMatrix()};
const draw=(t,d)=>{size();if(!W||!H)return;const s=Math.max(0,-box.getBoundingClientRect().top)/H;if(cu===null)cu=s;cu+=(s-cu)*Math.min(1,d*5);rx+=(my*.35-rx)*.06;ry+=(mx*.6-ry)*.06;const k=Math.min(1,cu/1.3),m=W<700;
cam.position.set(0,0,(m?27:17.4)-k*(m?7:5.3));g.position.set(m?0:3.05*(1-k),(m?1.7:-1.25)*(1-k),0);g.rotation.set(-.95+cu*.42+rx,cu*.95+(still?0:Math.sin(t*.22)*.28)+ry,-.12+cu*.2);R.render(sc,cam);c.classList.add('on')};
if(still){const d=()=>{cu=null;draw(0,1)};d();addEventListener('scroll',d,{passive:true});addEventListener('resize',d)}
else{const loop=n=>{raf=0;const d=Math.min(.05,(n-l)/1000);l=n;draw(n/1000,d);if(on)raf=requestAnimationFrame(loop)};
addEventListener('pointermove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5},{passive:true});
new IntersectionObserver(x=>{on=x[x.length-1].isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(c)}
c.addEventListener('webglcontextlost',()=>c.classList.remove('on'))}
if(typeof IntersectionObserver!=='undefined'){const io=new IntersectionObserver(l=>l.forEach(x=>{if(x.isIntersecting){io.unobserve(x.target);try{start(x.target)}catch(e){}}}));document.querySelectorAll('canvas[data-road]').forEach(c=>io.observe(c))}
