"""ファビコン。柴犬の印（mark.py）。 python3 icon.py -> img/icon.svg, img/apple-touch-icon.png, img/favicon.ico"""
import subprocess,struct
from mark import svg
open('img/icon.svg','w').write(svg(small=True))
open('/tmp/i180.svg','w').write(svg(vb='-22 -22 244 244').replace('<path','<rect x="-22" y="-22" width="244" height="244" fill="#fbe6e2"/><path',1))
js="""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();for(const [f,n,o] of [['/tmp/i180.svg',180,'img/apple-touch-icon.png'],['img/icon.svg',32,'/tmp/i32.png'],['img/icon.svg',16,'/tmp/i16.png']]){const p=await b.newPage({viewport:{width:n,height:n}});await p.setContent('<style>*{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+fs.readFileSync(f,'utf8'));await p.screenshot({path:o,omitBackground:true})}await b.close()})()"""
subprocess.run(['node','-e',js],check=True)
l=[open(f'/tmp/i{n}.png','rb').read() for n in (16,32)];o=6+16*2;h=struct.pack('<HHH',0,1,2)
for n,d in zip((16,32),l): h+=struct.pack('<BBBBHHII',n,n,0,0,1,32,len(d),o);o+=len(d)
open('img/favicon.ico','wb').write(h+b''.join(l))
