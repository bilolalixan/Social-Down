"""New Year menu card, DL size 99 x 210 mm, in the style of the burgundy 'the MENU' reference."""
BG = '#6b1c1f'
INK = '#f7eee8'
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
@font-face{{font-family:CGI;src:url(Cormorant_Garamond_ital_wght_1_400.ttf)}}
@font-face{{font-family:GV;src:url(GreatVibes.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.card{{position:relative;width:{W}mm;height:{H}mm;background:{BG};color:{INK};font-family:CG,serif;-webkit-font-smoothing:antialiased}}
.wel{{position:absolute;right:11mm;top:16mm;text-align:right}}
.wel .s{{font-family:GV;font-size:21pt;line-height:1;transform:rotate(-6deg);transform-origin:right bottom;display:block}}
.wel .n{{font-family:CG;font-size:9pt;letter-spacing:.06em;margin-top:.6mm}}
.ttl{{position:absolute;left:21mm;top:44mm}}
.ttl .the{{display:flex;align-items:center;gap:2.5mm;font-family:CGI;font-size:12pt}}
.ttl .the i{{display:block;width:17mm;height:.25mm;background:{INK}}}
.ttl .m{{font-family:CG;font-size:22pt;letter-spacing:.2em;line-height:1;margin-top:1mm}}
.list{{position:absolute;left:21mm;right:10mm;top:80mm}}
.grp{{margin-bottom:9.5mm}}
.it{{margin-bottom:3.8mm}}
.it .nm{{font-family:CGM;font-size:9.2pt;letter-spacing:.1em;text-transform:uppercase;line-height:1.2}}
.it .pr{{font-family:CGI;font-size:11pt;margin-top:.6mm;opacity:.92}}
'''


def card():
    body = ''.join('<div class="grp">' + ''.join(f'<div class="it"><div class="nm">{n}</div><div class="pr">{p}</div></div>' for n, p in g) + '</div>' for g in GROUPS)
    return (f'<div class="card">'
            '<div class="wel"><span class="s">Чудеса Алисы</span></div>'
            '<div class="ttl"><div class="the">новогоднее <i></i></div><div class="m">МЕНЮ</div></div>'
            f'<div class="list">{body}</div></div>')


open('menu.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:{W}mm {H}mm;margin:0}}html,body{{background:{BG}}}</style></head><body>{card()}</body></html>')
TW, TH = W + 2 * (BL + SL), H + 2 * (BL + SL)
o = BL + SL
mk = ''
for x in (o, o + W):
    mk += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{TH-SL+1}" x2="{x}" y2="{TH}"/>'
for y in (o, o + H):
    mk += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{TW-SL+1}" y1="{y}" x2="{TW}" y2="{y}"/>'
open('menu-print.html', 'w').write(
    f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:{TW}mm {TH}mm;margin:0}}html,body{{background:#fff}}'
    f'.bl{{position:absolute;left:{SL}mm;top:{SL}mm;width:{W+2*BL}mm;height:{H+2*BL}mm;background:{BG}}}.card{{position:absolute;left:{o}mm;top:{o}mm}}'
    f'.mk{{position:absolute;left:0;top:0}}</style></head><body><div class="bl"></div>{card()}'
    f'<svg class="mk" width="{TW}mm" height="{TH}mm" viewBox="0 0 {TW} {TH}"><g stroke="#000" stroke-width=".15">{mk}</g></svg></body></html>')
