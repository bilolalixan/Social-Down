CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased;background-size:cover}
.s::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,28,18,.42) 0%,rgba(40,28,18,.12) 35%,rgba(40,28,18,.12) 55%,rgba(40,28,18,.48) 100%)}
.c{position:absolute;border:1.2px solid rgba(255,255,255,.24);border-radius:50%}
.z{position:absolute;z-index:2}
.tag{font-weight:400;font-size:26px;letter-spacing:-.005em;opacity:.85}
.h{margin-top:22px;font-weight:300;font-size:96px;line-height:1;letter-spacing:-.04em}
.sub{margin-top:22px;font-weight:300;font-size:30px;letter-spacing:-.01em;opacity:.9}
.r{right:90px;width:420px;text-align:right;font-weight:300;font-size:30px;line-height:1.32;letter-spacing:-.01em}
.gift{font-weight:400;font-size:30px;letter-spacing:-.01em;padding:12px 24px;border:1.2px solid rgba(255,255,255,.6);border-radius:100px;display:inline-block}
.p{margin-top:34px;font-weight:300;font-size:84px;letter-spacing:-.035em;line-height:1}
.p small{font-size:36px;margin-left:10px;letter-spacing:-.01em}
.sm{margin-top:24px;font-weight:300;font-size:28px;line-height:1.32;letter-spacing:-.01em;opacity:.92}
'''
# circles drawn on one 3240px-wide canvas so the lines continue across the three pinned posts
CIRC = [(1620, 640, 1250), (300, 1500, 760), (2950, 1550, 700)]


def circles(offset):
    out = ''
    for cx, cy, r in CIRC:
        out += f'<div class="c" style="width:{2*r}px;height:{2*r}px;left:{cx-r-offset}px;top:{cy-r}px"></div>'
    return out


def post(i, bg, name, sub, desc, gift, price, who):
    return (f'<section class="s" style="background-image:url({bg}.jpg)">{circles(i*1080)}'
            f'<div class="z" style="left:90px;top:170px;right:90px"><div class="tag">Новогодний SPA-пакет · Silver Rain</div>'
            f'<div class="h">{name}</div><div class="sub">{sub}</div></div>'
            f'<div class="z r" style="top:640px">{desc}</div>'
            f'<div class="z" style="left:90px;right:90px;bottom:170px"><div class="gift">{gift}</div>'
            f'<div class="p">{price}<small>сум</small></div><div class="sm">{who}</div></div></section>')


S = [
    post(0, 'g1', 'THE TRIO', 'All inclusive · 180 минут · 3 гостя · VIP-зона',
         'Акватермальная зона, пилинг и массаж на выбор.',
         '+ 3 новогодних подарка, каждому гостю', '5 700 000',
         'Для трёх подруг, сестёр или мамы с дочками.'),
    post(1, 'g2', 'THE DUO', '150 минут · 2 гостя · VIP-зона',
         'Кофейный пилинг, балийский массаж, маска для лица и чайный сет.',
         '+ 2 новогодних подарка, каждому гостю', '4 200 000',
         'Для пары, мамы с дочкой или двух близких подруг.'),
    post(2, 'g3', 'THE ONE', '90 минут · 1 гость · общая зона',
         'Акватермальная зона, ароматерапия и лаундж с чайным сетом.',
         '+ новогодний подарок от Silver Rain', '1 200 000',
         'Для тех, кто хочет побыть наедине с собой.'),
]
open('post3.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + ''.join(S) + '</body></html>')
