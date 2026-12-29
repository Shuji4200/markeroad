"""線で描いた街。トップと下の階層の頭の背景に使う。毎回同じ形になる。"""
import random,urllib.parse as U
SAFE=" =:/()'"
def svg(c,w=1400,h=360,seed=7):
    r=random.Random(seed);p=[];x=0
    while x<w-20:
        b=min(r.choice([44,56,70,86,104]),w-x);t=r.choice([.28,.36,.44,.55,.7,.86] if b<90 else [.24,.32,.42])*h;y=h-t
        p.append(f'M{x} {h}V{y:.0f}H{x+b}V{h}');k=r.choice([12,15,19])
        p+= [f'M{x+7} {v}H{x+b-7}' for v in range(int(y)+12,h-6,k)] if r.random()<.62 else [f'M{v} {y+9:.0f}V{h}' for v in range(x+9,x+b-4,k)]
        x+=b+r.choice([0,6,14,24])
    # 奥へのびる道の線
    p+=[f'M0 {h-1}H{w}',f'M0 {h-26}Q{w//2} {h-54} {w} {h-20}']
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><path d='{''.join(p)}' fill='none' stroke='{c}' stroke-width='1' opacity='.62'/></svg>"
css=lambda:'\n:root{'+''.join(f'--{n}:url("data:image/svg+xml,{U.quote(svg(c),safe=SAFE)}");' for n,c in(('sky','#dc3f32'),('skw','#ffffff')))+'}\n'
