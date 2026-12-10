import os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
P=os.getcwd()
SC=2
# (id, file, y0, y1, label, title, sub)
SEC=[
('services','home-clean.png',900,1800,'Bosh sahifa · 01','Xizmatlar ro\'yxati','Toifa filtri: massaj, ritual, pilling va paketlar bir ro\'yxatda.'),
('gift','home-clean.png',1800,2580,'Bosh sahifa · 02','Sovg\'a sertifikati','Yangi yil, tug\'ilgan kun va juftliklar uchun tayyor sertifikatlar narxi bilan.'),
('why','home-clean.png',2580,3730,'Bosh sahifa · 03','Nega aynan biz','Raqamlar: 30+ massaj turi, 20+ usta, 20 000+ mehmon, Google va Yandex\'da 5.0.'),
('reviews','home-clean.png',5651,6434,'Bosh sahifa · 04','Mijozlar fikri','5.0 reyting va haqiqiy sharhlar slayderi.'),
('faq','home-clean.png',6434,7400,'Bosh sahifa · 05','Savol-javoblar','Ko\'p so\'raladigan savollar va "Savolingiz qoldimi?" bloki.'),
('about','about-clean.png',0,1021,'Biz haqimizda · 01','Brend hikoyasi','Foto ustida sarlavha va asosiy raqamlar: 20 000+ mehmon, 15 yil tajriba.'),
('team','about-clean.png',2608,3207,'Biz haqimizda · 02','Bizning jamoa','Mutaxassislar fotolari bilan lenta.'),
('space','about-clean.png',3207,4134,'Biz haqimizda · 03','Makon galereyasi','Filial bo\'yicha filtr bilan interyer fotolari.'),
('svc','services-clean.png',0,1115,'Xizmatlar','Xizmatlar katalogi','23 ta protsedura: filial va toifa bo\'yicha filtrlar.'),
('pack','packages-clean.png',0,1400,'Paketlar','SPA-paketlar','Yangi yil paketlari The One, The Duo, The Trio va VIP paketlar narxi bilan.'),
('book','booking-clean.png',0,1400,'Bron qilish','Onlayn yozilish','Protsedura yoki sertifikat, filial, xizmat, sana va vaqt: hammasi bitta sahifada.'),
('contact','contact-clean.png',0,1633,'Aloqa','Filiallar va xarita','Uchta filial: manzil, telefon, ish vaqti va har biriga xarita.'),
('post','post-clean.png',0,1500,'Blog','Maqola sahifasi','Foydali maqolalar: spa haqida maslahatlar va oxirida yozilish taklifi.'),
('faqp','faq-clean.png',0,1400,'Savol-javoblar','Alohida FAQ sahifasi','Mavzular bo\'yicha guruhlangan savollar va qidiruv.'),
('ritual','sacura-clean.png',0,1214,'Ritual sahifasi','Har bir ritual uchun alohida sahifa','Rituals of Sacura: tarkib, filial va narx bir ekranda.'),
('kz','kz-clean.png',0,1004,'Xorijiy mehmonlar','Qo\'shni davlatlar uchun sahifalar','Qozog\'iston, Qirg\'iziston, Ozarbayjon, Turkmaniston va Tojikiston mehmonlari uchun.'),
('fx','kz-clean.png',2483,3169,'Xorijiy mehmonlar','Valyuta konvertori','Narxni o\'z valyutasida ko\'rish: tenge, rubl, dollar va boshqalar.'),
]
os.makedirs('sec',exist_ok=True)
for sid,fn,a,b,*_ in SEC:
    im=Image.open(fn);im.crop((0,int(a*SC),2880,min(im.height,int(b*SC)))).save(f'sec/{sid}.png')
Image.open('home-clean.png').crop((0,0,2880,1800)).save('sec/hero.png')
Image.open('kz-clean.png').crop((2*40,2*2490,2*1400,2*3160)).save('sec/fx.png')
CSS='''
*{margin:0;padding:0;box-sizing:border-box}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:#fff;color:#111;font-family:"Inter Display","SF Pro Display",sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-.02em}
.dk{background:#111;color:#fff}
.tag{position:absolute;left:72px;top:64px;right:72px;display:flex;justify-content:space-between;font-size:24px}
.tag span:last-child{color:#9a9a9a}.dk .tag span:last-child{color:#888}
.lbl{font-size:22px;letter-spacing:.14em;text-transform:uppercase;color:#8a8a8a}
h1{font-weight:300;letter-spacing:-.05em;line-height:.98}
.sub{font-size:28px;font-weight:300;color:#666;line-height:1.35;margin-top:22px;max-width:860px}
.br{position:absolute;left:72px;width:936px;border-radius:20px;overflow:hidden;background:#fff;border:1px solid #d9d9d9;box-shadow:0 30px 80px rgba(0,0,0,.18)}
.br .bar{height:46px;background:#f1f1f1;display:flex;align-items:center;gap:9px;padding:0 20px;border-bottom:1px solid #e2e2e2}
.br .bar i{width:12px;height:12px;border-radius:50%;background:#c9c9c9;display:block}
.br img{display:block;width:100%}
.ph{position:absolute;width:300px;height:650px;border-radius:46px;background:#000;border:9px solid #1a1a1a;box-shadow:0 30px 70px rgba(0,0,0,.28);overflow:hidden}
.ph img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.ph::before{content:"";position:absolute;top:10px;left:50%;transform:translateX(-50%);width:84px;height:22px;border-radius:12px;background:#000;z-index:2}
'''

def doc(body,cls=''):return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><section class="s {cls}">{body}</section></body></html>'
N=len(SEC)+3
sl=[]
sl.append(doc(f"""<div class="tag"><span>Portfolio</span><span>01 / {N}</span></div>
<div style="position:absolute;left:72px;top:210px;right:72px"><div class="lbl">Veb-sayt · Spa-markaz</div><h1 style="font-size:190px;margin-top:26px">Silver Rain</h1><div class="sub" style="font-size:40px;color:#444">Toshkentdagi premium spa-markaz uchun yangilangan veb-sayt. Har bir bo'lim o'z uslubida.</div></div>
<div class="br" style="top:780px"><div class="bar"><i></i><i></i><i></i></div><img src="{P}/sec/hero.png"></div>"""))
for k,(sid,fn,a,b,lb,t,sb) in enumerate(SEC,2):
    sl.append(doc(f"""<div class="tag"><span>Silver Rain</span><span>{k:02d} / {N}</span></div>
<div style="position:absolute;left:72px;top:140px;right:72px"><div class="lbl">{lb}</div><h1 style="font-size:96px;margin-top:20px">{t}</h1><div class="sub">{sb}</div></div>
<div class="br" style="top:{'620' if len(t)>22 else '520'}px"><div class="bar"><i></i><i></i><i></i></div><img src="{P}/sec/{sid}.png"></div>"""))
k=len(SEC)+2
sl.append(doc(f"""<div class="tag"><span>Silver Rain</span><span>{k:02d} / {N}</span></div>
<div style="position:absolute;left:72px;top:140px;right:72px"><div class="lbl">Mobil versiya</div><h1 style="font-size:96px;margin-top:20px">Telefonda ham o'z uslubida</h1><div class="sub">Bo'limlar telefon ekraniga moslab qayta joylashtirilgan.</div></div>
<div class="ph" style="left:46px;top:640px;transform:rotate(-4deg)"><img src="{P}/m-services.png"></div><div class="ph" style="left:390px;top:600px;z-index:3"><img src="{P}/m-home.png"></div><div class="ph" style="left:734px;top:640px;transform:rotate(4deg)"><img src="{P}/m-booking.png"></div>"""))
sl.append(doc(f"""<div class="tag"><span>Silver Rain</span><span>{N:02d} / {N}</span></div>
<div style="position:absolute;left:72px;top:330px;right:72px"><div class="lbl" style="color:#888">Sizga ham kerakmi?</div><h1 style="font-size:150px;margin-top:26px;color:#fff">Sizning biznesingizga ham shunday sayt</h1><div class="sub" style="color:#aaa;font-size:36px;margin-top:50px">Har bir bo'lim uchun alohida dizayn, mobil versiya va onlayn bron. Murojaat uchun Direct'ga yozing.</div><div style="margin-top:60px;display:inline-block;border:2px solid #fff;border-radius:100px;padding:26px 46px;font-size:38px"><span style="opacity:.6;font-size:26px;margin-right:16px">Direct</span>@odex.asia</div></div>""",'dk'))
os.makedirs('w',exist_ok=True)
for i,s in enumerate(sl,1):open(f'w/s{i:02d}.html','w').write(s)
print(len(sl))
