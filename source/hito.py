"""サムネイルの人と道具（ふちどりのない、平らな絵）。th.py が使う。すべて自分で描いた形で、よその素材は使わない。"""
import math
J=''.join
NV='#14284b';BL='#2b62e3';LB='#dbe8fd';RD='#e8473c';YE='#ffc83d';TE='#2c9c93';GR='#3aa865';OR='#f08a2c';PK='#f59a9a';W='#fff';GY='#e9eef6';LN='#c9d5e8';SK='#fbd0b0';SD='#eeb08c'
def P(d,f='none',s=0,c=NV,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{c}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"' if s else '')+x+'/>'
def R(x,y,w,h,f=W,q=6,x_=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{q}" fill="{f}"{x_}/>'
def C(x,y,r,f=W,x_=''): return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}"{x_}/>'
def E(x,y,a,b,f=W,x_=''): return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{a:g}" ry="{b:g}" fill="{f}"{x_}/>'
def G(x,y,s,*a,t=0,fl=0): return f'<g transform="translate({x:g} {y:g})'+(f' rotate({t:g})' if t else '')+(f' scale({-s if fl else s:g} {s:g})' if s!=1 or fl else '')+f'">{J(a)}</g>'
def mix(a,b,t):
    a,b=[[int((x if len(x)==7 else '#'+J(c*2 for c in x[1:]))[i:i+2],16) for i in(1,3,5)] for x in(a,b)];return '#'+J(f'{round(p+(q-p)*t):02x}' for p,q in zip(a,b))
dk=lambda c,t=.18:mix(c,'#0a1630',t)
lt=lambda c,t=.3:mix(c,'#ffffff',t)
# ---- 人。原点は首のつけね。下は腰まで 約150、脚をつけると 約335
H1='#26304a';H2='#5b3a2b';H3='#3a2a2a'
def hair(k,c):
    if k=='m': return P('M-29-58C-34-92-14-104 6-101C26-101 35-84 29-58C27-64 25-70 20-75C6-72-8-74-18-82C-20-74-26-70-29-58Z',c)
    if k=='p': return P('M-29-58C-36-88-18-106 4-102C30-102 36-82 29-56C27-62 26-68 24-72C14-70 2-74-6-84C-10-76-22-72-29-58Z',c)
    if k=='g': return P('M-29-56C-32-84-20-98 0-99C20-98 32-84 29-56C28-66 24-76 16-80C4-76-10-76-18-80C-24-76-28-66-29-56Z','#9aa4b5')
    if k=='b': return P('M-30-50C-38-90-14-106 2-103C28-104 38-84 31-48C30-58 28-66 22-74C8-68-12-70-20-76C-26-68-28-60-30-50Z',c)
    if k in('l','bob','t'): return P('M-30-46C-34-64-26-74-16-82C-2-72 18-72 24-76C29-66 30-56 30-46C40-88 22-106 1-104C-24-105-38-86-30-46Z',c)
    if k=='cap': return P('M-31-70C-30-102 30-102 31-70Z',RD)+P('M-31-72H42Q48-64 38-63H-31Z',dk(RD))
    if k=='helm': return P('M-34-66C-34-108 34-108 34-66Z',YE)+R(-40,-70,80,9,dk(YE,.1),4)+P('M-6-98V-70M8-98V-70',s=3,c=dk(YE,.14))
    return ''
def back(k,c):
    if k=='l': return P('M-34-70C-44-10-44 20-30 34H32C44 18 42-20 34-70Z',c)
    if k=='bob': return P('M-34-70C-40-40-40-22-30-14H31C40-24 40-44 34-70Z',c)
    if k=='t': return E(30,-96,15,15,c)
    return ''
def face(m='s',lk=0):
    a=lk*3
    e={'s':P(f'M{-9+a}-37Q{1+a}-29 {10+a}-37',s=2.6,c='#b6483c'),'o':E(1+a,-34,4.5,5.5,'#b6483c'),'f':P(f'M{-6+a}-34H{8+a}',s=2.6,c='#b6483c'),'w':P(f'M{-10+a}-39Q{1+a}-38 {12+a}-39Q{9+a}-26 {1+a}-26Q{-7+a}-26 {-10+a}-39Z','#fff',2,'#b6483c'),'u':P(f'M{-8+a}-32Q{1+a}-39 {10+a}-32',s=2.6,c='#b6483c')}[m]
    b=-68 if m!='u' else -66
    return C(-10+a*1.3,-56,3.1,'#22304d')+C(12+a*1.3,-56,3.1,'#22304d')+P(f'M{-16+a} {b}Q{-10+a} {b-4} {-4+a} {b-1}M{6+a} {b-1}Q{12+a} {b-4} {18+a} {b}',s=2.6,c='#4a3b3b')+P(f'M{2+a*1.5}-51L{4+a*1.6}-45H{1+a*1.4}',s=2,c=SD)+E(-17+a,-45,5,3,'#f7a79a',' opacity=".55"')+E(19+a,-45,5,3,'#f7a79a',' opacity=".55"')+e
def arm(pts,c,h=1,w=27,fing=None):
    """肩、ひじ、手首。袖の線は少し濃い色でふちを付けて、胴と見分ける"""
    (a,b),(x,y),(u,v)=pts;d=f'M{a} {b}Q{x} {y} {x} {y}L{u} {v}';L=math.hypot(u-x,v-y);q=(u-x)/L,(v-y)/L
    ma,mb=a+(x-a)*.42,b+(y-b)*.42;o=P(f'M{ma:.0f} {mb:.0f}L{x} {y}L{u} {v}',s=w+4,c=dk(c,.3)).replace('"round" stroke-linejoin','"butt" stroke-linejoin')+P(d,s=w,c=c)
    if h:
        hx,hy=u+q[0]*15,v+q[1]*15
        o+=P(f'M{u-q[0]*4:.0f} {v-q[1]*4:.0f}L{u+q[0]*3:.0f} {v+q[1]*3:.0f}',s=w-4,c=W).replace('round','butt',1)+P(f'M{u+q[0]*6:.0f} {v+q[1]*6:.0f}L{hx+q[0]*3:.0f} {hy+q[1]*3:.0f}',s=18,c=SK)+(P(f'M{hx:.0f} {hy:.0f}l{fing[0]} {fing[1]}',s=8,c=SK) if fing else '')
    return o
def hito(pose='think',hr='m',hc=H1,c=BL,wear='suit',m='s',lk=0,legs=0,tie=RD,extra=''):
    d1=dk(c,.16);sh=W
    B=back(hr,hc)
    L=''
    if legs:
        pc=dk(c,.34) if wear=='suit' else '#33415f'
        L=(P('M-44 140H44L40 318H10L2 190L-8 318H-38Z',pc)+P('M-40 316H-8V332H-52Q-52 320-40 316ZM10 316H42Q56 322 56 332H10Z',NV))
    w_=52 if hr in('l','bob','t') else 58
    body=P(f'M{-w_+4} 148L{-w_} 58Q{-w_} 18-20 5H20Q{w_} 18 {w_} 58L{w_-4} 148Q0 158 {-w_+4} 148Z',c)
    if wear=='suit': body+=P('M-17 3L0 66L17 3Z',sh)+(P('M-5 12H5L8 46L0 58L-8 46Z',tie) if hr in('m','p','g','b') and tie else '')+P('M-20 4L0 74L-14 84L-36 26ZM20 4L0 74L14 84L36 26Z',d1)+P('M0 78V150',s=2.5,c=d1)
    elif wear=='knit': body+=P('M-17 4Q0 20 17 4L21 7Q0 30-21 7Z',d1)
    elif wear=='apron': body+=P('M-26 40H26L36 152H-36Z',W)+P('M-26 40L-20 6M26 40L20 6',s=6,c=W)+R(-16,88,32,24,GY,3)
    elif wear=='work': body+=P('M0 8V150',s=3,c=d1)+R(-40,60,26,24,d1,3)+R(14,60,26,24,d1,3)+P('M-18 4L0 20L18 4L24 14L0 34L-24 14Z',d1)
    N=R(-11,-22,22,32,SD,8);hd=C(-29,-54,6.5,SD)+C(29,-54,6.5,SD)+P('M-28-62Q-29-18 0-13Q29-18 28-62Q27-94 0-94Q-27-94-28-62Z',SK)+face(m,lk)+hair(hr,hc)
    a=c;s=w_-12
    A={'think':(arm([(-s,46),(-s-16,122),(18,112)],a),arm([(s,46),(s+12,116),(15,16)],a,fing=(-4,-16))),
       'point':(arm([(-s,46),(-s-14,128),(-s+8,150)],a,0),arm([(s,46),(s+34,84),(s+36,14)],a,fing=(0,-22))),
       'side':(arm([(-s,46),(-s-40,72),(-s-78,40)],a,fing=(-20,-9)),arm([(s,46),(s+16,122),(s-26,128)],a)),
       'hold':('',arm([(s,46),(s+16,118),(6,112)],a)+arm([(-s,46),(-s-16,118),(-6,118)],a)),
       'cheer':(arm([(-s,48),(-s-40,14),(-s-28,-54)],a),arm([(s,48),(s+40,14),(s+28,-54)],a)),
       'stand':(arm([(-s,46),(-s-16,112),(-s-8,154)],a),arm([(s,46),(s+16,112),(s+8,154)],a)),
       'call':(arm([(-s,46),(-s-14,122),(16,122)],a),arm([(s,46),(s+24,86),(s-4,-26)],a)),
       'none':('','')}[pose]
    ob=''
    if pose=='hold': ob=G(0,92,1,R(-34,-38,68,54,'#34415e',5),R(-28,-32,56,42,W,2),P('M-20-20H12M-20-10H18M-20 0H4',s=4,c=LN),t=-5)
    if pose=='call': ob=R(s-14,-62,13,34,NV,4)
    return B+L+body+N+hd+A[0]+ob+A[1]+extra
# ---- 小さな印（白い丸の中。まん中が原点、大きさ約 44）
def I(k,f=BL):
    w=W;s=lambda d,n=5:P(d,s=n,c=f);p=lambda d,c=f:P(d,c)
    return {
    'mega':lambda:p('M-18-6L10-18V16L-18 6Z')+R(-22,-7,8,14,f,3)+p('M-12 8L-8 20H0L-4 10Z')+s('M17-8Q22-1 17 7',4),
    'cart':lambda:s('M-21-16H-14L-7 7H13L19-10H-12',5)+C(-4,15,4.5,f)+C(11,15,4.5,f),
    'lock':lambda:s('M-9-3V-9A9 9 0 0 1 9-9V-3',5)+R(-15,-4,30,23,f,5)+C(0,6,3.4,w),
    'db':lambda:J(p(f'M-16 {y}V{y+8}Q0 {y+17} 16 {y+8}V{y}Q0 {y+9}-16 {y}Z') for y in(-9,2))+E(0,-14,16,6,f)+p('M-16 12Q0 21 16 12V14Q0 23-16 14Z'),
    'chart':lambda:R(-18,2,9,16,f,2)+R(-5,-7,9,25,f,2)+R(8,-18,9,36,f,2),
    'line':lambda:s('M-18-16V17H19')+s('M-10 7L-1-3L6 3L17-12'),
    'mail':lambda:R(-20,-14,40,29,f,5)+P('M-15-8L0 4L15-8',s=4,c=w),
    'chat':lambda:p('M-20-16H20V11H-2L-12 20V11H-20Z')+J(C(x,-2,3,w) for x in(-9,0,9)),
    'heart':lambda:p('M0 18C-32-4-20-20-9-18C-3-18 0-12 0-9C0-12 3-18 9-18C20-20 32-4 0 18Z'),
    'user':lambda:C(0,-9,9,f)+p('M-18 18C-18-2 18-2 18 18Z'),
    'team':lambda:C(-10,-7,7,lt(f,.45))+p('M-24 16C-24-1 4-1 4 16Z',lt(f,.45))+C(7,-9,8.5,f)+p('M-9 18C-9-2 23-2 23 18Z'),
    'bldg':lambda:R(-15,-20,19,39,f,2)+R(6,-7,12,26,lt(f,.35),2)+J(R(-11+i*7,-15+j*9,4.5,5,w,1) for i in(0,1) for j in range(3))+R(-8,11,5,8,w,1),
    'house':lambda:p('M-21 0L0-19L21 0H15V18H-15V0Z')+R(-5,5,10,13,w,1),
    'shop':lambda:p('M-19-17H19L22-3H-22Z')+R(-17,-2,34,20,lt(f,.35),2)+R(-12,4,10,14,w,1)+R(3,4,10,8,w,1),
    'gear':lambda:J(G(0,0,1,R(-4.5,-20,9,10,f,2),t=i*45) for i in range(8))+C(0,0,14,f)+C(0,0,5.5,w),
    'find':lambda:C(-4,-4,12,'none',f' stroke="{f}" stroke-width="5.500"')+s('M6 6L17 17',7),
    'play':lambda:R(-20,-15,40,30,f,7)+p('M-5-8L8 0L-5 8Z',w),
    'phone':lambda:R(-11,-20,22,40,f,5)+R(-7.5,-14,15,25,w,1),
    'doc':lambda:p('M-15-20H6L16-10V20H-15Z')+P('M-7-5H8M-7 3H8M-7 11H3',s=3.4,c=w),
    'pen':lambda:G(0,0,1,R(-5,-20,10,28,f,2),p('M-5 10L0 21L5 10Z'),t=35),
    'check':lambda:C(0,0,19,f)+P('M-9 0L-2 7L10-7',s=5.5,c=w),
    'yen':lambda:C(0,0,19,f)+P('M-7-10L0-1L7-10M0-1V11M-7 0H7M-7 6H7',s=3.6,c=w),
    'bulb':lambda:p('M-7 9C-7 3-15-2-15-9A15 14 0 0 1 15-9C15-2 7 3 7 9Z')+s('M-5 15H5M-3 20H3',3.6),
    'star':lambda:p('M0-20L6-6L21-5L9 5L13 19L0 11L-13 19L-9 5L-21-5L-6-6Z'),
    'globe':lambda:C(0,0,18,'none',f' stroke="{f}" stroke-width="4.500"')+s('M-18 0H18M0-18C-12-7-12 7 0 18C12 7 12-7 0-18',3.6),
    'pin':lambda:p('M0 21C-19 1-16-19 0-20C16-19 19 1 0 21Z')+C(0,-5,6,w),
    'cal':lambda:R(-18,-15,36,33,f,5)+R(-13,-4,26,17,w,2)+s('M-9-20V-12M9-20V-12',5)+J(R(-9+i*7,0+j*6.5,4,3.6,f,1) for i in range(3) for j in range(2)),
    'clock':lambda:C(0,0,19,f)+P('M0-10V1L7 6',s=4,c=w),
    'box':lambda:p('M-19-8L0-18L19-8L0 1Z',lt(f,.4))+p('M-19-5L-1.500 4V21L-19 12Z')+p('M19-5L1.500 4V21L19 12Z'),
    'ai':lambda:R(-16,-16,32,32,f,7)+s('M-8-22V-16M8-22V-16M-8 22V16M8 22V16M-22-8H-16M-22 8H-16M22-8H16M22 8H16',4)+f'<path d="M-9 7L-4.500-7H-2.500L2 7M-7.500 3H-.5M7.500-7V7" fill="none" stroke="#fff" stroke-width="3.400" stroke-linejoin="round" stroke-linecap="round"/>',
    'tag':lambda:p('M-19 1L1-19H18V-2L-2 18Z')+C(10,-11,3.6,w),
    'hand':lambda:p('M-20-4L-6-13L4-8L14-12L21 4L10 10L2 16L-6 13L-20 5Z')+P('M4-8L-4 0L2 4L10 0L16 6',s=3,c=w),
    'key':lambda:C(-8,0,9.5,'none',f' stroke="{f}" stroke-width="5.500"')+s('M2 0H20V8M12 0V6',5.5),
    'up':lambda:s('M-18 14L-5 2L3 8L17-10',6)+p('M8-16L21-17L20-4Z'),
    'flag':lambda:s('M-12-19V20',5)+p('M-10-18H18L10-8L18 2H-10Z'),
    'target':lambda:C(0,0,19,f)+C(0,0,12.5,w)+C(0,0,6.5,f),
    'q':lambda:P('M-9-8C-9-22 11-20 9-7C8 0 0 0 0 8',s=7,c=f)+C(0,18,4.2,f),
    'down':lambda:s('M-18-12L-5-1L3-7L17 11',6)+p('M8 17L21 18L20 5Z'),
    'truck':lambda:R(-22,-13,25,23,f,3)+p('M5-6H14L22 3V10H5Z',lt(f,.35))+C(-11,13,5.5,f)+C(13,13,5.5,f)+C(-11,13,2,w)+C(13,13,2,w),
    'car':lambda:p('M-21 8V-1L-14-3L-9-13H8L15-3L21 0V8Z')+p('M-9-4L-6-9H-1V-4ZM2-4V-9H6L10-4Z',w)+C(-11,10,5,NV)+C(11,10,5,NV),
    'news':lambda:R(-19,-16,38,33,f,3)+R(-14,-11,12,10,w,1)+P('M3-9H13M3-3H13M-13 5H13M-13 11H8',s=3,c=w),
    'bag':lambda:R(-20,-9,40,27,f,4)+s('M-7-10V-16H7V-10',4.5)+P('M-18 3H18',s=3,c=w)+R(-4,0,8,7,w,1)}[k]()
def nd(k,x,y,r=27,f=BL,bgc=W,sh='#1b3f8a'): return C(x,y+3,r+1,sh,' opacity=".13"')+C(x,y,r,bgc)+G(x,y,r/32,I(k,f))
# ---- 道具
def rows(ic,w,h,a,n=4):
    """画面の一覧。左に印、右に灰色の線"""
    o='';q=h/n
    for i,k in enumerate(ic[:n]): o+=R(0,i*q+2,w,q-4,W,4)+G(17,i*q+q/2,.5,I(k,a[i%len(a)]))+R(36,i*q+q/2-4,w*(.5,.38,.56,.44)[i%4],8,'#5d6c88',4)
    return o
def scr(k,w,h,a,ic):
    """画面の中。a は [濃い色, 明るい色, 差し色]"""
    A,B,D=a;bar=R(0,0,w,20,A,0)+J(C(12+i*12,10,3.4,(W,lt(A,.5),lt(A,.5))[i]) for i in range(3))
    bx=lambda x,y,ww,hh,f=W:R(x,y,ww,hh,f,5)
    if k=='rows': z=rows(ic,w*.55,h-36,(B,D,B,D)) ;return R(0,0,w,h,'#f1f5fc',0)+bar+G(8,28,1,z)+bx(w*.55+16,30,w*.45-24,h*.3)+C(w*.55+34,30+h*.15,9,LB)+R(w*.55+50,26+h*.13,w*.2,6,LN,3)+R(w*.55+50,26+h*.13+12,w*.14,6,LN,3)+bx(w*.55+16,38+h*.3,w*.45-24,h*.7-46)+J(R(w*.55+28+i*(w*.45-44)/4,h-16-b*h*.34,(w*.45-44)/4-6,b*h*.34,(lt(B,.45),B)[i>1],2) for i,b in enumerate((.35,.55,.75,1)))
    if k=='bars': return R(0,0,w,h,'#f6f9ff',0)+bar+bx(10,30,w-20,h-40)+P(f'M24 {h-24}H{w-24}',s=2.5,c=LN)+J(R(30+i*(w-60)/6,h-26-b*(h-78),(w-60)/6-9,b*(h-78),(lt(B,.55),B,D)[(i>2)+(i>4)],3) for i,b in enumerate((.3,.42,.38,.6,.76,1)))+P('M'+'L'.join(f'{30+i*(w-60)/6+14:.0f} {h-44-b*(h-82):.0f}' for i,b in enumerate((.3,.42,.38,.6,.76,1))),s=3.5,c=A)
    if k=='down': return R(0,0,w,h,'#f6f9ff',0)+bar+bx(10,30,w-20,h-40)+J(P(f'M24 {y:.0f}H{w-24}',s=1.5,c=GY) for y in(h*.4,h*.58,h*.76))+P(f'M26 {h*.36:.0f}L{w*.32:.0f} {h*.42:.0f}L{w*.5:.0f} {h*.38:.0f}L{w*.68:.0f} {h*.66:.0f}L{w-30} {h*.82:.0f}',s=6,c=D)+C(w*.5,h*.38,8,W,f' stroke="{D}" stroke-width="5"')
    if k=='search': return R(0,0,w,h,'#f6f9ff',0)+bar+R(16,32,w-32,26,W,13,f' stroke="{B}" stroke-width="3"')+G(32,45,.45,I('find',B))+R(48,41,w*.4,7,'#8492ad',3)+J(bx(16,68+i*(h-74)/3,w-32,(h-74)/3-7)+R(26,76+i*(h-74)/3,w*.42,7,B if i==0 else '#8492ad',3)+R(26,88+i*(h-74)/3,w*.62,5,LN,2) for i in range(3))+R(w-52,74,28,16,D,3)
    if k=='form': return R(0,0,w,h,'#f6f9ff',0)+bar+J(R(20,32+i*(h-70)/3,w*.3,6,'#8492ad',3)+R(20,42+i*(h-70)/3,w-40,(h-70)/3-16,W,4,f' stroke="{LN}" stroke-width="2"') for i in range(3))+R(20,h-32,w-40,22,D,11)+R(w/2-26,h-24,52,6,W,3)
    if k=='chat': return R(0,0,w,h,lt(B,.82),0)+bar+J(R(x,y,ww,hh,f,11) for x,y,ww,hh,f in((14,32,w*.52,22,W),(w*.36,62,w*.58,30,B),(14,100,w*.44,22,W),(w*.48,130,w*.46,h-142,B)))+P(f'M26 43H{w*.42}M{w*.42} 73H{w*.84}M{w*.42} 82H{w*.7}M26 111H{w*.36}',s=4.5,c='#ffffff00').replace('#ffffff00',mix(B,'#8492ad',.5))
    if k=='lp': return R(0,0,w,h,W,0)+bar+R(0,20,w,h*.34,lt(B,.7),0)+R(14,34,w*.44,9,A,4)+R(14,48,w*.34,7,B,3)+R(14,62,w*.24,15,D,7)+G(w*.78,20+h*.17,1.0,I(ic[0],B))+J(R(14+i*(w-22)/3,30+h*.36,(w-22)/3-8,h*.26,GY,5)+G(14+i*(w-22)/3+(w-22)/6-4,30+h*.49,.62,I(ic[1+i],(B,D,A)[i])) for i in range(3))+R(14,h*.64+38,w-28,7,LN,3)+R(w*.25,h-26,w*.5,17,D,8)
    if k=='map': return R(0,0,w,h,'#e5f1e6',0)+P(f'M0 {h*.62}L{w} {h*.4}M{w*.3} 0L{w*.44} {h}M{w*.72} 0L{w*.64} {h}',s=12,c=W)+P(f'M0 {h*.9}Q{w*.3} {h*.74} {w*.5} {h}H0Z','#b9dcf5')+bar+G(w*.52,h*.44,1.5,I('pin',D))+G(w*.2,h*.4,.8,I('pin',B))+G(w*.84,h*.7,.8,I('pin',B))
    if k=='video': return R(0,0,w,h,lt(B,.55),0)+P(f'M0 {h}L{w*.34} {h*.5}L{w*.56} {h*.78}L{w*.72} {h*.6}L{w} {h}Z',lt(A,.25))+C(w*.76,h*.3,h*.09,YE)+C(w/2,h*.48,min(w,h)*.15,W,' opacity=".94"')+P(f'M{w/2-6} {h*.48-11}L{w/2+12} {h*.48}L{w/2-6} {h*.48+11}Z',D)+R(10,h-15,w-20,4,W,2)+R(10,h-15,w*.34,4,D,2)
    if k=='shop': return R(0,0,w,h,'#f6f9ff',0)+bar+J(bx(12+(i%3)*(w-16)/3,30+(i//3)*(h-36)/2,(w-16)/3-8,(h-36)/2-8)+G(12+(i%3)*(w-16)/3+(w-16)/6-4,30+(i//3)*(h-36)/2+(h-36)/4-9,.72,I(ic[i%len(ic)],(B,D,A)[i%3]))+R(22+(i%3)*(w-16)/3,30+(i//3)*(h-36)/2+(h-36)/2-20,(w-16)/6,5,LN,2) for i in range(6))
N=[0]
def cl(x,y,w,h,q,*a): N[0]+=1;return f'<clipPath id="k{N[0]}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{q}"/></clipPath><g clip-path="url(#k{N[0]})">{J(a)}</g>'
def laptop(k,a,ic,w=250,h=158):
    """まん中下が原点（机の面）"""
    return E(0,13,w*.66,8,'#0d2a5e',' opacity=".13"')+R(-w/2-9,-h-20,w+18,h+20,'#1e2b47',11)+cl(-w/2,-h-11,w,h,4,G(-w/2,-h-11,1,scr(k,w,h,a,ic)))+P(f'M{-w*.65}-2H{w*.65}Q{w*.64} 11 {w*.58} 11H{-w*.58}Q{-w*.64} 11 {-w*.65}-2Z','#8fa0bd')+R(-w*.65,-4,w*1.3,6,'#c6d1e4',3)+R(-22,-3,44,5,'#8fa0bd',2)
def phone(k,a,ic,w=112,h=214): return R(-w/2-5,-h/2-3,w+14,h+16,'#0d2a5e',20,' opacity=".13"')+R(-w/2-8,-h/2-8,w+16,h+16,'#1e2b47',19)+cl(-w/2,-h/2,w,h,12,G(-w/2,-h/2,1,scr(k,w,h,a,ic)))+R(-15,-h/2-2,30,7,'#1e2b47',4)
def board(k,a,ic,w=210,h=150): return P(f'M{-w*.3} {h/2}L{-w*.4} {h/2+70}M{w*.3} {h/2}L{w*.4} {h/2+70}',s=7,c='#8fa0bd')+R(-w/2-7,-h/2-7,w+14,h+14,'#1e2b47',8)+cl(-w/2,-h/2,w,h,3,G(-w/2,-h/2,1,scr(k,w,h,a,ic)))
def sheet(a,n=4,w=124,h=164,ck=1,tt=1): return R(-w/2+5,-h/2+6,w,h,'#0d2a5e',8,' opacity=".13"')+R(-w/2,-h/2,w,h,W,8)+(R(-w/2,-h/2,w,26,a[1],8)+R(-w/2,-h/2+14,w,12,a[1],0)+R(-30,-h/2+10,60,7,W,3) if tt else '')+J((R(-w/2+13,-h/2+38+i*(h-46)/n,16,16,lt(a[1],.8),4)+(P(f'M{-w/2+16} {-h/2+46+i*(h-46)/n}l4 4l7-9',s=3.6,c=a[2]) if i<ck else '') if ck>=0 else '')+R(-w/2+(38 if ck>=0 else 14),-h/2+42+i*(h-46)/n,w*(.5,.42,.54,.36,.46)[i%5],7,'#a9b6cd',3) for i in range(n))
def cal(a,mk=(2,3,4,9),w=150,h=136): return R(-w/2+5,-h/2+6,w,h,'#0d2a5e',10,' opacity=".13"')+R(-w/2,-h/2,w,h,W,10)+R(-w/2,-h/2,w,32,a[1],10)+R(-w/2,-h/2+18,w,14,a[1],0)+P(f'M{-w*.26} {-h/2-8}v17M{w*.26} {-h/2-8}v17',s=8,c=a[0])+J(R(-w/2+12+(i%5)*(w-18)/5,-h/2+43+(i//5)*(h-50)/3,(w-18)/5-6,(h-50)/3-7,a[2] if i in mk else GY,4) for i in range(15))
def coins(x,y,n,f=YE): return J(E(x,y-i*9+4,23,8,dk(f,.22))+E(x,y-i*9,23,8,f) for i in range(n))+E(x,y-(n-1)*9,15,4.6,dk(f,.1))
def steps(a,n=4,w=230,h=150):
    q=w/n;return J(R(i*q,-(i+1)*h/n,q-6,(i+1)*h/n,(lt(a[1],.6),lt(a[1],.35),a[1],a[2],a[2])[i if n<5 else min(i,4)],5) for i in range(n))
def puz(a): 
    A='M-58-50H-4C-12-72 28-72 20-50H20V-14C42-24 42 18 20 8V50H-58Z'.replace('H-4C','H-28C').replace('28-72 20','4-72 -4').replace('H20V','H20V')
    return G(-34,0,1,P('M-52-46H-18C-26-70 14-70 6-46H40V-14C64-22 64 20 40 12V46H-52Z',a[1]))+G(66,0,1,P('M-52-46H44V46H-52V12C-28 20-28-22-52-14Z',a[2]))
def lens(a,r=58,*inn): return G(0,0,1,P(f'M{r*.72} {r*.72}L{r*1.5} {r*1.5}',s=20,c=a[0]),C(0,0,r+9,a[0]),C(0,0,r,'#f2f8ff'),*inn,P(f'M{-r*.66} {-r*.3}Q{-r*.5} {-r*.68} {-r*.1} {-r*.74}',s=6,c=W))
def sgn(a,L): return R(-5,-120,10,190,'#8a6a4f',4)+J(G(0,-98+i*44,1,P('M-66-17H54L72 0L54 17H-66Z',f),G(-42,0,.52,I(k,W)),R(-22,-4,58,8,W,4),fl=0) for i,(k,f) in enumerate(L))
def funnel(a): return P('M-90-80H90L60-34H-60Z',lt(a[1],.45))+P('M-57-29H57L34 14H-34Z',a[1])+P('M-31 19H31L20 56H-20Z',a[2])
def bld(k,a):
    """建物。まん中下が原点"""
    A,B,D=a
    if k=='co': return R(-58,-190,84,190,lt(B,.25),5)+R(30,-118,62,118,lt(B,.5),5)+J(R(-46+i*22,-174+j*30,13,17,W,2) for i in range(3) for j in range(5))+J(R(41+i*22,-102+j*28,13,15,W,2) for i in range(2) for j in range(3))+R(-28,-32,24,32,A,2)
    if k=='shop': return R(-92,-96,184,96,W,4)+J(P(f'M{-104+i*29.7:.0f}-132H{-74.3+i*29.7:.0f}V-96A14.8 13 0 0 1 {-104+i*29.7:.0f}-96Z',D if i%2==0 else W) for i in range(7))+R(-78,-64,76,46,lt(B,.72),3)+R(16,-70,54,70,lt(A,.12),3)+C(62,-34,3.5,YE)+G(-58,-34,.6,I('bag',B))+G(-24,-34,.6,I('tag',D))
    if k=='fac': return P('M-110 0V-92L-62-124V-92L-14-124V-92L34-124V0Z',lt(B,.3))+P('M48 0L56-172H86L94 0Z',lt(A,.2))+P('M54-136H88M52-104H90',s=10,c=W)+J(R(-96+i*42,-66,26,24,W,3) for i in range(3))+R(-42,-34,36,34,A,2)+C(84,-194,12,W,' opacity=".8"')+C(104,-212,16,W,' opacity=".8"')
    if k=='house': return P('M-106-86L0-166L106-86Z',D)+R(-82,-88,164,88,W,2)+R(-18,-58,38,58,A,3)+R(-64,-62,34,32,lt(B,.6),3)+R(36,-62,34,32,lt(B,.6),3)+R(48,-152,20,40,dk(D),2)
    if k=='inn': return P('M-118-72Q-60-86-20-134H20Q60-86 118-72L112-60H-112Z',A)+R(-94,-60,188,60,'#fff3df',0)+J(R(x,-46,32,38,'#ffdf9e',2)+P(f'M{x+16}-46V-8M{x}-27H{x+32}',s=3,c='#b58a53') for x in(-82,50))+R(-38,-48,76,48,'#6b4630',0)+J(P(f'M{-38+i*19}-48H{-19+i*19}V-16Q{-28+i*19}-10 {-38+i*19}-16Z',D) for i in range(4))+R(-34,-106,68,18,W,3)
    if k=='site': return bld('co',a)+P('M-96 0V-214H-82V0Z',YE)+P('M-124-214H70L-88-240Z',YE)+P('M44-210V-164',s=4,c=A)+R(30,-164,28,22,D,3)
    if k=='fuji': return C(64,-128,42,D)+P('M-170 0L-34-142Q-20-154-2-142L140 0Z',lt(B,.15))+P('M-34-142Q-20-154-2-142L32-106L12-116L-8-98L-28-118L-48-100L-70-106Z',W)
