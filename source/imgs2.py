from PIL import Image
import glob,os
for f in glob.glob('orig/*.webp'):
    m=Image.open(f).convert('RGB');m.thumbnail((1200,1200),Image.LANCZOS);m.save('img/'+os.path.basename(f),quality=74,method=5)
Image.open('orig/icon.png').convert('RGB').resize((224,224),Image.LANCZOS).save('img/michinari.webp',quality=85)
