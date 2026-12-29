from PIL import Image
for n in 'dm':
  a=[Image.open(f'e-{n}-{p}.png') for p in ('en','en-where-to-ask','en-articles','top')]
  o=Image.new('RGB',(sum(x.width+10 for x in a),a[0].height),'grey');x=0
  for i in a:o.paste(i,(x,0));x+=i.width+10
  if n=='d':o.thumbnail((2600,2000))
  o.save(f'e-{n}.png')
i=Image.open('e-full.png').convert('RGB');print(i.size);i.thumbnail((900,9000));h=i.height//3;o=Image.new('RGB',(2720,h+1))
for k in range(3):o.paste(i.crop((0,k*h,900,(k+1)*h)),(k*910,0))
o.save('e-full3.png')
