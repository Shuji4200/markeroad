"""記事の表紙に使う絵と、トップの絵。すべてこのファイルで描く（よそのサイトの絵は使わない）。
python3 il.py で img/il-*.svg と img/road.svg をつくり直す。"""
import math,random
RED,RD2,COR,PINK,NAVY,INK,CRM,W,SKIN,GRY='#dc3f32','#a9271e','#f08a7c','#f9d5cf','#0b1423','#1d2430','#eff0e8','#ffffff','#fbdcc8','#c9cdd3'
def R(x,y,w,h,f=W,r=5,s=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"'+(f' stroke="{INK}" stroke-width="{s}"' if s else '')+'/>'
def C(x,y,r,f=W,s=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{INK}" stroke-width="{s}"' if s else '')+'/>'
def P(d,f='none',s=4,c=INK): return f'<path d="{d}" fill="{f}"'+(f' stroke="{c}" stroke-width="{s}" stroke-linejoin="round" stroke-linecap="round"' if s else '')+'/>'
def T(x,y,t,sz=30,f=INK): return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="900" font-size="{sz}" text-anchor="middle" fill="{f}">{t}</text>'
G=lambda x,y,s,*a,r=0:f'<g transform="translate({x} {y}) scale({s})'+(f' rotate({r})' if r else '')+f'">{"".join(a)}</g>'
def man(x,y,s=1,shirt=RED,hair=INK,long=0,arm='',mood=1):
    """上半身の人。原点は首の下"""
    h=(P('M-25 14Q-32-34 0-36Q32-34 25 14Z',hair) if long else '')
    h+=P('M-46 86Q-46 24-14 18L14 18Q46 24 46 86Z',shirt)+P('M-10 16L0 32L10 16Z',W)+P('M-8 4V18H8V4',SKIN)+C(0,-10,21,SKIN)
    h+=(P('M-22-10Q-24-36 0-36Q24-36 22-10Q14-20 6-24Q-8-14-22-10Z',hair) if long else P('M-22-12Q-26-36-4-37Q22-40 23-12Q18-20 10-22Q-8-18-22-12Z',hair))
    h+=C(-7,-8,2.2,INK,0)+C(8,-8,2.2,INK,0)+(P('M-5 1Q1 6 7 1',s=2.6) if mood else P('M-4 3H6',s=2.6))
    return G(x,y,s,h,arm)
def bub(x,y,w,h,f=W,t='l',lines=0,lc=GRY):
    k=x+18 if t=='l' else x+w-18;d=-14 if t=='l' else 14
    o=P(f'M{x+8} {y}H{x+w-8}Q{x+w} {y} {x+w} {y+8}V{y+h-8}Q{x+w} {y+h} {x+w-8} {y+h}H{max(k,k+10)}L{k+d} {y+h+15}L{min(k,k-10)} {y+h}H{x+8}Q{x} {y+h} {x} {y+h-8}V{y+8}Q{x} {y} {x+8} {y}Z',f)
    return o+''.join(P(f'M{x+13} {y+15+i*12}H{x+w-13-(14 if i==lines-1 and i else 0)}',s=4,c=lc) for i in range(lines))
def phone(x,y,*a,w=74,h=140): return R(x,y,w,h,INK,12)+R(x+6,y+10,w-12,h-24,W,4,0)+C(x+w/2,y+h-7,3,W,0)+''.join(a)
def laptop(x,y,*a): return R(x,y,140,92,W,8)+R(x,y,140,14,NAVY,7)+''.join(C(x+11+i*9,y+7,2.4,c,0) for i,c in enumerate((RED,COR,W)))+P(f'M{x-16} {y+94}H{x+156}L{x+148} {y+106}H{x-8}Z',GRY)+''.join(a)
def paper(x,y,w,h,*a): return P(f'M{x} {y}H{x+w-18}L{x+w} {y+18}V{y+h}H{x}Z',W)+P(f'M{x+w-18} {y}V{y+18}H{x+w}',PINK)+''.join(a)
ck=lambda x,y,s=1,c=RED:G(x,y,s,P('M-7 0L-2 6L8-7',s=5,c=c))
bars=lambda x,y,hs,cs,w=16,g=8:''.join(R(x+i*(w+g),y-h,w,h,cs[i%len(cs)],2,3) for i,h in enumerate(hs))
arrow=lambda d,c=RED,s=7:P(d,s=s,c=c)
IL=dict(
 chart=laptop(50,64,bars(68,150,(18,30,44,58),(PINK,COR,COR,RED)))+arrow('M66 104L104 78L128 92L190 38')+P('M170 36L192 36L190 58',s=7,c=RED),
 chat=phone(26,36,R(38,58,38,18,PINK,6,0),R(50,84,38,18,RED,6,0),R(38,110,30,18,PINK,6,0))+bub(118,30,96,48,W,'l',2)+bub(124,104,88,42,RED,'r',2,W),
 search=laptop(40,42,R(56,68,76,14,CRM,7,3),*(P(f'M58 {97+i*13}H{[128,112,120][i]}',s=5,c=[RED,GRY,GRY][i]) for i in range(3)))+P('M176 128L208 162',s=13)+P('M178 130L206 160',s=6,c=RED)+C(158,108,30,W)+C(158,108,20,PINK,3),
 doc=paper(56,22,110,150,*(R(72,52+i*30,18,18,PINK,3,3)+ck(81,61+i*30,.8)+P(f'M102 {61+i*30}H{150-i*8}',s=5,c=GRY) for i in range(4)))+G(176,120,1,P('M-6 44L-6-44L6-44L6 44L0 58Z',RED),P('M-6-30H6'),r=28),
 cal=R(36,40,140,126,W,8)+P('M36 74V48Q36 40 44 40H168Q176 40 176 48V74Z',RED)+P('M70 28V52M142 28V52',s=8)+''.join(R(52+j*30,88+i*24,18,14,[CRM,PINK,RED][(i*4+j)%7%3 if (i,j)!=(2,3) else 2],3,0) for i in range(3) for j in range(4))+man(196,116,.82,NAVY),
 mega=G(118,104,1.1,P('M-44-20L36-54V54L-44 20Z',RED),R(-64,-20,24,40,W,5),P('M-40 22L-30 58H-14L-20 26Z',COR),P('M36-54Q52 0 36 54',W),P('M62-34L80-46M68 0H90M62 34L80 46',s=6,c=RED)),
 cards=G(104,96,1,R(-66,-40,132,80,PINK,6),r=-12)+G(116,104,1,R(-66,-40,132,80,W,6),C(-38,-8,15,RED),P('M-10-16H46M-10 0H30M-52 24H46',s=5,c=GRY),r=5)+arrow('M170 40Q208 44 206 84')+P('M194 74L206 88L218 74',s=6,c=RED),
 calc=R(40,28,98,140,W,10)+R(54,44,70,26,CRM,4,3)+T(104,65,'¥',22,RED)+''.join(R(54+j*25,82+i*25,19,17,[W,W,RED][j],4,3) for i in range(3) for j in range(3))+C(176,132,32,COR)+C(176,132,22,PINK,3)+T(176,143,'¥',30,RD2)+C(190,70,20,COR)+T(190,79,'¥',22,RD2),
 talk=man(62,112,1,NAVY)+man(178,112,1,RED,'#5a3527',1)+bub(28,14,76,38,W,'l',1)+bub(132,10,86,42,PINK,'r',1,RED),
 globe=C(110,106,62,W)+P('M50 106H170M110 44Q60 106 110 168M110 44Q160 106 110 168M60 74H160M60 138H160',s=3)+G(168,58,1,P('M0 50Q-32 12-32-8A32 32 0 0 1 32-8Q32 12 0 50Z',RED),C(0,-8,13,W)),
 factory=P('M28 166V92L66 68V92L104 68V92L142 68V166Z',CRM)+P('M154 166L160 46H184L190 166Z',RED)+R(46,112,24,20,W,2,3)+R(84,112,24,20,W,2,3)+R(116,124,20,42,NAVY,2)+P('M172 32Q160 14 184 12Q194-2 210 12Q226 14 216 30Q196 40 172 32Z',W)+P('M16 168H224'),
 inn=P('M22 86L120 32L218 86Z',NAVY)+R(44,86,152,80,CRM,2)+P('M76 104H164V132H76Z',RED)+P('M98 104V132M120 104V132M142 104V132',s=3,c=W)+P('M92 132V166M148 132V166')+G(204,56,.7,P('M-14 0Q-14-14 0-14T14 0V16Q14 26 0 26T-14 16Z',COR),P('M-14 2H14M-14 12H14',s=2.5))+P('M16 168H224'),
 car=P('M34 136V108Q34 98 48 96L72 62Q76 56 86 56H146Q156 56 162 64L182 94Q208 96 208 116V136Z',RED)+P('M76 94L90 70H112V94ZM122 70H144L160 94H122Z',W)+C(76,138,20,INK)+C(76,138,8,W,0)+C(168,138,20,INK)+C(168,138,8,W,0)+C(202,110,5,PINK,0)+P('M16 160H224'),
 house=P('M36 98L112 36L188 98',s=10,c=NAVY)+P('M52 94L112 44L172 94V166H52Z',W)+R(96,116,32,50,RED,2)+R(64,104,22,20,PINK,2,3)+R(138,104,22,20,PINK,2,3)+G(196,120,1,P('M0 48V-20'),R(-26,-36,52,30,COR,3),P('M-14-22H14',s=5,c=W))+P('M16 168H224'),
 video=R(34,42,150,98,NAVY,10)+P('M92 66L136 91L92 116Z',RED)+P('M34 124H184',s=3,c=W)+C(84,124,6,COR,3)+G(198,130,1,P('M-26-30H26V30H-26Z',W),P('M-26-30L-22-46L30-38L26-24Z',INK),P('M-10-40L-14-30M8-38L4-28',s=4,c=W),P('M-12 0H12',s=5,c=RED)),
 board=R(70,24,150,104,W,5)+P('M92 104L120 80L142 92L190 46',s=7,c=RED)+P('M90 46H128M90 60H114',s=5,c=GRY)+P('M176 44L192 44L191 60',s=6,c=RED)+man(48,104,.95,NAVY,arm=P('M28 40L64 14',s=12)+P('M29 39L62 15',s=5,c=NAVY)),
 baton=man(54,108,1,RED)+man(186,108,1,NAVY,'#5a3527',1)+R(92,104,58,44,COR,5)+P('M92 104L96 94H116L122 104',COR)+P('M104 126H138',s=4,c=W)+arrow('M84 34H150')+P('M138 22L154 34L138 46',s=6,c=RED),
 team=man(60,112,.92,COR,'#5a3527',1)+man(180,112,.92,NAVY)+man(120,102,1.08,RED,INK)+P('M120 16V34M84 24L92 38M156 24L148 38',s=6,c=RED),
 sign=P('M116 170V24',s=12)+P('M116 170V24',s=5,c=CRM)+P('M58 34H168L190 52L168 70H58Z',RED)+P('M182 82H78L56 100L78 118H182Z',W)+P('M76 52H146',s=6,c=W)+P('M96 100H164',s=6,c=GRY)+man(196,144,.6,NAVY)+P('M60 170H226'),
 ai=R(52,50,116,92,W,22)+R(68,70,84,46,NAVY,14)+C(92,93,8,COR,0)+C(128,93,8,COR,0)+P('M110 50V32')+C(110,26,8,RED)+R(34,82,18,30,RED,6)+R(168,82,18,30,RED,6)+P('M96 128H124',s=5)+bub(168,20,58,40,RED,'l',0)+T(197,49,'?',28,W),
 heart=phone(80,24,R(92,40,50,58,PINK,5,0),man(117,74,.5,RED,'#5a3527',1),P('M94 112H138',s=5,c=GRY))+G(184,60,1,P('M0 26C-34 2-26-22-10-22C-2-22 0-14 0-12C0-14 4-22 12-22C28-22 34 2 0 26Z',RED))+G(42,98,.7,P('M0 26C-34 2-26-22-10-22C-2-22 0-14 0-12C0-14 4-22 12-22C28-22 34 2 0 26Z',COR))+bub(164,110,60,34,W,'l',1,RED),
 clock=C(96,100,62,W)+C(96,100,50,PINK,3)+P('M96 66V100L120 114',s=7)+C(96,100,5,RED,0)+man(188,118,.86,RED),
 think=man(72,112,1.05,NAVY,mood=0,arm=P('M30 62Q22 40 10 16',s=13)+P('M30 62Q22 40 10 16',s=6,c=SKIN))+C(120,60,6,W,3)+C(134,46,8,W,3)+P('M146 40Q138 14 166 14Q180-2 198 14Q224 14 220 38Q226 60 200 62Q180 72 164 60Q144 60 146 40Z',W)+T(183,50,'?',36,RED),
 job=man(66,112,1,RED)+paper(118,28,96,130,C(146,62,14,PINK,3),P('M170 56H196M170 68H190M134 94H196M134 108H196M134 122H172',s=5,c=GRY),R(162,130,38,14,RED,7,0)),
 mail=R(34,60,132,92,W,6)+P('M34 66L100 112L166 66',PINK)+C(166,60,20,RED)+T(166,70,'3',26,W)+man(196,130,.7,NAVY),
 stage=''.join(R(30+i*38,142-i*26,38,28+i*26,[CRM,PINK,COR,RED][i],2) for i in range(4))+P('M176 64V18')+P('M176 18L212 30L176 42Z',RED)+man(58,84,.6,NAVY)+P('M16 170H200'),
)
# どの記事に、どの絵を使うか
USE={'fdm-fde':'team','fdm-jobs':'job','genba-cases':'chart','ads-2026':'mega','target-cpa':'calc','pmax-start':'search','customer-interview':'talk','case-study-making':'doc','after-exhibition':'cards','where-to-ask':'sign','estimate-followup':'mail','first-30-days':'cal','first-month':'board','five-questions':'think','ai-reply':'ai','influencer':'heart','ai-search':'ai','japan-test':'globe','handover':'baton','after-influencer':'chart','search-record':'search','distributor-questions':'talk',
'aio-aeo-llmo':'ai','fdm-cost':'calc','fdm-companies':'team','inquiry-response':'clock','fdm-handover':'baton','reform-followup':'house','construction-direct-orders':'board','staffing-application-response':'job','video-production-orders':'video','factory-inquiry':'factory','ryokan-direct-booking':'inn','vacant-house-consultation':'house','car-inspection-repeat':'car','fdm-work-example':'board','abm-pmf':'sign','btob-strategy':'doc','web-ad-types':'mega','sns-marketing':'heart','first-3-months':'cal','inhouse-marketing':'stage','agency-not-working':'chart','hp-no-inquiry':'search','ai-gyomu':'clock','new-service':'stage','before-hiring-marketer':'think','external-cmo':'board','cmo-vs-agency':'sign',
'growth-checklist':'doc','fdm-guide':'team','btob-strategy-sheet':'board','hp-checklist':'search','marketing-3months':'cal','ai-task-sheet':'ai','media-guide':'mega','ai-search-guide':'ai','japan-entry-guide':'globe'}
def road():
    """トップの絵。奥へ続く道の両わきに、立体の形が並ぶ"""
    rnd=random.Random(11);W_,H=1600,640
    B=[(250,760),(1240,700),(560,330),(1500,96)]
    bz=lambda t:tuple(sum(c*p[k] for c,p in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),B)) for k in (0,1))
    wd=lambda t:210*(1-t)**1.75+3
    def nrm(t):
        a,b=bz(max(t-.01,0)),bz(min(t+.01,1));dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);return -dy/l,dx/l
    def side(t,k): x,y=bz(t);n=nrm(t);return x+n[0]*k,y+n[1]*k*.62
    ts=[i/80 for i in range(81)];L=[side(t,-wd(t)) for t in ts];Rr=[side(t,wd(t)) for t in ts]
    pts=lambda l:' '.join(f'{x:.1f},{y:.1f}' for x,y in l)
    g={'r':('#f26a5c',RED,RD2),'c':('#fcc9c0',COR,'#d96a5b'),'n':('#4a566c','#1b2940',NAVY),'w':('#ffffff','#f3f3ee','#cfd1ca'),'p':('#ffeae6',PINK,'#e9aca2')}
    df=''.join(f'<linearGradient id="l{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><linearGradient id="d{k}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient><radialGradient id="s{k}" cx=".34" cy=".28" r=".8"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>' for k,(a,b,c) in g.items())
    def ext(d,k,ro=0,sw=16,dep=26):
        base=lambda f,o:f'<path d="{d}" fill="url(#{f}{k})" stroke="url(#{f}{k})" stroke-width="{sw}" stroke-linejoin="round" transform="translate({o} {o*.55:.1f}) rotate({ro})"/>'
        return ''.join(base('d',o) for o in range(dep,0,-3))+base('l',0)
    TR='M-30-42L42 0L-30 42Z'
    F={'tri':lambda k,r:ext(TR,k,r),'ball':lambda k,r:f'<circle r="50" fill="url(#s{k})"/>',
     'cube':lambda k,r:f'<path d="M0-52L48-26L0 0L-48-26Z" fill="{g[k][0]}"/><path d="M-48-26L0 0V54L-48 28Z" fill="{g[k][1]}"/><path d="M48-26L0 0V54L48 28Z" fill="{g[k][2]}"/>',
     'tube':lambda k,r:f'<g transform="rotate({r})"><path d="M-30-40V44A30 12 0 0 0 30 44V-40Z" fill="url(#d{k})"/><ellipse cy="-40" rx="30" ry="12" fill="{g[k][0]}"/></g>',
     'cone':lambda k,r:f'<path d="M0-58L42 38A42 15 0 0 1-42 38Z" fill="url(#d{k})"/>',
     'arch':lambda k,r:ext('M-42 42V-4A42 42 0 0 1 42-4V42H18V-2A18 18 0 0 0-18-2V42Z',k,0,6,24),
     'pin':lambda k,r:ext('M0 58Q-36 14-36-14A36 36 0 0 1 36-14Q36 14 0 58Z',k,0,4,16)+f'<circle cy="-14" r="14" fill="#fff"/>',
     'step':lambda k,r:ext('M-46 40V14H-16V-12H14V-38H46V40Z',k,0,6,22)}
    def put(x,y,s,f,k,r=0): return f'<ellipse cx="{x+s*12:.0f}" cy="{y+s*56:.0f}" rx="{s*62:.0f}" ry="{s*15:.0f}" fill="#0b1423" opacity=".07"/><g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})">{F[f](k,r)}</g>'
    out=[]
    big=[(.06,-1.55,'arch','r',0),(.05,-2.6,'ball','p',0),(.13,1.75,'tri','n',-14),(.17,-1.7,'cube','w',0),(.2,-2.9,'tri','c',20),(.24,1.9,'ball','r',0),(.27,3.2,'tube','p',18),(.31,-1.9,'cone','n',0),(.35,1.9,'step','c',0),(.36,3.6,'cube','r',0),(.39,-2.2,'pin','r',0),(.43,2.2,'arch','w',0),(.45,4.3,'tri','p',40),(.47,-2.4,'tri','c',-30),(.51,2.4,'cone','r',0),(.53,-3,'ball','n',0),(.54,4.8,'ball','c',0),(.57,2.4,'cube','n',0),(.6,-3,'cube','p',0),(.62,3.2,'tri','r',10),(.66,-3.4,'tube','r',0),(.68,3.4,'ball','p',0),(.72,-4,'tri','n',60),(.74,4,'cube','c',0),(.78,-4.4,'ball','r',0),(.8,5,'tri','r',0),(.85,-6,'cube','c',0),(.88,8,'ball','n',0)]
    for t,o,f,k,r in big:
        w=wd(t);x,y=side(t,w*o);s=max(w/92,.1);out.append((y,put(x,y-s*30,s,f,k,r)))
    out.sort()
    dash=''.join(f'<polygon points="{pts([side(a,-wd(a)*.045),side(a+l,-wd(a+l)*.045),side(a+l,wd(a+l)*.045),side(a,wd(a)*.045)])}" fill="{RED}"/>' for a,l in ((x/26,.021) for x in range(0,24)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_} {H}"><defs>{df}<linearGradient id="rd" x1="0" y1="1" x2=".8" y2="0"><stop offset="0" stop-color="#dcdfe0"/><stop offset="1" stop-color="#f1f1ed"/></linearGradient></defs><polygon points="{pts(L+Rr[::-1])}" fill="url(#rd)"/><polyline points="{pts(L)}" fill="none" stroke="#fff" stroke-width="5"/><polyline points="{pts(Rr)}" fill="none" stroke="#fff" stroke-width="5"/>{dash}{"".join(o for _,o in out)}</svg>'
if __name__=='__main__':
    for k,v in IL.items(): open(f'img/il-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="8 0 224 182">{v}</svg>')
    open('img/road.svg','w').write(road());print(len(IL),'pictures',set(USE.values())-set(IL))
