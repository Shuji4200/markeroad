"""写真の一覧と出どころ。 python3 photos.py で photo/ に取り込む（公開用の写真は Wikimedia Commons の自由に使えるもの）"""
import json,os,subprocess,time,urllib.parse as U
PH={ # id: (パス, 撮影者, 使用条件)
'where-to-ask':('0/05/Werkstatt_Werkzeuge_work_shop_tools_690038.jpg','Igor Trepeshchenok','Public domain'),
'estimate-followup':('5/56/Smartphone_and_coffee_(Unsplash).jpg','Maliha Mannan','CC0'),
'first-30-days':('c/ca/Coffee,_flowers_and_books_(Unsplash).jpg','Juja Han','CC0'),
'first-month':('c/c4/Chefs_at_Work_(Unsplash).jpg','Michael Browning','CC0'),
'five-questions':('e/e9/Carpenter_and_wheelwright_from_Borre_(Unsplash).jpg','manu schwendener','CC0'),
'ai-reply':('c/cc/Black_smartphone_in_hand_(Unsplash).jpg','Dennis Cortés','CC0'),
'influencer':('4/4c/Person_snapping_food_(Unsplash).jpg','Eaters Collective','CC0'),
'after-influencer':('7/7c/Sugerfree_(Unsplash).jpg','Igor Miske','CC0'),
'ai-search':('0/0c/BB_Coffee_Shop_(Unsplash).jpg','Juja Han','CC0'),
'japan-test':('f/f4/Tokyo,_Japan_(Unsplash_80ylAZu6W9I).jpg','pepe nero','CC0'),
'handover':('7/73/On_the_Shelf_(Unsplash).jpg','Jonathan Simcoe','CC0'),
'search-record':('1/14/Work_from_home_(Unsplash).jpg','Ruthson Zimmerman','CC0'),
'distributor-questions':('6/6b/Large_cargo_port_(Unsplash).jpg','chuttersnap','CC0'),
'en-japan-test':('1/16/Travel_in_OSAKA_(Unsplash).jpg','Wai Austin','CC0'),
'en-influencer':('b/bb/Smartphone_photographer_(Unsplash).jpg','James Sutton','CC0'),
'en-ai-search':('2/26/Hand_holding_(Unsplash).jpg','Samson Vowles','CC0'),
's-fac':('e/e0/Workshop_Tools_(Unsplash).jpg','Igor Ovsyannykov','CC0'),
's-yatai':('a/a2/Hakata_yatai_and_yatai_food_-_2024_Sept_24_various.jpeg','Nesnad','CC BY 4.0'),
's-inn':('a/aa/Kasumi_room_-_Takahan_ryokan_-_Gala_Yuzawa,_Niigata_Prefecture,_Japan_-_DSC09388.JPG','Daderot','CC0'),
's-bld':('c/ca/Tokyo,_Japan_(Unsplash_cXU6tNxhub0).jpg','Andre Benz','CC0'),
'x-check':('7/7c/Rosebank_foosball_table_(Unsplash).jpg','Mpho Mojapelo','CC0'),
'x-temp':('6/66/This_is_my_camera_gear_(Unsplash).jpg','adrian','CC0')}
page=lambda i:'https://commons.wikimedia.org/wiki/File:'+U.quote(PH[i][0].split('/')[-1])
if __name__=='__main__':
    from PIL import Image
    os.makedirs('photo/raw',exist_ok=True)
    for i,(p,_,_) in PH.items():
        if os.path.exists(f'photo/{i}-s.webp') and os.path.exists(f'photo/raw/{i}.jpg'): continue
        f=f'photo/raw/{i}.jpg'
        if not os.path.exists(f):
            r=subprocess.run(['curl','-s','-m','40','-A','media-photo-fetch/1.0','-w','%{http_code}','-o',f,f"https://upload.wikimedia.org/wikipedia/commons/thumb/{U.quote(p)}/1280px-{U.quote(p.split('/')[-1])}"],capture_output=True,text=True).stdout
            if r!='200': print(i,r);os.remove(f)
            time.sleep(8)
        if os.path.exists(f):
            m=Image.open(f).convert('RGB');w,h=m.size
            H=int(w*9/16)
            if h>H: t=(h-H)//2;m=m.crop((0,t,w,t+H))
            b=m.resize((1600,900),Image.LANCZOS);b.save(f'photo/{i}.webp',quality=74,method=5);b.resize((800,450),Image.LANCZOS).save(f'photo/{i}-s.webp',quality=76,method=5)
