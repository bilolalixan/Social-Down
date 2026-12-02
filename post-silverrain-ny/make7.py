import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']


def drop(h, op=1):
    return f'<svg width="{sw*h/sh:.0f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff" style="opacity:{op};display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w, op=1):
    return f'<svg width="{w}" height="{wh*w/ww:.0f}" viewBox="0 0 {ww} {wh}" fill="#fff" style="opacity:{op};display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


BASE = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;font-family:"SF Pro Display","Inter Display",sans-serif;-webkit-font-smoothing:antialiased;background-size:cover;background-position:center}
.s::after{content:"";position:absolute;inset:0;background:var(--g)}
.z{position:absolute;z-index:2}
.top{top:90px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:400;letter-spacing:-.005em}
.top .d{opacity:.7;font-weight:300}
.qtag{display:inline-block;font-size:24px;font-weight:400;letter-spacing:.04em;padding:9px 20px;border:1.5px solid rgba(255,255,255,.6);border-radius:100px;margin-bottom:28px}
.qh{font-size:104px;font-weight:400;letter-spacing:-.045em;line-height:1}
.sub{margin-top:18px;font-size:31px;font-weight:300;letter-spacing:-.01em;color:rgba(255,255,255,.85)}
.rows{list-style:none;border-top:1px solid rgba(255,255,255,.3)}
.rows li{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:19px 0;border-bottom:1px solid rgba(255,255,255,.3);font-size:31px;font-weight:300;line-height:1.25}
.rows li b{font-weight:400;white-space:nowrap}
.price{font-size:88px;font-weight:400;letter-spacing:-.045em;line-height:1}
.price small{font-size:34px;font-weight:300;letter-spacing:-.01em;margin-left:10px;color:rgba(255,255,255,.75)}
.info{font-size:30px;font-weight:300;line-height:1.36;letter-spacing:-.01em;color:rgba(255,255,255,.88)}
.info b{font-weight:400;color:#fff}
.r{right:80px;width:400px;text-align:right}
.c{position:absolute;z-index:1;border:1.2px solid rgba(255,255,255,.2);border-radius:50%}
'''
PK = [
    ('hq1', 'THE TRIO', 'Для троих', 'All inclusive · 180 минут · 3 гостя · VIP-зона',
     ['Акватермальная зона', 'Пилинг на выбор', 'Массаж на выбор'], 3, '5 700 000', 'Для трёх подруг, сестёр или мамы с дочками.'),
    ('hq2', 'THE DUO', 'Для двоих', '150 минут · 2 гостя · VIP-зона',
     ['Акватермальная зона', 'Кофейный пилинг', 'Балийский массаж на креме', 'Маска для лица', 'Лаундж с чайным сетом'], 2, '4 200 000', 'Для пары, мамы с дочкой или двух подруг.'),
    ('hq3', 'THE ONE', 'Для одного', '90 минут · 1 гость · общая зона',
     ['Акватермальная зона', 'Ароматерапия', 'Лаундж с чайным сетом'], 1, '1 200 000', 'Для тех, кто хочет побыть наедине с собой.'),
]


def gift(n):
    return 'Новогодний подарок' if n == 1 else f'{n} новогодних подарка, каждому'


# D: our story style, logo in the header
def vD(bg, name, tag, sub, items, n, price, who):
    rows = ''.join(f'<li><span>{i}</span></li>' for i in items) + f'<li><span>Подарок от Silver Rain</span><b>{gift(n)}</b></li>'
    return (f'<section class="s" style="background-image:url({bg}.png);--g:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.25) 24%,rgba(0,0,0,.2) 38%,rgba(0,0,0,.72) 58%,rgba(0,0,0,.9) 100%)">'
            f'<div class="z top"><div style="display:flex;align-items:center;gap:18px">{drop(58)}{word(190)}</div><div class="d">Est. 2011</div></div>'
            f'<div class="z" style="left:80px;right:80px;top:230px"><div class="qtag">{tag}</div><div class="qh">{name}</div><div class="sub">{sub}</div></div>'
            f'<div class="z" style="left:80px;right:80px;bottom:110px"><ul class="rows">{rows}</ul>'
            f'<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px">'
            f'<div class="price">{price}<small>сум</small></div><div class="info" style="text-align:right;max-width:330px;font-size:26px">{who}</div></div></div></section>')


# E: the beige reference layout, natural colours, logo in the centre
def vE(i, bg, name, tag, sub, items, n, price, who):
    circ = ''.join(f'<div class="c" style="width:{2*r}px;height:{2*r}px;left:{cx-r-i*1080}px;top:{cy-r}px"></div>'
                   for cx, cy, r in [(1620, 700, 1250), (300, 1500, 760), (2950, 1550, 700)])
    desc = ', '.join(items).lower().capitalize() + '.'
    return (f'<section class="s" style="background-image:url({bg}.png);--g:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.25) 30%,rgba(0,0,0,.25) 55%,rgba(0,0,0,.75) 100%)">{circ}'
            f'<div class="z" style="left:80px;right:80px;top:110px"><div class="qh" style="font-weight:300;font-size:96px">{name}</div><div class="sub">{sub}</div></div>'
            f'<div class="z" style="left:0;right:0;top:470px;display:flex;flex-direction:column;align-items:center">{drop(250)}<div style="margin-top:34px">{word(270)}</div></div>'
            f'<div class="z" style="left:80px;right:80px;bottom:110px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px">'
            f'<div style="flex:none"><div class="info" style="font-size:27px">+ {gift(n).lower() if n>1 else "новогодний подарок"}</div>'
            f'<div class="price" style="font-weight:300;margin-top:20px">{price}<small>сум</small></div></div>'
            f'<div class="info" style="text-align:right;max-width:320px;font-size:25px">{desc}</div></div></section>')


html = ''.join(vD(*x) for x in PK)
open('vF.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body>{html}</body></html>')
html = ''.join(vE(i, *x) for i, x in enumerate(PK))
open('vG.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body>{html}</body></html>')
