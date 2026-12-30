"""記事の表紙の絵。人物、ロボット、道具を線で描いて、記事ごとに組み合わせる（よそのサイトの絵は使わない）。
python3 cv.py で img/cv-*.svg をつくり直す。どの記事にどの場面と色を使うかは SC。絵の大きさは 640×230。"""
import math,re
K,W,SK,GR,LG,NV,HR='#2d3138','#ffffff','#fde3d2','#a9aeb6','#e9ebee','#4a5876','#33373f'
AC=dict(r=('#dc3f32','#fbe1dd','#f3a79f'),b=('#3f66b5','#e0e8f7','#a5bce6'),g=('#3c8f80','#d9eee9','#9accc2'),y=('#efb02e','#fdf0cc','#f8d887'))
J=''.join
p=lambda d,f='none',s=3.2,c=K,x='':f'<path d="{d}" fill="{f}"'+(f' stroke="{c}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"' if s else '')+x+'/>'
c=lambda x,y,r,f=W,s=3.2,k=K:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{k}" stroke-width="{s}"' if s else '')+'/>'
el=lambda x,y,a,b,f=W,s=3.2:f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"'+(f' stroke="{K}" stroke-width="{s}"' if s else '')+'/>'
r=lambda x,y,w,h,f=W,q=5,s=3.2,k=K:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{f}"'+(f' stroke="{k}" stroke-width="{s}"' if s else '')+'/>'
g=lambda x,y,s,*a,t=0,f=0:f'<g transform="translate({x} {y})'+(f' rotate({t})' if t else '')+f' scale({-s if f else s} {s})">{J(a)}</g>'
ln=lambda d,k=GR,s=5:p(d,s=s,c=k)
tx=lambda x,y,t,z=30,f=K:f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="{z}" text-anchor="middle" fill="{f}">{t}</text>'
limb=lambda d,w,f:p(d,s=w+6.4)+p(d,s=w,c=f)
def hand(x,y,k='o',t=0,s=1,f=0):
    """手。原点は手首で、上に向かって指がのびる。o 開く、p 指さす、f にぎる、t 親指を立てる"""
    if k=='o': h=p('M-8 2C-12-6-13-12-12-17C-16-18-20-25-17-28C-13-30-10-24-8-21L-10-38C-10-43-4-43-3-38L-2-27L-1-42C-1-47 6-47 6-42L5-27L9-39C10-44 16-42 15-37L12-24L17-31C20-35 25-31 22-27C18-18 15-8 9 2',SK,2.8)
    elif k=='p': h=p('M-9 2C-13-8-13-18-9-23L-8-46C-8-52 0-52 0-46L1-24C6-27 9-25 9-22C14-23 15-18 13-14C13-8 12-2 9 2',SK,2.8)+p('M1-24V-15M9-21V-13',s=2.4)
    elif k=='t': h=p('M-9 2C-14-4-14-12-10-19L-6-38C-4-43 3-41 2-35L0-24H12C17-24 17-17 13-16C17-15 16-9 12-9C15-7 13-2 9-2L8 2Z',SK,2.8)+p('M3-16H12M4-9H11',s=2.2)
    else: h=p('M-9 2C-15-4-15-16-9-21C-3-25 8-25 12-20C16-14 14-4 9 2Z',SK,2.8)+p('M-3-22V-13M4-23V-14M11-19L10-12',s=2.2)
    return g(x,y,s,h,t=t,f=f)
def head(m='calm',h='s',hc=HR,x='',a='#dc3f32'):
    """顔。原点は顔のまん中。m 表情、h 髪がた"""
    o=''
    if h=='bob': o+=p('M-34 24C-44-10-36-44 2-46C40-46 44-8 35 26C28 34 20 32 18 24H-18C-22 34-30 32-34 24Z',hc)
    if h=='long': o+=p('M-33 50C-44 10-42-44 0-46C42-46 44 10 34 50C26 56 18 50 16 40H-16C-18 52-26 56-33 50Z',hc)
    if h=='bun': o+=c(16,-46,14,hc)
    o+=el(-28,4,6,8,SK,2.8)+el(28,4,6,8,SK,2.8)
    o+=p('M-28-8C-29 20-16 36 0 36C16 36 29 20 28-8C28-38-28-38-28-8Z',SK)
    o+={'s':p('M-29-2C-34-24-26-40-8-42C-2-48 24-46 29-28C32-20 31-10 29-2C25-6 25-14 22-20C10-14-8-16-18-22C-24-16-24-8-29-2Z',hc),
        'p':p('M-29-2C-36-30-22-46 2-45C24-46 36-26 29-2C26-8 26-16 20-22C6-20-6-26-10-32C-12-22-24-16-29-2Z',hc),
        'c':p('M-29 0C-40-10-36-28-26-32C-28-44-10-50-2-44C8-52 24-48 26-36C38-32 38-12 29 0C27-10 26-14 20-18C14-10 6-20 0-17C-8-10-14-20-20-17C-26-14-26-8-29 0Z',hc),
        'b':p('M-29 0C-35-6-34-18-27-20C-25-12-26-6-29 0ZM29 0C35-6 34-18 27-20C25-12 26-6 29 0Z',hc)+p('M-10-27C-4-33 2-24 8-31',s=2.4),
        'bob':p('M-30 6C-36-28-20-42 0-42C22-42 36-26 30 6C26-4 24-12 20-20C8-14-14-12-20-20C-24-12-27-4-30 6Z',hc),
        'long':p('M-30 6C-36-28-20-42 0-42C22-42 36-26 30 6C28-8 18-14 4-28C-4-14-24-10-30 6Z',hc),
        'bun':p('M-30 4C-36-26-20-42 0-42C22-42 36-26 30 4C27-8 22-18 8-24C-6-14-24-12-30 4Z',hc)}[h]
    e=lambda q,d=0:c(-11+d,2+q,2.7,K,0)+c(12+d,2+q,2.7,K,0)
    nose=p('M1 6C4 10 3 13-1 13',s=2.4);ck=el(-19,14,5,3.2,'#f7b9a8',0)+el(20,14,5,3.2,'#f7b9a8',0)
    sw=lambda:p('M37-24C31-14 33-8 38-8C43-8 45-14 37-24Z','#bcdcf2',2.4)
    o+={'calm':p('M-17-7Q-11-11-6-8M7-8Q12-11 18-7',s=2.6)+e(0)+nose+p('M-7 21Q1 27 9 20',s=2.8)+ck,
        'happy':p('M-17 3Q-11-6-5 3M7 3Q13-6 19 3',s=3)+p('M-10 17H12Q10 31 1 31Q-8 31-10 17Z','#b5372d',2.6)+p('M-7 18.500H9Q8 22 1 22Q-6 22-7 18.500Z',W,0)+ck,
        'worry':p('M-19-4L-7-10M8-10L20-4',s=2.8)+e(2)+nose+p('M-9 25Q-4 19 1 23T11 22',s=2.8)+sw(),
        'shock':p('M-19-5L-8 2L-19 8M20-5L9 2L20 8',s=3)+p('M-8 30C-13 14 14 13 11 30C7 26-4 26-8 30Z','#b5372d',2.6)+sw()+p('M-42-22L-50-30M-44-10L-55-12',s=3),
        'think':p('M-18-6L-6-8M7-13Q13-17 19-12',s=2.8)+e(-3,3)+nose+p('M-3 23Q4 20 10 23',s=2.8),
        'wow':p('M-18-10Q-12-15-6-11M7-11Q13-15 19-10',s=2.6)+e(1)+nose+el(1,24,5,6.500,'#b5372d',2.6)+ck,
        'look':p('M-17-8Q-11-11-6-9M7-9Q12-11 18-8',s=2.6)+e(1,-5)+p('M-4 6C-8 10-6 13-3 13',s=2.4)+p('M-9 21Q-2 26 6 21',s=2.8)+ck}[m]
    if 'g' in x: o+=c(-12,2,9.500,'none',2.6)+c(13,2,9.500,'none',2.6)+p('M-2.500 1H3.500',s=2.6)
    if 'm' in x: o+=p('M-11 17Q-5 11 1 15Q7 11 13 17Q7 20 1 18Q-5 20-11 17Z',hc,2)
    return o
def person(x,y,m='calm',h='s',o='suit',a='#dc3f32',L='',Rr='',s=1,x_='',hc=HR,t=0,f=0,cl=None):
    """上半身の人。原点は首。L と Rr は腕 (ひじx, ひじy, 手x, 手y, 手の形, 手の向き)"""
    col=cl or {'suit':'#9ba1ab','navy':NV,'knit':a,'shirt':W}[o]
    b=p('M-62 150C-64 70-58 36-34 27L-12 18H12L34 27C58 36 64 70 62 150Z',col)
    b+=p('M-9-4V18C-9 26 9 26 9 18V-4Z',SK)
    if o in('suit','navy'):
        b+=p('M-12 18L0 34L12 18L20 26L4 150H-4L-20 26Z',W,2.6)+p('M-5 34H5L3 42L8 92L0 102L-8 92L-3 42Z',a,2.4)+p('M-20 24L-31 48L-20 52L-26 60L-4 112M20 24L31 48L20 52L26 60L4 112',col,2.8)
    elif o=='knit': b+=p('M-14 17Q0 34 14 17L18 24Q0 44-18 24Z',W,2.6)
    else: b+=p('M-13 17L0 32L13 17L20 28L6 42L0 32L-6 42L-20 28Z',W,2.6)+p('M0 42V150',s=2.4)+c(0,62,1.8,K,0)+c(0,86,1.8,K,0)
    def arm(q,sd):
        ex,ey,hx,hy,k,an=q;ang=math.degrees(math.atan2(hx-ex,-(hy-ey)));d=f'M{sd*46} 56Q{ex} {ey} {ex} {ey}L{hx} {hy}'
        return hand(hx,hy,k,ang if an is None else an,f=sd>0)+limb(d,24,col)+p(f'M{hx-10*math.cos(math.radians(ang)):.1f} {hy-10*math.sin(math.radians(ang)):.1f}L{hx+10*math.cos(math.radians(ang)):.1f} {hy+10*math.sin(math.radians(ang)):.1f}',s=6,c=W if o in('suit','navy') else K)
    b+=g(0,-30,1,head(m,h,hc,x_,a),t=t)
    return g(x,y,s,b,arm(L,-1) if L else '',arm(Rr,1) if Rr else '',f=f)
def robot(x,y,a,m='smile',L='',Rr='',s=1,t=0):
    ey={'smile':p('M-17-32Q-12-40-7-32M7-32Q12-40 17-32',s=4,c=a),'dot':c(-12,-33,4.500,a,0)+c(12,-33,4.500,a,0),'busy':p('M-17-36L-8-32L-17-28M17-36L8-32L17-28',s=4,c=a)}[m]
    h=p('M0-62V-74')+c(0,-79,6,a)+r(-44,-44,10,24,a,4)+r(34,-44,10,24,a,4)+r(-36,-64,72,58,W,20)+r(-26,-50,52,32,K,13,0)+ey+p('M-24-56Q-14-60-4-60',s=3,c=LG)
    b=p('M-12-8V6H12V-8Z',GR)+p('M-40 130C-46 60-44 8-24 6H24C44 8 46 60 40 130Z',W)+r(-20,30,40,30,LG,7,2.8)+c(-8,45,4,a,0)+ln('M2 45H12',GR,4)
    def arm(q,sd):
        ex,ey_,hx,hy,*_=q;o=limb(f'M{sd*42} 26L{ex} {ey_}L{hx} {hy}',11,W)+c(ex,ey_,8,LG,2.8)+c(sd*42,26,9,LG,2.8);an=math.degrees(math.atan2(hx-ex,-(hy-ey_)))
        return o+g(hx,hy,1,p('M-9 0C-16-10-12-22-6-26L-3-12H3L6-26C12-22 16-10 9 0Z',a,2.8),t=an)
    return g(x,y,s,b,g(0,0,1,h,t=t),arm(L,-1) if L else '',arm(Rr,1) if Rr else '')
hill=lambda a,h=46,k=0:p(f'M-90 {230-h*.55}Q115 {230-h*(1.35 if k else .9)} 320 {230-h}T730 {230-h*(.5 if k else 1.1)}V300H-90Z',a,0)
wavy=lambda a,y=70:p(f'M-80 {y}Q-30 {y+24} 20 {y}Q70 {y-24} 120 {y}T220 {y}T320 {y}T420 {y}T520 {y}T720 {y}',s=9,c=a)
blob=lambda x,y,s,a:g(x,y,s,p('M-60 10C-74-30-30-62 6-50C44-62 76-24 62 12C70 48 22 60-6 50C-38 62-66 42-60 10Z',a,0))
phone=lambda x,y,*a,w=104,h=190:r(x,y,w,h,K,16,0)+r(x+6,y+6,w-12,h-12,W,11,0)+r(x+w/2-15,y+6,30,8,K,4,0)+J(a)
mon=lambda x,y,w,h,*a:p(f'M{x+w/2-16} {y+h}L{x+w/2-22} {y+h+22}H{x+w/2+22}L{x+w/2+16} {y+h}Z',GR)+p(f'M{x+w/2-44} {y+h+24}H{x+w/2+44}',s=6)+r(x,y,w,h,K,10)+r(x+7,y+7,w-14,h-14,W,4,0)+r(x+7,y+7,w-14,12,LG,3,0)+J(c(x+15+i*8,y+13,2.4,GR,0) for i in range(3))+J(a)
paper=lambda x,y,w,h,*a,t=0:g(x,y,1,p(f'M0 0H{w-18}L{w} 18V{h}H0Z',W)+p(f'M{w-18} 0V18H{w}',LG),*a,t=t)
lines=lambda x,y,n,w,d=14,k=GR,s=5:J(ln(f'M{x} {y+i*d}H{x+w*(1,.8,.92,.66)[i%4]:.0f}',k,s) for i in range(n))
tick=lambda x,y,k,s=5:p(f'M{x-8} {y}L{x-2} {y+7}L{x+10} {y-8}',s=s,c=k)
bub=lambda x,y,w,h,f,d=1:p(f'M{x+10} {y}H{x+w-10}Q{x+w} {y} {x+w} {y+10}V{y+h-10}Q{x+w} {y+h} {x+w-10} {y+h}H{x+(w*.42 if d<0 else w*.78):.0f}L{x+(w*.16 if d<0 else w*.86):.0f} {y+h+16}L{x+(w*.2 if d<0 else w*.58):.0f} {y+h}H{x+10}Q{x} {y+h} {x} {y+h-10}V{y+10}Q{x} {y} {x+10} {y}Z',f)
coin=lambda x,y,q=20,f='#f5c84b':c(x,y,q,f)+tx(x,y+q*.42,'¥',q*1.15)
env=lambda x,y,w,f=W,t=0:g(x,y,w/100,p('M-50-34H50V34H-50Z',f)+p('M-50-32L0 8L50-32'),t=t)
spark=lambda x,y,a,s=1:g(x,y,s,p('M0-20V-9M-18-8L-9-3M18-8L9-3',s=4.500,c=a))
def bars(x,y,hs,a,w=20,q=9): return J(r(x+i*(w+q),y-h,w,h,a if i==len(hs)-1 else LG,2) for i,h in enumerate(hs))
arrow=lambda d,x,y,t,a,s=8:p(d,s=s+6)+g(x,y,1,p('M-9-15L17 0L-9 15Z',a,5),t=t)+p(d,s=s,c=a)
glass=lambda x,y,q,a:limb(f'M{x+q*.72:.0f} {y+q*.72:.0f}L{x+q*1.6:.0f} {y+q*1.6:.0f}',9,a)+c(x,y,q,'#ffffffcc',6)+p(f'M{x-q*.5:.0f} {y-q*.2:.0f}Q{x-q*.3:.0f} {y-q*.6:.0f} {x+q*.1:.0f} {y-q*.6:.0f}',s=4,c=GR)
def cal(x,y,w,h,a,mark=(),n=5,m=3): return r(x,y,w,h,W,8)+p(f'M{x} {y+28}V{y+8}Q{x} {y} {x+8} {y}H{x+w-8}Q{x+w} {y} {x+w} {y+8}V{y+28}Z',a)+J(p(f'M{x+w*q} {y-9}V{y+9}',s=6) for q in(.24,.76))+J(r(x+12+i*(w-24)/n,y+38+j*(h-46)/m,(w-24)/n-6,(h-46)/m-7,a if (i,j) in mark else LG,3,0) for i in range(n) for j in range(m))
house=lambda x,y,s,a:g(x,y,s,r(-44,-58,88,58,W,2),p('M-58-54L0-104L58-54Z',a),r(-12,-34,24,34,LG,2),r(-36,-46,16,16,'#cfe3f5',2,2.6),r(20,-46,16,16,'#cfe3f5',2,2.6))
star=lambda x,y,s,f:g(x,y,s,p('M0-20L6-7L20-5L10 5L13 20L0 12L-13 20L-10 5L-20-5L-6-7Z',f,2.8))
cloudq=lambda x,y,a:g(x,y,1,p('M-44 14C-60 6-54-20-34-18C-28-40 8-42 18-24C40-32 58-8 44 8C44 26 16 30 4 22C-12 34-38 28-44 14Z',W),tx(2,14,'?',36,a),c(-44,38,7,W,2.8),c(-58,54,4,W,2.6))
desk=lambda a,y=196:r(-10,y,660,60,a,0,0)+p(f'M-10 {y}H650')
lap=lambda x,y,a,s=1:g(x,y,s,p('M-46-58H46L52 0H-52Z',LG),p('M-66 0H66L60 10H-60Z',GR),c(0,-30,7,a,0))
# ---- 場面。A 主な色、B うすい色、C 中間の色、v 人の組み合わせ
PP=[dict(h='s'),dict(h='bob'),dict(h='p',x_='g'),dict(h='c'),dict(h='bun',hc='#5b4238'),dict(h='b',x_='m'),dict(h='long',hc='#5b4238')]
q=lambda v,i=0:PP[(v+i*2)%len(PP)]
def S(k,a,v=0):
    A,B,C=AC[a];M=dict(a=A if a!='y' else '#d99a14')
    P1=lambda x,y,m,i=0,o='suit',**z:person(x,y,m,o=o,**{**M,**q(v,i),**z})
    return {
    'ai':lambda:blob(320,120,2.1,B)+cal(420,44,130,104,A,((0,0),(1,1),(2,1),(3,2)))+robot(230,108,A,L=(-74,56,-92,4),Rr=(72,66,92,30),t=-6)+P1(360,116,'happy',Rr=(74,66,82,16,'t',0))+hill(A,26)+spark(140,66,A),
    'numbers':lambda:blob(330,110,2.2,B)+mon(210,8,220,136,bars(238,128,(22,34,50,40,74),A,24,10)+p('M236 58L276 46L310 62L350 40L402 60',s=5))+P1(126,120,'think',L=(-66,78,-20,2,'f',30),Rr=(62,96,94,70,'p',60))+glass(488,86,38,A)+hill(A,24),
    'leak':lambda:hill(B,120)+p('M210 22H430L352 118V168L288 190V118Z',W)+p('M233 50H407L352 118H288Z',C,0)+p('M210 22H430L352 118V168L288 190V118Z')+J(c(x,y,8,A,2.8) for x,y in((236,120),(216,150),(238,178),(408,124),(428,156)))+p('M262 86L246 104M378 86L394 104',s=5,c=A)+P1(110,122,'shock',L=(-74,20,-30,-24,'o',28),Rr=(74,20,30,-24,'o',-28))+P1(528,122,'worry',1,o='navy',L=(-72,70,-92,26,'p',-50))+hill(A,18),
    'duo':lambda:blob(190,120,1.7,B)+blob(450,120,1.7,LG)+P1(190,116,'happy',L=(-74,76,-88,34,'o',-10))+P1(450,116,'calm',2,o='shirt',Rr=(70,86,20,104,'f',-60))+lap(452,216,A,1.1)+c(320,96,34,A)+tx(320,107,'?',34,W)+bars(76,120,(18,34,54),A,18,7)+g(560,74,1,c(0,0,24,LG),c(0,0,9,W),J(g(0,0,1,r(-5,-33,10,11,LG,2,2.8),t=i*45) for i in range(8)))+hill(A,16),
    'job':lambda:blob(330,112,2,B)+paper(384,18,136,180,r(16,18,40,46,B,4,2.8),g(36,48,.5,head('calm','s')),lines(70,28,3,46),lines(18,86,5,98,18),t=6)+P1(232,118,'think',L=(-68,72,-26,8,'f',24),Rr=(80,80,132,62,'p',72),o='navy')+glass(130,80,32,A)+hill(A,22),
    'before':lambda:blob(130,122,1.7,LG)+blob(470,118,1.9,B)+P1(120,122,'worry',L=(-70,72,-24,6,'f',24))+P1(446,118,'happy',1,L=(-76,30,-84,-34,'f',0),Rr=(76,30,84,-34,'f',0))+bars(208,196,(64,48,30),GR,20,8)+bars(552,196,(28,54,92),A,20,8)+c(304,96,28,W)+p('M294 83L310 96L294 109',s=7,c=A)+hill(A,16),
    'news':lambda:hill(B,130,1)+g(230,96,1.25,p('M-46-20L38-56V58L-46 24Z',A)+r(-70,-20,24,44,W,5)+p('M-42 26L-32 62H-12L-20 32Z',C)+p('M38-56Q58 0 38 58',W))+P1(118,126,'happy',Rr=(66,84,52,58,'f',20))+J(g(x,y,1,r(-36,-23,72,46,W,6),r(-28,-15,22,30,k,3,0),lines(2,-9,3,24,9,GR,4),t=t) for x,y,t,k in((388,50,-8,C),(490,38,7,A),(420,124,5,A),(532,112,-7,C)))+hill(A,18),
    'money':lambda:blob(320,116,2.1,B)+P1(320,118,'think',x_='g',L=(-74,70,-96,34,'o',-30),Rr=(68,72,24,8,'f',-24),h='p')+J(coin(150,204-i*17,26) for i in range(5))+J(coin(500,204-i*17,26) for i in range(2))+coin(212,58,22)+cloudq(456,56,A)+hill(A,16),
    'reach':lambda:g(320,112,1,*(p(f'M0 0L{x} {y}',s=5,c=C) for x,y in((-190,-60),(-200,50),(190,-62),(200,48))))+blob(320,112,1.5,B)+robot(320,112,A,'dot',L=(-70,40,-104,18),Rr=(70,40,104,18))+J(c(x,y,34,W)+i for x,y,i in((130,52,p('M118 38L146 52L118 66Z',A,2.8)),(120,162,env(120,162,40)),(510,50,glass(506,46,13,A)),(520,160,p('M520 184C500 158 502 140 520 140C538 140 540 158 520 184Z',A,2.8)+c(520,156,6,W,2.4))))+hill(A,18),
    'interview':lambda:blob(320,108,2.3,B)+P1(196,120,'look',f=1,L=(-70,84,-96,66,'f',-40))+P1(452,120,'happy',1,o='knit',Rr=(76,70,96,20,'o',16))+g(272,170,1,limb('M0 0L18-24',8,K),c(24,-34,13,A))+bub(244,10,74,48,W,-1)+tx(281,46,'?',34,M['a'])+bub(326,2,86,46,A,1)+lines(339,19,2,58,14,W)+hill(A,16),
    'case':lambda:blob(326,110,2.2,B)+paper(248,12,150,190,r(16,18,118,64,C,4,2.8),g(75,72,.62,head('happy','bob')),lines(18,104,5,114,18),t=-3)+P1(130,120,'happy',Rr=(80,60,106,16,'p',40))+P1(520,120,'wow',1,o='navy',L=(-74,82,-50,34,'o',20))+star(424,44,1.1,'#f5c84b')+star(454,80,.7,'#f5c84b')+hill(A,18),
    'cards':lambda:hill(B,130)+J(g(x,y,1.1,r(-44,-27,88,54,W,5),r(-34,-16,22,26,k,3,0),lines(-4,-11,3,34,10,GR,4),t=t) for x,y,t,k in((96,150,-16,C),(168,176,8,A),(116,196,-4,C),(512,176,14,C),(560,146,-10,A)))+P1(320,116,'worry',L=(-76,40,-86,-18,'f',-4),Rr=(76,40,86,-18,'f',4))+g(226,58,1.1,r(-44,-27,88,54,W,5),r(-34,-16,22,26,A,3,0),lines(-4,-11,3,34,10,GR,4),t=-12)+g(414,58,1.1,r(-44,-27,88,54,W,5),r(-34,-16,22,26,C,3,0),lines(-4,-11,3,34,10,GR,4),t=12)+hill(A,20),
    'fork':lambda:blob(330,112,2.1,B)+p('M328 224V14',s=20)+p('M328 224V14',s=13,c='#d9b48a')+p('M300 26H458L484 48L458 70H300Z',A)+lines(320,48,1,110,1,W,7)+p('M356 86H200L174 108L200 130H356Z',W)+lines(206,108,1,130,1,GR,7)+P1(118,124,'think',L=(-70,74,-26,8,'f',24))+P1(530,124,'worry',1,o='knit',L=(-70,70,-92,24,'o',-20))+hill(A,18),
    'follow':lambda:wavy(B,62)+env(170,66,104,W,-8)+c(218,38,17,A)+tx(218,46,'3',22,W)+p('M250 62Q330 20 400 58',s=4,c=C,x=' stroke-dasharray="3 12"')+P1(320,124,'worry',L=(-72,84,-30,108,'f',50),Rr=(72,84,30,108,'f',-50))+phone(276,176,w=88,h=120)+cal(440,56,128,104,A,((0,0),(3,0),(4,2)))+hill(A,18),
    'start':lambda:blob(320,116,2.2,B)+cal(72,30,146,130,A,((0,0),(0,1),(0,2)))+P1(320,120,'shock' if v%2 else 'worry',L=(-74,22,-32,-26,'o',30),Rr=(74,22,32,-26,'o',-30))+paper(436,46,74,92,lines(12,26,4,48),t=10)+paper(500,80,74,92,lines(12,26,4,48),t=-8)+hill(A,20),
    'month':lambda:blob(330,112,2.1,B)+r(300,10,210,136,W,6)+p('M326 120L372 92L410 104L478 42',s=7,c=A)+lines(324,34,2,70)+p('M405 146V200M405 146L370 206M405 146L440 206',s=5)+P1(196,118,'happy',o='navy',Rr=(78,46,128,8,'p',50))+hill(A,18),
    'ask':lambda:blob(320,116,2.1,B)+P1(320,118,'think',x_='gm',h='b',L=(-72,82,-34,104,'f',50),Rr=(66,72,22,10,'f',-22))+J(bub(x,y,62,46,k,d)+tx(x+31,y+34,str(i+1),28,W if k==A else K) for i,(x,y,k,d) in enumerate(((60,76,W,1),(118,14,A,1),(196,-20,W,1),(420,8,A,-1),(498,66,W,-1))))+hill(A,18),
    'line':lambda:blob(180,120,1.9,B)+blob(462,120,1.9,B)+p('M320-6V236',s=6,c=A,x=' stroke-dasharray="4 16"')+robot(196,114,A,'smile',L=(-72,70,-96,40),Rr=(68,72,56,34))+paper(236,92,60,76,lines(10,24,3,38,13),t=8)+P1(450,120,'calm',o='navy',L=(-78,60,-104,10,'o',-6))+hill(A,16),
    'influ':lambda:blob(330,112,2.2,B)+phone(254,10,r(268,34,76,76,B,6,0),g(306,96,.75,head('happy','bob')),lines(268,128,3,74,14),w=104,h=230)+J(g(x,y,s,p('M0 24C-34 2-26-20-11-20C-3-20 0-13 0-10C0-13 3-20 11-20C26-20 34 2 0 24Z',k)) for x,y,s,k in((394,46,1.1,A),(436,84,.7,C),(212,60,.8,C)))+P1(128,124,'think',L=(-68,74,-24,8,'f',24))+P1(520,122,'happy',1,o='knit',L=(-74,40,-90,-14,'f',-10))+hill(A,16),
    'find':lambda:blob(326,112,2.2,B)+mon(214,6,212,142,r(238,38,164,22,W,11,2.8),c(252,49,5,A,0),J(lines(240,80+i*20,1,(140,110,126)[i],1,(GR,GR,GR)[i],7) for i in range(3)))+P1(110,122,'wow',Rr=(74,74,96,30,'o',10))+robot(528,112,A,'dot',L=(-62,60,-84,20),Rr=(60,74,40,104))+hill(A,18),
    'world':lambda:blob(320,112,2.2,B)+c(320,112,86,'#cfe3f5')+p('M262 60Q300 40 318 66Q340 78 312 100Q300 130 276 118Q250 100 262 60ZM352 124Q392 108 396 134Q380 178 352 184Q336 150 352 124Z',C)+p('M330 36Q352 46 372 44',s=3)+g(404,60,1.2,p('M0 40Q-28 8-28-8A28 28 0 0 1 28-8Q28 8 0 40Z',A),c(0,-8,10,W))+P1(156,122,'look',f=1,L=(-76,70,-100,30,'p',-40))+r(494,110,90,80,'#e3c29a',3)+p('M494 136H584M539 110V136')+hill(A,18),
    'hand':lambda:blob(320,112,2.2,B)+P1(184,118,'calm',o='navy',Rr=(74,92,104,72,'o',74))+P1(456,118,'happy',1,o='knit',L=(-74,92,-104,72,'o',-74))+paper(284,64,76,98,lines(12,28,4,48,16),t=-4)+tick(330,146,A,7)+spark(322,46,A)+hill(A,20),
    'result':lambda:blob(320,112,2.2,B)+phone(92,20,r(106,44,72,64,C,5,0),p('M130 60L156 76L130 92Z',W,0),lines(106,126,4,70,14),w=100,h=230)+P1(320,120,'look',x_='g',Rr=(74,74,94,40,'p',40))+r(424,16,172,124,W,6)+bars(446,126,(24,40,34,62,84),A,20,8)+hill(A,18),
    'read':lambda:blob(320,112,2.2,B)+mon(330,8,216,140,*(ln(f'M{354} {48+i*22}H{354+w}',k,9) for i,(w,k) in enumerate(((160,A),(84,GR),(62,GR),(48,GR)))))+P1(204,120,'wow',Rr=(74,74,96,38,'o',14))+J(paper(66+i*8,150-i*13,72,30) for i in range(4))+hill(A,18),
    'trade':lambda:blob(320,112,2.2,B)+P1(176,120,'calm',o='navy',Rr=(74,86,110,84,'o',86))+P1(464,120,'calm',1,L=(-74,86,-110,84,'o',-86),hc='#b98a4d')+r(278,120,84,70,'#e3c29a',3)+p('M278 144H362M320 120V144')+bub(230,14,74,46,W,-1)+tx(267,49,'?',32,M['a'])+bub(338,22,70,44,A,1)+tx(373,54,'10',24,W)+hill(A,18),
    'clock':lambda:wavy(B,80)+c(196,96,64,W,4)+c(196,96,52,B,0)+p('M196 60V96L222 112',s=6)+c(196,96,5,A,0)+P1(360,120,'happy',L=(-70,84,-28,100,'f',50),Rr=(76,40,88,-18,'p',4))+J(ln(f'M{90-i*10} {70+i*24}H{116-i*4}',C,6) for i in range(3))+env(510,78,90,W,8)+tick(546,52,A,8)+hill(A,20),
    'house':lambda:hill(B,120,1)+house(170,196,1.35,A)+P1(370,120,'happy',o='knit',cl='#8fa7c9',L=(-74,80,-96,42,'o',-20),Rr=(70,86,30,104,'f',-50))+paper(470,64,84,106,lines(14,28,4,54,16),t=7)+coin(556,170,24)+hill(A,18),
    'build':lambda:hill(B,120)+p('M96 200V40H214M96 62L130 40M190 40V84',s=9)+r(176,84,28,22,A,3)+r(300,70,120,130,W,2)+J(r(316+i*34,86+j*36,22,22,'#cfe3f5',2,2.6) for i in range(3) for j in range(3))+P1(520,122,'happy',o='shirt',L=(-74,66,-94,18,'p',-30))+g(520,62,1,p('M-34 6C-34-34 34-34 34 6Z','#f5c84b'),p('M-42 7H42',s=6))+hill(A,18),
    'film':lambda:blob(320,112,2.2,B)+P1(210,122,'look',f=1,L=(-72,80,-92,52,'f',-30))+g(334,96,1,r(-54,-32,92,62,K,8),r(38,-18,26,34,GR,4),c(-8,-1,20,LG),c(-8,-1,10,A,2.8),r(-44,-50,34,18,LG,4),p('M-10 30L-34 116M-6 30L22 116',s=5))+P1(500,122,'happy',1,o='knit',Rr=(76,52,88,4,'o',6))+hill(A,18),
    'plant':lambda:hill(B,120)+p('M70 196V100L118 70V100L166 70V100L214 70V196Z',W)+p('M222 196L230 40H258L266 196Z',A)+p('M250 24C236 6 264-6 278 6C300 0 306 24 286 28',W)+J(r(88+i*42,130,24,20,'#cfe3f5',2,2.6) for i in range(3))+P1(380,120,'happy',o='shirt',cl='#8fa7c9',Rr=(76,72,98,28,'t',0))+g(530,120,1.2,c(0,0,30,LG),c(0,0,11,W),J(g(0,0,1,r(-6,-41,12,13,LG,2,2.8),t=i*45) for i in range(8)))+hill(A,18),
    'inn':lambda:hill(B,120,1)+p('M50 84Q120 74 170 26Q220 74 290 84V98H50Z',NV)+r(76,98,188,100,W,2)+r(134,116,72,40,A,2)+p('M170 116V156',s=3,c=W)+r(92,114,26,26,'#fdf0cc',2,2.6)+r(222,114,26,26,'#fdf0cc',2,2.6)+P1(396,122,'happy',o='knit',h='bun',hc=HR,L=(-70,88,-24,104,'f',55),Rr=(70,88,24,104,'f',-55))+phone(490,40,r(502,64,64,40,C,4,0),lines(502,122,2,60),r(502,146,64,20,A,8,0),w=88,h=200)+hill(A,18),
    'car':lambda:hill(B,120)+p('M70 176V138L112 128L142 86H246L290 128L322 138V176Z',A)+p('M134 126L154 98H190V126ZM202 98H238L264 126H202Z','#dcebf7')+J(c(x,178,24,K)+c(x,178,10,LG,0) for x in(130,262))+P1(430,120,'happy',o='navy',cl='#5f7ba6',L=(-74,70,-90,24,'t',0))+cal(510,46,104,92,A,((2,1),))+hill(A,14),
    'grow':lambda:hill(B,120)+J(r(330+i*62,184-i*36,62,60+i*36,(LG,C,A)[i],2) for i in range(3))+p('M486 112V48M486 48L522 60L486 74',A)+P1(180,120,'happy',o='navy',Rr=(78,56,118,22,'o',50))+P1(361,122,'calm',1,o='knit',s=.62)+hill(A,16),
    'sheet':lambda:blob(320,112,2.2,B)+paper(250,8,150,210,*(r(18,28+i*36,20,20,W,3,2.8)+(tick(28,38+i*36,A,5) if i<3 else '')+ln(f'M52 {38+i*36}H{(128,112,124,104)[i]}',GR,6) for i in range(4)))+P1(150,122,'look' if v%2 else 'happy',f=v%2,Rr=(76,76,100,50,'p',60) if not v%2 else '',L=(-76,76,-100,50,'p',-60) if v%2 else '')+g(478,124,1.25,p('M-8-70L8-70L8 44L0 62L-8 44Z',A),p('M-8-54H8M-8 44H8'),t=24)+hill(A,18),
    'start2':lambda:blob(320,112,2.2,B)+P1(320,118,'wow',x_='g',L=(-74,70,-96,34,'o',-20),Rr=(74,70,96,34,'o',20))+J(c(x,y,31,W)+i for x,y,i in((120,150,glass(115,145,12,A)),(150,62,env(150,62,36)),(490,62,p('M480 48L506 62L480 76Z',A,2.8)),(522,150,p('M522 176C500 148 502 128 522 128C542 128 544 148 522 176Z',A,2.8)+c(522,144,6,W,2.4)),(234,26,p('M218 34L232 20L242 28L252 14',s=5,c=A)),(406,26,p('M406 40C384 24 392 10 400 12Q406 14 406 18Q406 14 412 12C420 10 428 24 406 40Z',A,2.6))))+hill(A,18),
    'setup':lambda:blob(330,112,2.2,B)+mon(250,8,240,146,*(r(268,38+i*26,16,16,A if i<3 else W,3,2.8)+(p(f'M272 {46+i*26}L276 {50+i*26}L282 {42+i*26}',s=3,c=W) if i<3 else '')+ln(f'M296 {46+i*26}H{(420,392,408,380)[i]}',GR,7) for i in range(4)),r(424,112,46,22,A,6,2.8))+P1(140,120,'happy' if v%4 else 'look',Rr=(76,74,102,40,'p',44),L=(-72,82,-94,54,'o',-20))+g(556,96,1.2,c(0,0,25,LG),c(0,0,9,W),J(g(0,0,1,r(-5,-34,10,11,LG,2,2.8),t=i*45) for i in range(8)))+hill(A,18),
    'talkai':lambda:blob(320,112,2.2,B)+robot(196,112,A,'smile',L=(-74,40,-88,-4),Rr=(68,72,88,40))+P1(452,120,'happy',L=(-72,82,-94,54,'f',-30))+bub(262,8,120,52,A,1)+lines(280,28,2,84,15,W)+lap(330,206,A,.9)+hill(A,18),
    }[k]()
SC={}
for l in '''hiring-japan job r 4|company-setup build b 1|llc-kk fork g 5|startup-visa world y 2|japan-rules sheet b 5|collaboration hand b 4|alliance trade g 3|business-ma house b 4
sme-digital grow b 2|ads-checklist sheet r 3|account-access hand y 1|conversion-tag result b 3|ga4 numbers g 2|search-console find b 5|google-business house r 2|glossary ask g 1
marketing-toha interview b 5|digital-marketing start2 r 2|online-marketing world g 4|geo-llmo talkai b 0|tiktok-shop film r 1|influencer-marketing influ y 0|google-ads find g 1|meta-ads influ b 1|tiktok-ads result r 1|x-ads news b 0|google-ads-setup setup g 2|meta-ads-setup setup b 6|tiktok-ads-setup film r 6|x-ads-setup setup y 3
ai-shikumi ai r 0|ads-numbers numbers b 1|lead-leak leak g 0|fdm-fde duo r 0|fdm-jobs job y 1|genba-cases before r 3|ads-2026 news b 4|target-cpa money y 2|pmax-start reach b 0|customer-interview interview g 1|case-study-making case g 6|after-exhibition cards r 0
where-to-ask fork b 0|estimate-followup follow r 0|first-30-days start y 1|first-month month r 6|five-questions ask b 5|ai-reply line b 3|influencer influ r 2|ai-search find b 0|japan-test world r 6|handover hand r 0|after-influencer result g 4|search-record read y 0|distributor-questions trade b 0
aio-aeo-llmo talkai g 1|fdm-cost money r 2|fdm-companies fork g 3|inquiry-response clock r 1|fdm-handover hand b 2|reform-followup house y 0|construction-direct-orders build b 3|staffing-application-response follow g 1|video-production-orders film r 0|factory-inquiry plant b 3|ryokan-direct-booking inn r 4|vacant-house-consultation house g 6|car-inspection-repeat car r 0|fdm-work-example month b 2|abm-pmf fork y 4|btob-strategy sheet g 0|web-ad-types reach y 0|sns-marketing influ b 3|first-3-months start r 0|inhouse-marketing grow g 0|agency-not-working numbers r 0|hp-no-inquiry leak b 1|ai-gyomu ai g 3|new-service grow y 4|before-hiring-marketer job b 0|external-cmo month g 0|cmo-vs-agency ask y 5
growth-checklist sheet r 0|fdm-guide duo b 1|btob-strategy-sheet sheet b 1|hp-checklist read g 1|marketing-3months grow b 6|ai-task-sheet line g 0|media-guide news r 1|ai-search-guide find y 3|japan-entry-guide world b 0'''.replace('\n','|').split('|'):
    i,k,a,v=l.split();SC[i]=(k,a,int(v))
def draw(i):
    k,a,v=SC[i];s=S(k,a,v)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 230"><g transform="translate(51.2 36.8) scale(.84)">{s}</g></svg>'
if __name__=='__main__':
    for i in SC: open(f'img/cv-{i}.svg','w').write(draw(i))
    print('cv',len(SC))
