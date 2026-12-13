CSS='''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.story{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:"SF Pro Display","Inter Display",sans-serif;-webkit-font-smoothing:antialiased;background:#06170f}
.bg{position:absolute;inset:-60px;background:center bottom/cover}
.bl{filter:blur(28px) brightness(.75)}
.sh::after{content:"";position:absolute;inset:0;z-index:1}
.z{position:absolute;z-index:2}
.top{top:250px;left:80px;right:80px;display:flex;justify-content:space-between;font-size:28px;font-weight:400;letter-spacing:-.005em}
.top .d{opacity:.7;font-weight:300}
.step{display:inline-block;font-size:24px;font-weight:400;letter-spacing:.04em;padding:9px 20px;border:1.5px solid rgba(255,255,255,.6);border-radius:100px;margin-bottom:26px}
.h{font-size:68px;font-weight:400;letter-spacing:-.035em;line-height:1.06}
.p{margin-top:22px;font-size:32px;font-weight:300;line-height:1.36;color:rgba(255,255,255,.88);letter-spacing:-.01em}
.p b{font-weight:400;color:#fff}
.phone{position:absolute;z-index:2;left:50%;transform:translateX(-50%);width:470px;height:1017px;border-radius:64px;background:#0b0b0b;padding:13px;box-shadow:0 40px 90px rgba(0,0,0,.55),0 0 0 2px rgba(255,255,255,.12)}
.scr{width:100%;height:100%;border-radius:52px;overflow:hidden;background:#f4f4f4;padding-top:54px}.phone img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.phone::before{content:"";position:absolute;top:28px;left:50%;transform:translateX(-50%);width:120px;height:34px;border-radius:20px;background:#000;z-index:3}
.url{display:inline-flex;align-items:center;gap:14px;margin-top:26px;padding:14px 26px;border-radius:100px;background:rgba(255,255,255,.12);border:1.5px solid rgba(255,255,255,.35);font-size:28px;font-weight:400;letter-spacing:-.01em}
.rows{list-style:none;border-top:1px solid rgba(255,255,255,.3);margin-top:40px}
.rows li{padding:30px 0;border-bottom:1px solid rgba(255,255,255,.3)}
.rows h3{display:flex;justify-content:space-between;align-items:baseline;font-size:46px;font-weight:400;letter-spacing:-.025em}
.rows h3 span{font-size:34px}
.rows p{margin-top:10px;font-size:29px;font-weight:300;color:rgba(255,255,255,.8);line-height:1.35}
'''
def doc(bg,blur,body,grad):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.sh::after{{background:{grad}}}</style></head><body><section class="story sh">
<div class="bg {'bl' if blur else ''}" style="background-image:url(../../post-silverrain-ny/gen-bali/{bg}.png)"></div>
<div class="z top"><div>Silver Rain Bali</div><div class="d">Est. 2011</div></div>{body}</section></body></html>'''
G_STEP='linear-gradient(180deg,rgba(2,14,8,.55) 0%,rgba(2,14,8,.35) 40%,rgba(2,14,8,.55) 100%)'
def step(n,bg,title,text,shot):
    return doc(bg,True,f'''<div class="z" style="top:350px;left:80px;right:80px"><div class="step">Шаг {n} из 5</div>
<div class="h">{title}</div><div class="p">{text}</div></div>
<div class="phone" style="top:{800 if len(text)>95 else 760}px"><div class="scr"><img src="{shot}.png"></div></div>''',G_STEP)
S=[]
S.append(doc('gift',False,'''<div class="z" style="left:80px;right:80px;top:350px"><div class="step">Новогодние подарки</div>
<div class="h" style="font-size:96px;line-height:1.02">Как забронировать новогодний подарок?</div>
<div class="p" style="font-size:36px;margin-top:34px">5 простых шагов на сайте <b>silverrain.asia</b> — займёт всего пару минут.</div></div>''',
'linear-gradient(180deg,rgba(2,14,8,.92) 0%,rgba(2,14,8,.85) 30%,rgba(2,14,8,.35) 52%,rgba(0,0,0,0) 68%,rgba(0,0,0,.25) 100%)'))
S.append(step(1,'bed','Откройте раздел «Пакеты»','На сайте <b>silverrain.asia/packages</b> выберите вкладку <b>«Silver Rain Bali»</b> — там все новогодние пакеты.','bali-a-packages'))
S.append(doc('robe',True,'''<div class="z" style="top:350px;left:80px;right:80px"><div class="step">Новогодние пакеты</div>
<div class="h">Выберите подходящий подарок</div>
<ul class="rows">
<li><h3>The One <span>1 200 000 сум</span></h3><p>Для одного · 90 минут<br>Акватермальная зона, ароматерапия, лаундж с чайным сетом</p></li>
<li><h3>The Duo <span>4 200 000 сум</span></h3><p>Для двоих · 150 минут · VIP-зона<br>Кофейный пилинг, балийский массаж, маска для лица</p></li>
<li><h3>The Trio <span>5 700 000 сум</span></h3><p>Для троих · 180 минут · VIP-зона<br>Пилинг и массаж на выбор, all inclusive</p></li>
</ul>
<div class="p" style="margin-top:34px">Каждому гостю — <b>новогодний подарок от Bali.</b></div></div>''',G_STEP))
S.append(step(2,'duo','Нажмите «Выбрать пакет»','Под каждым пакетом есть кнопка бронирования — она откроет страницу записи.','bali-c-button'))
S.append(step(3,'towels','Выберите филиал Silver Rain Bali','На странице <b>silverrain.asia/booking</b> в разделе «Филиал» отметьте <b>Silver Rain Bali</b>.','bali-d-filial'))
S.append(step(4,'gift','Отметьте подарок во вкладке «Новогодние»','В разделе «Услуга» откройте вкладку «Новогодние» и выберите пакет.','bali-f-choose'))
S.append(step(5,'trio','Оставьте имя и номер телефона','Заполните контакты и нажмите <b>«Записаться онлайн»</b>.','bali-g-contacts'))
S.append(doc('duo',False,'''<div class="z" style="left:80px;right:80px;top:350px"><div class="step">Готово</div>
<div class="h" style="font-size:92px;line-height:1.02">Администратор свяжется с вами</div>
<div class="p" style="font-size:36px;margin-top:30px">и забронирует подарок. Если остались вопросы — позвоните нам.</div>
<div style="margin-top:40px;font-size:54px;font-weight:400;letter-spacing:-.03em">+998 99 789 49 99</div>
<div class="url">silverrain.asia/packages</div></div>''',
'linear-gradient(180deg,rgba(2,14,8,.92) 0%,rgba(2,14,8,.85) 30%,rgba(2,14,8,.35) 52%,rgba(0,0,0,0) 68%,rgba(0,0,0,.25) 100%)'))
for i,s in enumerate(S,1):open(f'b{i}.html','w').write(s)
print(len(S))
