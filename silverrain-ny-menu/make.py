import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']
BG = '#3d0101'


def drop(h):
    return f'<svg width="{sw*h/sh:.1f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w):
    return f'<svg width="{w}" height="{wh*w/ww:.1f}" viewBox="0 0 {ww} {wh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


# page is A4 in CSS px (794 x 1123)
CSS = f'''@page{{size:210mm 297mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:{BG}}}
.pg{{position:relative;width:794px;height:1123px;overflow:hidden;background:{BG};color:#fff;font-family:"SF Pro Display","Inter Display",sans-serif;-webkit-font-smoothing:antialiased}}
.logo{{position:absolute;left:72px;top:58px;display:flex;flex-direction:column;align-items:center}}
.title{{position:absolute;left:378px;top:104px;font-size:46px;font-weight:400;letter-spacing:-.035em;line-height:1}}
.pk{{position:absolute;left:72px;right:72px}}
.pk h2{{font-size:23px;font-weight:500;letter-spacing:-.02em;line-height:1}}
.pk .sub{{margin-top:6px;font-size:12.5px;font-weight:300;color:rgba(255,255,255,.65)}}
.pk .rule{{margin-top:12px;height:.75px;background:rgba(255,255,255,.55)}}
.row{{display:flex;justify-content:space-between;margin-top:14px}}
ul{{list-style:none;padding-left:8px}}
li{{font-size:11.5px;font-weight:300;line-height:1;padding:7px 0 7px 14px;position:relative;color:rgba(255,255,255,.92)}}
li::before{{content:"";position:absolute;left:0;top:11px;width:3px;height:3px;border-radius:50%;background:#fff}}
.tbl{{width:322px}}
.cell{{border-bottom:.75px solid rgba(255,255,255,.55);text-align:center;padding:2px 0 14px}}
.cell+.cell{{margin-top:10px}}
.cap{{font-size:9.5px;font-weight:300;color:rgba(255,255,255,.75);padding-bottom:6px;border-bottom:.75px solid rgba(255,255,255,.3);margin-bottom:12px}}
.pr{{font-size:19px;font-weight:500;letter-spacing:-.02em}}
.gift{{font-size:14px;font-weight:400;letter-spacing:-.01em}}
.foot{{position:absolute;left:72px;right:72px;bottom:44px;display:flex;justify-content:space-between;font-size:11px;font-weight:300;color:rgba(255,255,255,.7)}}
'''
PK = [
    ('THE ONE', 'Для одного', ['Акватермальная зона', 'Ароматерапия', 'Лаундж-зона с чайным сетом', 'Новогодний подарок'],
     '1 гость / 90 минут · общая зона', '1 200 000 uzs', '1 подарок'),
    ('THE DUO', 'Для двоих', ['Акватермальная зона', 'Кофейный пилинг', 'Балийский массаж на креме', 'Маска для лица',
                              'Лаундж-зона с чайным сетом', 'Новогодний подарок'],
     '2 гостя / 150 минут · VIP-зона', '4 200 000 uzs', '2 подарка, каждому гостю'),
    ('THE TRIO', 'All inclusive · для троих', ['Акватермальная зона', 'Пилинг на выбор', 'Массаж на выбор', 'Новогодний подарок'],
     '3 гостя / 180 минут · VIP-зона', '5 700 000 uzs', '3 подарка, каждому гостю'),
]
tops = [240, 500, 790]
body = (f'<div class="logo">{drop(78)}<div style="margin-top:9px">{word(76)}</div></div>'
        '<div class="title">Новогодние<br>пакеты</div>')
for (name, sub, items, cap, price, gift), top in zip(PK, tops):
    lis = ''.join(f'<li>{i}</li>' for i in items)
    body += (f'<div class="pk" style="top:{top}px"><h2>{name}</h2><div class="sub">{sub}</div><div class="rule"></div>'
             f'<div class="row"><ul>{lis}</ul><div class="tbl">'
             f'<div class="cell"><div class="cap">{cap}</div><div class="pr">{price}</div></div>'
             f'<div class="cell"><div class="cap">Новогодний подарок от Silver Rain</div><div class="gift">{gift}</div></div>'
             '</div></div></div>')
body += '<div class="foot"><div>Бронирование: +998 55 518 00 77</div><div>Silver Rain · Est. 2011</div></div>'
open('menu.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="pg">{body}</div></body></html>')
