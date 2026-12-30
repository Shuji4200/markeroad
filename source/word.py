"""「MARKETING ROAD」のロゴ。AとRの足を、奥へ続く道にする。 python3 word.py
-> img/logo.svg（日本語版）、img/logo-japan.svg（外国語版。右に縦書きのJAPAN）、img/logo-mr.svg と img/logo-mr-japan.svg（MRの印の案）"""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as I
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from mark import dog,R,N
C={}
def line(t,x,y,cap,wg=900,wd=125,ls=0):
    """高さcapの文字を、左端x、下端yに置く。(path, 右端)"""
    if (wg,wd) not in C:C[wg,wd]=I(TTFont('fonts/archivo.woff2'),dict(wght=wg,wdth=wd))
    f=C[wg,wd];g=f.getGlyphSet();m=f.getBestCmap();s=cap/f['OS/2'].sCapHeight;o='';e=x
    for i,c in enumerate(t):
        b=BoundsPen(g);g[m[ord(c)]].draw(b)
        if not i:x-=b.bounds[0]*s
        q=SVGPathPen(g,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));g[m[ord(c)]].draw(TransformPen(q,(s,0,0,-s,x,y)));o+=q.getCommands();e=x+b.bounds[2]*s;x+=g[m[ord(c)]].width*s+ls
    return o,e
def road(x0,x1,y0,y1,c,d='#fff'):
    w=x1-x0;m=(x0+x1)/2;t=w*.13;h=y1-y0;k=lambda a:(.016+.05*a)*w
    return f'<path d="M{m-t:.1f} {y0}H{m+t:.1f}L{x1:.1f} {y1}H{x0:.1f}Z" fill="{c}"/>'+J(f'<path d="M{m-k(a):.1f} {y0+a*h:.1f}H{m+k(a):.1f}L{m+k(b):.1f} {y0+b*h:.1f}H{m-k(b):.1f}Z" fill="{d}"/>' for a,b in((.16,.30),(.41,.61),(.75,1)))
J=''.join
def name(x,jp=0,ink=N):
    a,e=line('RO',x,96,50,ls=1);b,e2=line('D',e+1.5+56+2.7,96,50)
    _,w=line('MARKETING',0,0,20,800);t,_=line('MARKETING',x,34,20*(e2-x)/w,800)
    o=f'<path d="{t}{a}{b}" fill="{ink}"/>'+road(e+1.5,e+57.5,46,96,R)
    if jp:
        y0=34-20*(e2-x)/w;L=96-y0;_,n=line('JAPAN',0,0,13,800);j,_=line('JAPAN',0,0,13,800,ls=(L-n)/4)
        o+=f'<path transform="translate({e2+9:.1f} {y0:.1f}) rotate(90)" d="{j}" fill="{R}"/>';e2+=23
    return o,e2
def mr(ink=N):
    return f'<g transform="translate(18 9) scale(.87) skewX(-9)"><path d="M0 100V0H25L52 47L79 0H132C160 0 172 14 172 33C172 50 161 62 143 65H104V100H79V42L52 88L25 42V100ZM104 22V44H130C141 44 146 40 146 33S141 22 130 22Z" fill="{ink}" fill-rule="evenodd"/><path d="M112 65H140L192 100H132Z" fill="{R}"/><path d="M127.500 69H130.500L137 76H132.500ZM136 80H141L149.500 88H143ZM147 91.500H153L163 100H154Z" fill="#fff"/></g>'
def logo(m,jp=0,ink=N):
    b,e=name(196 if m else 112,jp,ink)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 6 {e+1:.0f} 94" width="{e+1:.0f}" height="94">'+(mr(ink) if m else f'<g transform="translate(-2 .8) scale(.52)">{dog(True)}</g>')+b+'</svg>'
if __name__=='__main__':
    for f,a in {'logo':(0,0),'logo-japan':(0,1),'logo-mr':(1,0),'logo-mr-japan':(1,1)}.items():
        s=logo(*a);open(f'img/{f}.svg','w').write(s);print(f,len(s),s[45:110])
