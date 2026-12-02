import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']


def logo(h):
    w = sw * h / sh
    return f'<svg width="{w:.0f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff"><path fill-rule="evenodd" d="{sd}"/></svg>'


CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;color:#fff;font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased;background-size:cover}
.s::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(40,28,18,.38) 0%,rgba(40,28,18,.12) 35%,rgba(40,28,18,.12) 60%,rgba(40,28,18,.42) 100%)}
.c{position:absolute;border:1.2px solid rgba(255,255,255,.22);border-radius:50%}
.z{position:absolute;z-index:2}
.h{font-weight:300;font-size:74px;line-height:1.04;letter-spacing:-.035em}
.sub{margin-top:22px;font-weight:300;font-size:30px;letter-spacing:-.01em;opacity:.9}
.r{right:80px;width:400px;text-align:right;font-weight:300;font-size:29px;line-height:1.32;letter-spacing:-.01em}
.p{font-weight:300;font-size:74px;letter-spacing:-.035em;line-height:1}
.p small{font-size:34px;margin-left:10px;letter-spacing:-.01em}
.sm{font-weight:300;font-size:27px;line-height:1.32;letter-spacing:-.01em;opacity:.92}
'''
circ = ('<div class="c" style="width:1500px;height:1500px;left:-210px;top:-560px"></div>'
        '<div class="c" style="width:1300px;height:1300px;left:-760px;top:620px"></div>')
S = []


def slide(bg, inner):
    S.append(f'<section class="s" style="background-image:url({bg}.jpg)">{circ}{inner}</section>')


def tl(t, sub=''):
    return (f'<div class="z" style="left:80px;top:130px;right:80px"><div class="h">{t}</div>'
            + (f'<div class="sub">{sub}</div>' if sub else '') + '</div>')


def rt(t, top=560):
    return f'<div class="z r" style="top:{top}px">{t}</div>'


def bl(t, b=130):
    return f'<div class="z" style="left:80px;bottom:{b}px;right:80px">{t}</div>'


slide('b1', tl('Новогодние<br>SPA-пакеты<br>Silver Rain')
      + rt('Три формата отдыха: для одного, вдвоём или втроём.')
      + bl('<div class="h" style="font-size:60px">Подарите время,<br>посвящённое себе.</div>'
           '<div class="sm" style="margin-top:26px">В каждом пакете новогодний подарок.</div>'))


def pk(bg, name, sub, desc, price, who):
    slide(bg, tl(name, sub) + rt(desc)
          + bl(f'<div class="p">{price}<small>сум</small></div>'
               f'<div class="sm" style="margin-top:26px;max-width:620px">{who}</div>'))


pk('b2', 'THE ONE', '90 минут · 1 гость · общая зона',
   'Акватермальная зона, ароматерапия и лаундж с чайным сетом.', '1 200 000',
   'Для тех, кто хочет побыть наедине с собой.')
pk('b3', 'THE DUO', '150 минут · 2 гостя · VIP-зона',
   'Кофейный пилинг, балийский массаж, маска для лица и чайный сет.', '4 200 000',
   'Для пары, мамы с дочкой или двух близких подруг.')
pk('b4', 'THE TRIO', 'All inclusive · 180 минут · 3 гостя · VIP-зона',
   'Акватермальная зона, пилинг и массаж на выбор.', '5 700 000',
   'Для трёх подруг, сестёр или мамы с дочками.')
slide('b5', '<div class="z" style="left:0;right:0;top:380px;display:flex;flex-direction:column;align-items:center">'
      + logo(330)
      + '<div style="margin-top:26px;font-weight:300;font-size:30px;letter-spacing:.22em">SILVER RAIN</div></div>'
      + tl('Не знаете,<br>что выбрать?')
      + bl('<div class="sm" style="font-size:30px">Напишите в Direct, кому дарите, и мы подберём.</div>'
           '<div class="p" style="margin-top:22px;font-size:56px">+998 55 518 00 77</div>'))
open('post.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + ''.join(S) + '</body></html>')
