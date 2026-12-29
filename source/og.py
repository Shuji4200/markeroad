"""SNSで出る絵。 python3 og.py -> img/og.png（日本語）, img/og-en.png（外国語）"""
import subprocess
from mark import svg
L=svg()
css="*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:#fbe6e2;position:relative;color:#17181a;overflow:hidden}.t{position:absolute;inset:0 0 auto;text-align:center;padding-top:88px}.b{display:flex;gap:30px;justify-content:center;align-items:center}svg{width:128px}img{position:absolute;left:0;bottom:0;width:1200px}"
def pg(b): return f'<!DOCTYPE html><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,850&family=Barlow:wght@600;700&family=Zen+Kaku+Gothic+New:wght@700;900&display=swap"><style>{css}</style><img src="img/ba.svg" style="width:600px"><img src="img/bb.svg" style="width:600px;left:600px"><div class=t>{b}</div>'
open('_og1.html','w').write(pg(f'<div class=b>{L}<b style="font:900 92px/1.1 Zen Kaku Gothic New">マーケの道筋</b></div><p style="font:600 34px Barlow;color:#c0352a;letter-spacing:.06em;margin-top:18px">MARKETING ROAD JAPAN</p><p style="font:700 36px Zen Kaku Gothic New;margin-top:26px">マーケティングを、道順で学ぶ。</p>'))
open('_og2.html','w').write(pg(f'<div class=b>{L}<b style="font:850 74px/1.05 Archivo;font-stretch:112%;text-align:left">MARKETING ROAD<br>JAPAN</b></div><p style="font:600 38px Barlow;margin-top:44px">Will it sell in Japan? Find out first.</p>'))
js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const [f,o] of [['_og1','og'],['_og2','og-en']]){const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:'img/'+o+'.png'})}await b.close()})()"
subprocess.run(['node','-e',js],check=True);subprocess.run('rm _og1.html _og2.html',shell=True)
