import sys
from PIL import Image
f,o,k,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
m=Image.open(f+'.png').convert('RGB');W,H=m.size;n=min(k,-(-H//h));s=Image.new('RGB',(n*(W+20),h),'#0a0')
for i in range(n): s.paste(m.crop((0,i*h,W,min(H,(i+1)*h))),(i*(W+20),0))
s.thumbnail((3600,1800));s.save(o+'.png');print(s.size,H)
