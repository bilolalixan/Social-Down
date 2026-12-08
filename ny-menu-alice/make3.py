"""Variant 3: double-frame card (third reference), burgundy and ivory colourways."""
import sys
W, H = 99, 210
BL, SL = 3, 10
BURG, CREAM = '#5a0f18', '#f3e9de'
SCHEMES = {'burgundy': (BURG, CREAM), 'ivory': (CREAM, BURG), 'white': ('#ffffff', '#111111'), 'black': ('#0d0d0d', '#ffffff'), 'cream-black': (CREAM, '#111111')}

GROUPS = [
    [('Капучино на птичьем молоке', '75 000'), ('Чай с крыльями', '65 000')],
    [('Салат Лунная Рапсодия', '110 000')],
    [('Алиса в Японии', '180 000')],
    [('Цыпленок из Марса', '135 000'), ('Последний мамонт', '145 000')],
    [('Поцелуй феи', '75 000')],
]


def css(bg, ink):
    return f'''@font-face{{font-family:CG;src:url(Playfair_Display_wght_400.ttf)}}
@font-face{{font-family:CGI;src:url(Playfair_Display_ital_1.ttf)}}
@font-face{{font-family:GV;src:url(GreatVibes.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.card{{position:relative;width:{W}mm;height:{H}mm;overflow:hidden;background:{bg};color:{ink};text-align:center;-webkit-font-smoothing:antialiased}}
.f1{{position:absolute;inset:4.5mm;border:1.1mm solid {ink}}}
.f2{{position:absolute;inset:6.8mm;border:.3mm solid {ink}}}
.big{{position:absolute;left:0;right:0;top:20mm;font-family:CGI;font-size:44pt;line-height:1;letter-spacing:-.01em}}
.sub{{position:absolute;left:0;right:0;top:59mm;font-family:CG;font-size:7pt;letter-spacing:.3em;text-indent:.3em}}
.list{{position:absolute;left:12mm;right:12mm;top:74mm}}
.grp .it:last-child{{margin-bottom:0}}
.dv{{width:16mm;height:.25mm;background:{ink};opacity:.6;margin:5mm auto}}
.it{{margin-bottom:3mm}}
.nm{{font-family:CG;font-size:9.4pt;letter-spacing:.07em;text-transform:uppercase;line-height:1.2}}
.pr{{font-family:CGI;font-size:9pt;margin-top:.8mm;opacity:.9}}
.sig{{position:absolute;left:0;right:0;bottom:22mm}}
.sig .s{{font-family:GV;font-size:19pt;line-height:1}}
.sig .d{{font-family:PB;font-size:6.6pt;letter-spacing:.14em;margin-top:1.2mm}}
'''


def card():
    body = '<div class="dv"></div>'.join('<div class="grp">' + ''.join(f'<div class="it"><div class="nm">{n}</div><div class="pr">{p}</div></div>' for n, p in g) + '</div>' for g in GROUPS)
    return ('<div class="card"><div class="f1"></div><div class="f2"></div><div class="big">Чудеса<br>Алисы</div><div class="sub">НОВОГОДНЕЕ МЕНЮ</div>'
            f'<div class="list">{body}</div></div>')


TW, TH = W + 2 * (BL + SL), H + 2 * (BL + SL)
o = BL + SL
mk = ''
for x in (o, o + W):
    mk += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{TH-SL+1}" x2="{x}" y2="{TH}"/>'
for y in (o, o + H):
    mk += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{TW-SL+1}" y1="{y}" x2="{TW}" y2="{y}"/>'
for name, (bg, ink) in SCHEMES.items():
    c = css(bg, ink)
    open(f'menu3-{name}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{c}@page{{size:{W}mm {H}mm;margin:0}}html,body{{background:{bg}}}</style></head><body>{card()}</body></html>')
    open(f'menu3-{name}-print.html', 'w').write(
        f'<!doctype html><html><head><meta charset="utf-8"><style>{c}@page{{size:{TW}mm {TH}mm;margin:0}}html,body{{background:#fff}}'
        f'.bl{{position:absolute;left:{SL}mm;top:{SL}mm;width:{W+2*BL}mm;height:{H+2*BL}mm;background:{bg}}}.card{{position:absolute;left:{o}mm;top:{o}mm}}'
        f'.mk{{position:absolute;left:0;top:0}}</style></head><body><div class="bl"></div>{card()}'
        f'<svg class="mk" width="{TW}mm" height="{TH}mm" viewBox="0 0 {TW} {TH}"><g stroke="#000" stroke-width=".15">{mk}</g></svg></body></html>')
