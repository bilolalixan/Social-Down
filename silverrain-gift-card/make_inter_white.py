"""Silver Rain gift card, 150 x 100 mm, in the style of the 'Happy Holidays' card reference."""
import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']
RED = '#111111'
PAPER = '#ffffff'


def logo(drop_mm, word_mm):
    return (f'<svg style="display:block;margin:0 auto" width="{sw*drop_mm/sh:.2f}mm" height="{drop_mm}mm" viewBox="0 0 {sw} {sh}" fill="{RED}"><path fill-rule="evenodd" d="{sd}"/></svg>'
            '<div class="wm">SILVER RAIN</div>'
            '<div class="hc">HEALTH CENTER</div>')


UZ = ('Ushbu sovgʻa — kundalik tashvishlardan biroz uzoqlashib, dam olish va oʻzingizga vaqt ajratish uchun taklifdir. '
      'Bali massaji sanʼati, ustalarimizning mehrli qoʻllari va betakror muhitimizdan bahramand boʻling. '
      'Ushbu lahzalar sizga huzur, yengillik va yangi kuch bagʻishlasin.')
RU = ('Этот подарок — приглашение остановиться, отдохнуть и посвятить время себе. '
      'Погрузитесь в атмосферу гармонии, насладитесь искусством балийского массажа и заботой наших мастеров. '
      'Пусть эти мгновения станут вашим временем наслаждения и восстановления.')


def card():
    return (f'<div class="card">'
            f'<div class="logo">{logo(13, 16.5)}</div>'
            '<div class="hd">Дорогой гость!</div>'
            f'<p>{RU}</p>'
            '<div class="orn"><i></i><b></b><i></i></div>'
            '<div class="hd">Hurmatli mehmon!</div>'
            f'<p>{UZ}</p>'
            '<div class="sig"><div class="s2"><span>С теплом и заботой · Mehr va eʼtibor bilan, Silver Rain</span></div></div></div>')


CSS = f'''@font-face{{font-family:PF;src:url(Playfair_Display_ital_1.ttf)}}
@font-face{{font-family:PR;src:url(Playfair_Display_regular.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.card{{position:relative;width:150mm;height:100mm;background:{PAPER};color:{RED};font-family:PF,serif;font-style:italic;
  display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;-webkit-font-smoothing:antialiased}}
.logo{{margin-bottom:4.5mm}}
.wm{{margin-top:1.4mm;font-family:'Inter Display','Inter',sans-serif;font-style:normal;font-weight:400;font-size:6.8pt;line-height:1;letter-spacing:.03em;text-indent:.03em;text-align:center}}
.hd{{font-size:10.5pt;margin-bottom:1.6mm}}
.hc{{margin-top:.4mm;line-height:1.2;font-family:'Inter Display','Inter',sans-serif;font-style:normal;font-weight:500;font-size:3.1pt;letter-spacing:.16em;text-indent:.16em;text-align:center}}
.sig{{margin-top:5mm}}
.s1{{font-size:8.6pt;line-height:1.2}}
.s2{{display:flex;align-items:center;gap:3mm;margin-top:.8mm}}
.s2 span{{font-size:7.6pt;opacity:.85}}
.s2 i{{display:block;width:12mm;height:.2mm;background:{RED};opacity:.55}}
p{{font-size:7.6pt;line-height:1.5;letter-spacing:0;max-width:132mm;text-wrap:balance}}
.orn{{display:flex;align-items:center;gap:2.2mm;margin:3.8mm 0}}
.orn i{{display:block;width:14mm;height:.2mm;background:{RED};opacity:.55}}
.orn b{{display:block;width:1.3mm;height:1.3mm;background:{RED};transform:rotate(45deg);opacity:.8}}
'''
BL = 3     # bleed, mm
SL = 10    # slug for crop marks, mm
trim = f'''@page{{size:150mm 100mm;margin:0}}html,body{{width:150mm;height:100mm;background:{PAPER}}}'''
open('card-inter-white.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{trim}</style></head><body>{card()}</body></html>')

W, H = 150 + 2 * (BL + SL), 100 + 2 * (BL + SL)
o = BL + SL
marks = ''
for x in (o, o + 150):
    marks += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{H-SL+1}" x2="{x}" y2="{H}"/>'
for y in (o, o + 100):
    marks += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{W-SL+1}" y1="{y}" x2="{W}" y2="{y}"/>'
prn = (f'@page{{size:{W}mm {H}mm;margin:0}}html,body{{width:{W}mm;height:{H}mm;background:#fff}}'
       f'.bleed{{position:absolute;left:{SL}mm;top:{SL}mm;width:{150+2*BL}mm;height:{100+2*BL}mm;background:{PAPER}}}'
       f'.card{{position:absolute;left:{o}mm;top:{o}mm}}.mk{{position:absolute;left:0;top:0}}')
open('card-inter-white-print.html', 'w').write(
    f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{prn}</style></head><body><div class="bleed"></div>{card()}'
    f'<svg class="mk" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}"><g stroke="#000" stroke-width=".15">{marks}</g></svg></body></html>')
