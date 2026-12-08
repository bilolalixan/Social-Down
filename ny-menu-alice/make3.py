"""Variant 3: double-frame card (third reference), burgundy and ivory colourways."""
import sys
W, H = 99, 210
BL, SL = 3, 10
BURG, CREAM = '#5a0f18', '#f3e9de'
SCHEMES = {'burgundy': (BURG, CREAM), 'ivory': (CREAM, BURG), 'white': ('#ffffff', '#111111'), 'black': ('#0d0d0d', '#ffffff'), 'cream-black': (CREAM, '#111111'), 'burgundy-line': (BURG, CREAM), 'cream-line': (CREAM, '#111111'), 'cream-line-beanberry': (CREAM, '#111111')}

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
@font-face{{font-family:GR;src:url(Cormorant_Garamond_wght_500.ttf)}}
@font-face{{font-family:GRI;src:url(Cormorant_Garamond_ital_500.ttf)}}
@font-face{{font-family:GV;src:url(GreatVibes.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.card{{position:relative;width:{W}mm;height:{H}mm;overflow:hidden;background:{bg};color:{ink};text-align:center;-webkit-font-smoothing:antialiased}}
.vl{{position:absolute;left:11mm;top:-4mm;bottom:-4mm;width:.3mm;background:{ink}}}
.ln .big,.ln .sub,.ln .list{{left:11mm;right:0}}
.bb{{position:absolute;left:5.5mm;top:150mm;width:0;height:0}}
.bb svg{{position:absolute;left:0;top:0;transform:translate(-50%,-50%) rotate(-90deg)}}
.lg .nm{{font-family:GR;font-size:14pt;letter-spacing:.01em;text-transform:none;line-height:1.15}}.lg .pr{{font-family:GRI;font-size:11pt;margin-top:.4mm;opacity:.75}}.lg .big{{top:22mm;font-size:31pt}}.lg .sub{{top:52mm;font-family:GR;font-size:8pt}}.lg .list{{top:67mm}}.lg .dv{{margin:3.3mm auto}}
.f1{{position:absolute;inset:4.5mm;border:1.1mm solid {ink}}}
.f2{{position:absolute;inset:6.8mm;border:.3mm solid {ink}}}
.big{{position:absolute;left:0;right:0;top:20mm;font-family:CGI;font-size:44pt;line-height:1;letter-spacing:-.01em}}
.sub{{position:absolute;left:0;right:0;top:59mm;font-family:CG;font-size:7pt;letter-spacing:.3em;text-indent:.3em}}
.list{{position:absolute;left:12mm;right:12mm;top:74mm}}
.grp .it:last-child{{margin-bottom:0}}
.dv{{display:flex;align-items:center;justify-content:center;gap:1.6mm;margin:4.2mm auto;color:{ink}}}
.dv i{{display:block;width:9mm;height:.22mm;background:currentColor;opacity:.55}}
.dv svg{{display:block;width:4.2mm;height:4.2mm}}
.it{{margin-bottom:3mm}}
.nm{{font-family:CG;font-size:9.4pt;letter-spacing:.07em;text-transform:uppercase;line-height:1.2}}
.pr{{font-family:CGI;font-size:9pt;margin-top:.8mm;opacity:.9}}
.sig{{position:absolute;left:0;right:0;bottom:22mm}}
.sig .s{{font-family:GV;font-size:19pt;line-height:1}}
.sig .d{{font-family:PB;font-size:6.6pt;letter-spacing:.14em;margin-top:1.2mm}}
'''


import json as _j
BB = _j.load(open('beanberry.json'))


def card(line=False, logo=False):
    body = '<div class="dv"><i></i><svg viewBox="0 0 24 24"><path d="M12,12L12.00,2.00M12.00,6.00L9.94,3.55M12.00,6.00L14.06,3.55M12,12L20.66,7.00M17.20,9.00L18.29,5.99M17.20,9.00L20.35,9.56M12,12L20.66,17.00M17.20,15.00L20.35,14.44M17.20,15.00L18.29,18.01M12,12L12.00,22.00M12.00,18.00L14.06,20.45M12.00,18.00L9.94,20.45M12,12L3.34,17.00M6.80,15.00L5.71,18.01M6.80,15.00L3.65,14.44M12,12L3.34,7.00M6.80,9.00L3.65,9.56M6.80,9.00L5.71,5.99" fill="none" stroke="currentColor" stroke-width="1.1" stroke-linecap="round"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/></svg><i></i></div>'.join('<div class="grp">' + ''.join(f'<div class="it"><div class="nm">{n}</div><div class="pr">{p}</div></div>' for n, p in g) + '</div>' for g in GROUPS)
    return ('<div class="card' + (' ln' if line else '') + (' lg' if logo else '') + '">' + ('<div class="vl"></div>' if line else '<div class="f1"></div><div class="f2"></div>') + (('<div class="big">Новогоднее<br>меню</div><div class="sub">ЧУДЕСА АЛИСЫ</div>') if logo else '<div class="big">Чудеса<br>Алисы</div><div class="sub">НОВОГОДНЕЕ МЕНЮ</div>')
            + f'<div class="list">{body}</div>' + (f'<div class="bb"><svg viewBox="0 0 {BB[1]} {BB[2]}" width="34mm" height="{34*BB[2]/BB[1]:.2f}mm" fill="currentColor"><path fill-rule="evenodd" d="{BB[0]}"/></svg></div>' if logo else '') + '</div>')


TW, TH = W + 2 * (BL + SL), H + 2 * (BL + SL)
o = BL + SL
mk = ''
for x in (o, o + W):
    mk += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{TH-SL+1}" x2="{x}" y2="{TH}"/>'
for y in (o, o + H):
    mk += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{TW-SL+1}" y1="{y}" x2="{TW}" y2="{y}"/>'
for name, (bg, ink) in SCHEMES.items():
    c = css(bg, ink)
    open(f'menu3-{name}.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{c}@page{{size:{W}mm {H}mm;margin:0}}html,body{{background:{bg}}}</style></head><body>{card('-line' in name, name.endswith('-beanberry'))}</body></html>')
    open(f'menu3-{name}-print.html', 'w').write(
        f'<!doctype html><html><head><meta charset="utf-8"><style>{c}@page{{size:{TW}mm {TH}mm;margin:0}}html,body{{background:#fff}}'
        f'.bl{{position:absolute;left:{SL}mm;top:{SL}mm;width:{W+2*BL}mm;height:{H+2*BL}mm;background:{bg}}}.card{{position:absolute;left:{o}mm;top:{o}mm}}'
        f'.mk{{position:absolute;left:0;top:0}}.blv{{position:absolute;left:{o+11}mm;top:{SL}mm;width:.3mm;height:{H+2*BL}mm;background:{ink}}}</style></head><body><div class="bl"></div>' + ('<div class="blv"></div>' if '-line' in name else '') + f'{card('-line' in name, name.endswith('-beanberry'))}'
        f'<svg class="mk" width="{TW}mm" height="{TH}mm" viewBox="0 0 {TW} {TH}"><g stroke="#000" stroke-width=".15">{mk}</g></svg></body></html>')
