"""SNSで出る絵。 python3 og.py -> img/og.png（日本語）, img/og-en.png（外国語）"""
import subprocess
from word import logo
L=[logo(0),logo(0,1)]
css="*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#efefe9;position:relative;color:#17181a;overflow:hidden}.t{position:absolute;inset:0 0 auto;text-align:center;padding-top:92px}.b{display:flex;gap:30px;justify-content:center;align-items:center}svg{width:620px;height:auto}img{position:absolute;left:0;bottom:0;width:1200px}"
def pg(b): return f'<!DOCTYPE html><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,850&family=Barlow:wght@600;700&family=Zen+Kaku+Gothic+New:wght@700;900&display=swap"><style>{css}</style><img src="img/ba.svg" style="width:600px"><img src="img/bb.svg" style="width:600px;left:600px"><div class=t>{b}</div>'
open('_og1.html','w').write(pg(f'<div class=b>{L[0]}</div><p style="font:900 46px Zen Kaku Gothic New;margin-top:34px">マーケの道筋</p><p style="font:700 32px Zen Kaku Gothic New;margin-top:14px">マーケティングを、道順で学ぶ</p>'))
open('_og2.html','w').write(pg(f'<div class=b>{L[1]}</div><p style="font:700 42px Barlow;margin-top:52px">Doing business in Japan, step by step</p>'))
js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [f,o] of [['_og1','og'],['_og2','og-en']]){const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:'img/'+o+'.png'})}await b.close()})()"
subprocess.run(['node','-e',js],check=True);subprocess.run('rm _og1.html _og2.html',shell=True)
