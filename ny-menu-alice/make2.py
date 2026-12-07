"""Variant 2: dark wine card with a large script 'Меню', centered list (second reference)."""
BG = '#3b1416'
INK = '#f6ece8'
W, H = 99, 210
BL, SL = 3, 10

GROUPS = [
    [('Капучино на птичьем молоке', '75 000'), ('Чай с крыльями', '65 000')],
    [('Салат Лунная Рапсодия', '110 000')],
    [('Алиса в Японии', '180 000')],
    [('Цыпленок из Марса', '135 000'), ('Последний мамонт', '145 000')],
    [('Поцелуй феи', '75 000')],
]

CSS = f'''@font-face{{font-family:CG;src:url(Cormorant_Garamond_wght_400.ttf)}}
@font-face{{font-family:CGM;src:url(Cormorant_Garamond_wght_500.ttf)}}
@font-face{{font-family:GV;src:url(GreatVibes.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.card{{position:relative;width:{W}mm;height:{H}mm;overflow:hidden;background:{BG};color:{INK};font-family:CG,serif;text-align:center;-webkit-font-smoothing:antialiased}}
.big{{position:absolute;left:-6mm;top:11mm;font-family:GV;font-size:96pt;line-height:1;white-space:nowrap;transform:rotate(-4deg);transform-origin:left center}}
.sub{{position:absolute;left:0;right:0;top:55mm;font-family:CGM;font-size:8pt;letter-spacing:.32em;text-indent:.32em}}
.list{{position:absolute;left:8mm;right:8mm;top:70mm}}
.grp{{margin-bottom:6.5mm}}
.it{{margin-bottom:3.2mm}}
.nm{{font-family:CG;font-size:12.5pt;line-height:1.1;letter-spacing:.02em;text-transform:uppercase}}
.pr{{font-family:CGM;font-size:8.6pt;letter-spacing:.12em;margin-top:.9mm;opacity:.85}}
.sig{{position:absolute;left:0;right:0;bottom:15mm;font-family:GV;font-size:30pt;line-height:1;transform:rotate(-4deg)}}
'''


def card():
    body = ''.join('<div class="grp">' + ''.join(f'<div class="it"><div class="nm">{n}</div><div class="pr">{p}</div></div>' for n, p in g) + '</div>' for g in GROUPS)
    return (f'<div class="card"><div class="big">Меню</div><div class="sub">НОВОГОДНЕЕ</div>'
            f'<div class="list">{body}</div><div class="sig">Чудеса Алисы</div></div>')


open('menu2.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:{W}mm {H}mm;margin:0}}html,body{{background:{BG}}}</style></head><body>{card()}</body></html>')
TW, TH = W + 2 * (BL + SL), H + 2 * (BL + SL)
o = BL + SL
mk = ''
for x in (o, o + W):
    mk += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{TH-SL+1}" x2="{x}" y2="{TH}"/>'
for y in (o, o + H):
    mk += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{TW-SL+1}" y1="{y}" x2="{TW}" y2="{y}"/>'
open('menu2-print.html', 'w').write(
    f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:{TW}mm {TH}mm;margin:0}}html,body{{background:#fff}}'
    f'.bl{{position:absolute;left:{SL}mm;top:{SL}mm;width:{W+2*BL}mm;height:{H+2*BL}mm;background:{BG}}}.card{{position:absolute;left:{o}mm;top:{o}mm}}'
    f'.mk{{position:absolute;left:0;top:0}}</style></head><body><div class="bl"></div>{card()}'
    f'<svg class="mk" width="{TW}mm" height="{TH}mm" viewBox="0 0 {TW} {TH}"><g stroke="#000" stroke-width=".15">{mk}</g></svg></body></html>')
