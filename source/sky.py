"""背景の線画の街（img/sky.svg）。赤い細い線のビル。python3 sky.py でつくり直す"""
import random
R=random.Random(7);x=0;o=[]
while x<1600:
    w=R.choice([38,46,54,62,74]);h=R.choice([90,120,150,170,200,240,290]);y=320-h
    o.append(f'M{x} 320V{y}H{x+w}V320')
    k=R.choice([0,1,1,2])
    if k==1: o+=[f'M{x+7} {yy}H{x+w-7}' for yy in range(y+14,312,13)]
    if k==2: o+=[f'M{x+w*j/4:g} {y+10}V314' for j in (1,2,3)]
    if R.random()<.2: o.append(f'M{x+w/2:g} {y}V{y-26}')
    x+=w+R.choice([4,8,8,14])
open('img/sky.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 320" width="1600" height="320"><path d="{"".join(o)}M0 300Q400 262 800 288T1600 270" fill="none" stroke="#dc3f32" stroke-width="1"/></svg>')
