# Silver Rain New Year greeting stories (6), 1080x1920
G = '../../post-silverrain-ny/gen/'
HEAD = """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
.story{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased;background:#2a0508}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.ov{position:absolute;inset:0}
.z{position:absolute;z-index:2;left:80px;right:80px}
.top{top:250px;display:flex;justify-content:space-between;font-size:28px;font-weight:400}
.top .d{opacity:.65;font-weight:300}
.kick{font-size:25px;letter-spacing:.18em;text-transform:uppercase;color:rgba(255,236,220,.7);margin-bottom:34px}
h1{font-weight:300;font-size:150px;line-height:.98;letter-spacing:-.045em}
h2{font-weight:300;font-size:80px;line-height:1.05;letter-spacing:-.035em}
h2 span,h1 span{color:rgba(255,236,220,.55)}
.p{font-size:36px;font-weight:300;line-height:1.4;color:rgba(255,255,255,.88)}
.p b{font-weight:400;color:#fff}
.rule{height:1px;background:rgba(255,255,255,.3)}
.rows div{display:flex;justify-content:space-between;align-items:baseline;padding:32px 0;border-top:1px solid rgba(255,255,255,.28);font-size:60px;font-weight:300;letter-spacing:-.03em}
.rows div:last-child{border-bottom:1px solid rgba(255,255,255,.28)}
.rows span{font-size:24px;letter-spacing:.16em;color:rgba(255,255,255,.5)}
.yr{font-size:330px;font-weight:200;letter-spacing:-.06em;line-height:.85}
.cta{display:inline-flex;align-items:center;gap:22px;padding:30px 48px;border-radius:100px;background:#fff;color:#2a0508;font-size:36px;font-weight:400}
.cta svg{width:34px;height:34px}
.ph{font-size:56px;font-weight:300;letter-spacing:-.03em}
</style></head><body><section class="story">"""
FOOT = "</section></body></html>"
TOP = '<div class="z top"><div>Silver Rain</div><div class="d">Est. 2011</div></div>'
def bg(img, ov, pos='center'):
    return f'<div class="bg" style="background-image:url({img});background-position:{pos}"></div><div class="ov" style="background:{ov}"></div>'
D = 'rgba(30,3,6,'
def grad(a,b,c,d,t=0): return f'linear-gradient(180deg,{D}{a}) 0%,{D}{t}) 30%,{D}{b}) 48%,{D}{c}) 72%,{D}{d}) 100%)'

S = []
S.append(bg(G+'gift.png', grad(.55,.05,.75,.92), '55% center') + TOP +
 '<div class="z" style="bottom:300px"><div class="kick">Silver Rain поздравляет</div><h1>С Новым<br>годом</h1>'
 '<div class="p" style="margin-top:50px">Пусть 2027 год начнётся с&nbsp;тепла, тишины и&nbsp;заботы о&nbsp;себе.</div></div>')
S.append(bg(G+'towels.png', grad(.6,.15,.8,.92)) + TOP +
 '<div class="z" style="top:360px"><h2>Спасибо, что были с&nbsp;нами в&nbsp;2026&nbsp;году</h2></div>'
 '<div class="z" style="bottom:280px"><div class="p">За каждый визит, доверие и&nbsp;тёплые слова. Для нас большая радость&nbsp;— видеть, как вы <b>уходите отдохнувшими и&nbsp;счастливыми.</b></div></div>')
S.append(bg(G+'bed.png', grad(.85,.2,.82,.94,.35)) + TOP +
 '<div class="z" style="top:360px"><h2>Желаем вам<br>в&nbsp;новом году</h2></div>'
 '<div class="z" style="bottom:270px"><div class="rows"><div>Спокойствия<span>01</span></div><div>Здоровья<span>02</span></div><div>Гармонии<span>03</span></div><div>Времени для себя<span>04</span></div></div></div>')
S.append(bg(G+'duo.png', grad(.8,.1,.8,.93,.15)) + TOP +
 '<div class="z" style="bottom:300px"><div class="yr">2027</div>'
 '<h2 style="margin-top:40px">Новый год&nbsp;— <span>новый повод замедлиться и&nbsp;выдохнуть.</span></h2></div>')
S.append(bg('box.png', 'linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.15) 26%,rgba(0,0,0,0) 40%,rgba(0,0,0,0) 62%,rgba(0,0,0,.78) 78%,rgba(0,0,0,.92) 100%)', '42% center') + TOP +
 '<div class="z" style="top:360px"><h2>Подарите близким отдых</h2></div>'
 '<div class="z" style="bottom:260px"><div class="p">Подарочные сертификаты и&nbsp;SPA-пакеты Silver Rain в&nbsp;фирменной коробке&nbsp;— <b>подарок, который запомнится.</b></div></div>')
S.append(bg(G+'trio.png', grad(.85,.55,.85,.95,.6)) + TOP +
 '<div class="z" style="top:360px"><img src="logo-white.png" style="height:230px;display:block;margin-bottom:60px"><h2>С любовью,<br>команда Silver&nbsp;Rain</h2></div>'
 '<div class="z" style="bottom:240px"><div class="p">Ждём вас в&nbsp;новом году. Записаться или оформить подарок можно в&nbsp;Direct.</div>'
 '<div style="margin-top:50px"><span class="cta"><svg viewBox="0 0 24 24" fill="none" stroke="#2a0508" stroke-width="1.6" stroke-linejoin="round"><path d="M21.5 3 10.5 13.5"/><path d="M21.5 3 15 21l-4.5-7.5L3 9z"/></svg>Написать в Direct</span></div>'
 '<div class="rule" style="margin:56px 0 34px"></div><div style="display:flex;justify-content:space-between;align-items:baseline"><div class="ph">+998 55 518 00 77</div><div class="p" style="font-size:28px;color:rgba(255,255,255,.6)">silverrain.asia</div></div></div>')
for i, s in enumerate(S, 1):
    open(f'g{i}.html', 'w').write(HEAD + s + FOOT)
