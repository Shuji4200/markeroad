"""ファビコン。道で書いたMの字。 python3 icon.py -> img/icon.svg, img/apple-touch-icon.png, img/favicon.ico"""
import subprocess,struct
W='M10 31V13.500Q10 9 13 12L20 20 27 12Q30 9 30 13.500V31'
def svg(rx,dash=True,red=True,css=""): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">{css}<rect width="40" height="40" rx="{rx}" fill="#0b1423"/><g fill="none" stroke-linejoin="round"><path d="{W}" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><path class="d" d="{W}" stroke="{"#d63c30" if red else "#fff"}" stroke-width="{1.9 if dash else 2.4}"{" stroke-dasharray=\"4 2.600\"" if dash else ""}/></g></svg>'
open('img/icon.svg','w').write(svg(9,css='<style>@media(max-width:48px){.d{stroke-dasharray:none;stroke-width:2.4px}}</style>'))
open('/tmp/i180.svg','w').write(svg(0));open('/tmp/i16.svg','w').write(svg(9,False,False));open('/tmp/i32.svg','w').write(svg(9,False))
js="""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();for(const [f,n,o] of [['/tmp/i180.svg',180,'img/apple-touch-icon.png'],['/tmp/i32.svg',32,'/tmp/i32.png'],['/tmp/i16.svg',16,'/tmp/i16.png'],['img/icon.svg',512,'/tmp/i512.png']]){const p=await b.newPage({viewport:{width:n,height:n}});await p.setContent('<style>*{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+fs.readFileSync(f,'utf8'));await p.screenshot({path:o,omitBackground:true})}await b.close()})()"""
subprocess.run(['node','-e',js],check=True)
l=[open(f'/tmp/i{n}.png','rb').read() for n in (16,32)];o=6+16*2;h=struct.pack('<HHH',0,1,2)
for n,d in zip((16,32),l): h+=struct.pack('<BBBBHHII',n,n,0,0,1,32,len(d),o);o+=len(d)
open('img/favicon.ico','wb').write(h+b''.join(l))
