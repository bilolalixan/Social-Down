# Silver Rain gift certificate stories (6), 1080x1920
HEAD = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.story{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;
 font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased;background:#0d0b0a}
.bg{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:brightness(var(--b,.82)) saturate(.9)}
.ov{position:absolute;inset:0}
.z{position:absolute;z-index:2;left:80px;right:80px}
.top{top:250px;display:flex;justify-content:space-between;font-size:28px;font-weight:400}
.top .d{opacity:.65;font-weight:300}
.kick{font-size:25px;font-weight:400;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.62);margin-bottom:34px}
h1{font-weight:300;font-size:88px;line-height:1.04;letter-spacing:-.035em}
h1 span{color:rgba(255,255,255,.5)}
h2{font-weight:300;font-size:76px;line-height:1.06;letter-spacing:-.035em}
.p{font-size:36px;font-weight:300;line-height:1.4;letter-spacing:-.01em;color:rgba(255,255,255,.86)}
.p b{font-weight:400;color:#fff}
.rule{height:1px;background:rgba(255,255,255,.3)}
/* certificate card */
.card{position:relative;width:820px;height:547px;border-radius:26px;overflow:hidden;
 background:linear-gradient(135deg,#34302c 0%,#1d1a18 48%,#0f0d0c 100%);
 box-shadow:0 60px 120px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.14) inset}
.card::before{content:"";position:absolute;inset:0;background:radial-gradient(120% 90% at 85% -10%,rgba(255,255,255,.16),transparent 55%)}
.card::after{content:"";position:absolute;inset:22px;border:1px solid rgba(255,255,255,.16);border-radius:14px}
.card .lg{position:absolute;left:62px;top:62px;height:150px}
.card .t1{position:absolute;left:62px;bottom:120px;font-size:46px;font-weight:300;letter-spacing:-.02em}
.card .t2{position:absolute;left:62px;bottom:72px;font-size:20px;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.55)}
.card .no{position:absolute;right:62px;top:70px;font-size:20px;letter-spacing:.2em;color:rgba(255,255,255,.5)}
.card .val{position:absolute;right:62px;bottom:72px;text-align:right;font-size:20px;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.55)}
.card .val i{display:block;font-style:normal;margin-top:10px;width:220px;height:1px;background:rgba(255,255,255,.4)}
.glass{background:rgba(20,17,15,.38);backdrop-filter:blur(22px);-webkit-backdrop-filter:blur(22px);
 border:1px solid rgba(255,255,255,.2);border-radius:34px;padding:46px 50px}
.glass .n{font-size:24px;letter-spacing:.16em;color:rgba(255,255,255,.55)}
.glass h3{margin-top:22px;font-size:52px;font-weight:300;letter-spacing:-.03em;line-height:1.08}
.glass p{margin-top:18px;font-size:32px;font-weight:300;line-height:1.38;color:rgba(255,255,255,.8)}
.rows div{display:flex;justify-content:space-between;align-items:baseline;padding:34px 0;border-top:1px solid rgba(255,255,255,.28);font-size:58px;font-weight:300;letter-spacing:-.03em}
.rows div:last-child{border-bottom:1px solid rgba(255,255,255,.28)}
.rows span{font-size:24px;letter-spacing:.16em;color:rgba(255,255,255,.5)}
.cta{display:inline-flex;align-items:center;gap:22px;padding:30px 48px;border-radius:100px;background:#fff;color:#111;font-size:36px;font-weight:400;letter-spacing:-.01em}
.cta svg{width:34px;height:34px}
.ph{font-size:56px;font-weight:300;letter-spacing:-.03em}
</style></head><body><section class="story">"""
FOOT = "</section></body></html>"
TOP = '<div class="z top"><div>Silver Rain</div><div class="d">Est. 2011</div></div>'

def bg(img, ov):
    return f'<div class="bg" style="background-image:url(../{img});{'--b:1.25' if 'couple' in img else ''}"></div><div class="ov" style="background:{ov}"></div>'

CARD = '''<div class="card"><img class="lg" src="logo-white.png">
<div class="t1">Подарочный сертификат</div><div class="t2">Gift certificate</div>
<div class="val">Сумма / процедура<i></i></div></div>'''

S = []
# 1 cover
S.append(bg('ayol-blur.jpg','linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,.05) 25%,rgba(0,0,0,.2) 48%,rgba(0,0,0,.82) 78%,rgba(0,0,0,.9) 100%)') + TOP +
 '''<div class="z" style="bottom:300px"><div class="kick">Подарочный сертификат</div>
<h1>Иногда лучший подарок&nbsp;— <span>это возможность остановиться, выдохнуть и&nbsp;посвятить время себе.</span></h1></div>''')
# 2 certificate
S.append('<div class="bg" style="inset:0;background-image:url(box.png);background-position:42% center;--b:1"></div><div class="ov" style="background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.15) 26%,rgba(0,0,0,0) 40%,rgba(0,0,0,0) 66%,rgba(0,0,0,.75) 80%,rgba(0,0,0,.9) 100%)"></div>' + TOP +
 '''<div class="z" style="top:360px"><h2>Подарочный сертификат Silver&nbsp;Rain</h2></div>
<div class="z" style="bottom:240px"><div class="p">Открывает доступ к&nbsp;пространству, где каждая деталь создана для <b>восстановления гармонии и&nbsp;комфорта.</b></div></div>''')
# 3 space
S.append(bg('pool-blur.jpg','linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.15) 26%,rgba(0,0,0,.25) 46%,rgba(0,0,0,.85) 70%,rgba(0,0,0,.92) 100%)') + TOP +
 '''<div class="z" style="top:360px"><h2>Пространство, созданное для&nbsp;вас</h2></div>
<div class="z" style="bottom:270px"><div class="rows"><div>Гармония<span>01</span></div><div>Комфорт<span>02</span></div><div>Время для себя<span>03</span></div></div>
<div class="p" style="margin-top:44px">Здесь всё продумано, чтобы человек мог по-настоящему остановиться и&nbsp;отдохнуть.</div></div>''')
# 4 formats
S.append(bg('lounge-blur.jpg','linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.3) 30%,rgba(0,0,0,.45) 55%,rgba(0,0,0,.85) 100%)') + TOP +
 '''<div class="z" style="top:360px"><h2>Два формата сертификата</h2></div>
<div class="z" style="bottom:250px;display:flex;flex-direction:column;gap:28px">
<div class="glass"><div class="n">01</div><h3>На выбранную сумму</h3><p>Человек сам выберет процедуру, которая ему по душе.</p></div>
<div class="glass"><div class="n">02</div><h3>На определённую процедуру</h3><p>Вы заранее выбираете ритуал, который хотите подарить.</p></div></div>''')
# 5 memory
S.append(bg('couple-blur.jpg','linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 45%,rgba(0,0,0,.8) 74%,rgba(0,0,0,.9) 100%)').replace('brightness(.82)','') + TOP +
 '''<div class="z" style="bottom:300px"><div class="kick">Не просто подарок</div>
<h1>Особенный опыт, <span>который останется в&nbsp;памяти надолго.</span></h1>
<div class="p" style="margin-top:48px">Подарите близкому человеку ощущения, а&nbsp;не&nbsp;ещё одну вещь.</div></div>''')
# 6 CTA
S.append(bg('smoke-blur.jpg','linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.35) 30%,rgba(0,0,0,.55) 55%,rgba(0,0,0,.9) 100%)') + TOP +
 '''<div class="z" style="top:360px"><h2>Как оформить сертификат</h2></div>
<div class="z" style="top:560px;height:560px;border-radius:34px;overflow:hidden;background:url(box.png) 45% 52%/112% auto;box-shadow:0 50px 100px rgba(0,0,0,.5),0 0 0 1px rgba(255,255,255,.15) inset"></div>''' + '''
<div class="z" style="bottom:240px"><div class="p">Напишите нам в&nbsp;<b>личные сообщения</b>&nbsp;— поможем выбрать сумму или процедуру и&nbsp;оформим сертификат.</div>
<div style="margin-top:50px"><span class="cta"><svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.6" stroke-linejoin="round"><path d="M21.5 3 10.5 13.5"/><path d="M21.5 3 15 21l-4.5-7.5L3 9z"/></svg>Написать в Direct</span></div>
<div class="rule" style="margin:56px 0 34px"></div>
<div style="display:flex;justify-content:space-between;align-items:baseline"><div class="ph">+998 55 518 00 77</div><div class="p" style="font-size:28px;color:rgba(255,255,255,.6)">silverrain.asia</div></div></div>''')

for i, s in enumerate(S, 1):
    open(f'c{i}.html', 'w').write(HEAD + s + FOOT)
