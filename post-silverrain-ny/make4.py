import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']


def drop(h, op=1):
    return f'<svg width="{sw*h/sh:.0f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff" style="opacity:{op};display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w, op=1):
    return f'<svg width="{w}" height="{wh*w/ww:.0f}" viewBox="0 0 {ww} {wh}" fill="#fff" style="opacity:{op};display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


def lockup(h, gap=None):
    gap = gap if gap is not None else h * .16
    return (f'<div style="display:flex;flex-direction:column;align-items:center">{drop(h)}'
            f'<div style="margin-top:{gap:.0f}px">{word(round(h*1.08))}</div></div>')


BASE = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;font-family:"SF Pro Display","Inter Display",sans-serif;-webkit-font-smoothing:antialiased;background-size:cover;background-position:center}
.s::before{content:"";position:absolute;inset:0;background:var(--g)}
.z{position:absolute;z-index:2}
.h{font-weight:300;font-size:96px;line-height:1;letter-spacing:-.04em}
.sub{margin-top:20px;font-weight:300;font-size:30px;letter-spacing:-.01em;opacity:.85}
.d{font-weight:300;font-size:30px;line-height:1.35;letter-spacing:-.01em;color:rgba(255,255,255,.88)}
.gift{font-weight:400;font-size:29px;letter-spacing:-.01em;padding:12px 26px;border:1.5px solid rgba(255,255,255,.65);border-radius:100px;display:inline-block;white-space:nowrap;background:rgba(255,255,255,.08);backdrop-filter:blur(10px)}
.p{font-weight:300;font-size:84px;letter-spacing:-.035em;line-height:1}
.p small{font-size:36px;margin-left:10px;letter-spacing:-.01em;opacity:.85}
.sm{font-weight:300;font-size:28px;line-height:1.32;letter-spacing:-.01em;opacity:.82}
.line{height:1px;background:rgba(255,255,255,.3)}
'''
PK = [
    ('n1', 'THE TRIO', 'All inclusive · 180 минут · 3 гостя · VIP-зона', 'Акватермальная зона, пилинг и массаж на выбор.',
     '+ 3 новогодних подарка, каждому гостю', '5 700 000', 'Для трёх подруг, сестёр или мамы с дочками.'),
    ('n2', 'THE DUO', '150 минут · 2 гостя · VIP-зона', 'Кофейный пилинг, балийский массаж, маска для лица и чайный сет.',
     '+ 2 новогодних подарка, каждому гостю', '4 200 000', 'Для пары, мамы с дочкой или двух близких подруг.'),
    ('n3', 'THE ONE', '90 минут · 1 гость · общая зона', 'Акватермальная зона, ароматерапия и лаундж с чайным сетом.',
     '+ новогодний подарок от Silver Rain', '1 200 000', 'Для тех, кто хочет побыть наедине с собой.'),
]


# Variant A: centered, logo on top
def vA(bg, n, sub, d, g, p, w):
    return (f'<section class="s" style="background-image:url({bg}.jpg);--g:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.25) 30%,rgba(0,0,0,.25) 48%,rgba(0,0,0,.75) 70%,rgba(0,0,0,.9) 100%)">'
            f'<div class="z" style="left:0;right:0;top:130px;display:flex;justify-content:center">{lockup(150)}</div>'
            f'<div class="z" style="left:90px;right:90px;bottom:150px;text-align:center"><div class="h">{n}</div><div class="sub">{sub}</div>'
            f'<div class="d" style="margin:34px auto 0;max-width:720px">{d}</div>'
            f'<div style="margin-top:48px"><span class="gift">{g}</span></div>'
            f'<div class="p" style="margin-top:40px">{p}<small>сум</small></div><div class="sm" style="margin-top:20px">{w}</div></div></section>')


# Variant B: editorial left, small horizontal lockup top-left
def vB(bg, n, sub, d, g, p, w):
    return (f'<section class="s" style="background-image:url({bg}.jpg);--g:linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,.2) 32%,rgba(0,0,0,.2) 45%,rgba(0,0,0,.72) 66%,rgba(0,0,0,.9) 100%)">'
            f'<div class="z" style="left:90px;right:90px;top:120px;display:flex;align-items:center;gap:26px">{drop(92)}{word(260)}</div>'
            f'<div class="z" style="left:90px;right:90px;top:300px"><div class="h">{n}</div><div class="sub">{sub}</div></div>'
            f'<div class="z" style="left:90px;right:90px;bottom:150px"><div class="d" style="max-width:640px">{d}</div>'
            f'<div class="line" style="margin:40px 0"></div><span class="gift">{g}</span>'
            f'<div class="p" style="margin-top:38px">{p}<small>сум</small></div><div class="sm" style="margin-top:20px">{w}</div></div></section>')


# Variant C: big logo in the middle
def vC(bg, n, sub, d, g, p, w):
    return (f'<section class="s" style="background-image:url({bg}.jpg);--g:linear-gradient(180deg,rgba(0,0,0,.65) 0%,rgba(0,0,0,.4) 25%,rgba(0,0,0,.4) 60%,rgba(0,0,0,.85) 100%)">'
            f'<div class="z" style="left:90px;right:90px;top:120px;display:flex;justify-content:space-between;align-items:flex-start">'
            f'<div><div class="h" style="font-size:88px">{n}</div><div class="sub">{sub}</div></div></div>'
            f'<div class="z" style="left:0;right:0;top:440px;display:flex;justify-content:center">{lockup(300, 40)}</div>'
            f'<div class="z" style="left:90px;right:90px;bottom:140px;display:flex;justify-content:space-between;align-items:flex-end;gap:40px">'
            f'<div style="flex:none"><span class="gift">{g}</span><div class="p" style="margin-top:34px">{p}<small>сум</small></div></div>'
            f'<div class="sm" style="text-align:right;max-width:300px;font-size:25px">{d}</div></div></section>')


for name, fn in (('A', vA), ('B', vB), ('C', vC)):
    html = ''.join(fn(*x) for x in PK)
    open(f'v{name}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body>{html}</body></html>')
