"""Silver Rain gift card, 150 x 100 mm, in the style of the 'Happy Holidays' card reference."""
import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']
RED = '#111111'
PAPER = '#fbf8f1'


def logo(drop_mm, word_mm):
    return (f'<svg style="display:block;margin:0 auto" width="{sw*drop_mm/sh:.2f}mm" height="{drop_mm}mm" viewBox="0 0 {sw} {sh}" fill="{RED}"><path fill-rule="evenodd" d="{sd}"/></svg>'
            f'<svg style="display:block;margin:2.2mm auto 0" width="{word_mm}mm" height="{wh*word_mm/ww:.2f}mm" viewBox="0 0 {ww} {wh}" fill="{RED}"><path fill-rule="evenodd" d="{wd}"/></svg>')


UZ = ['Ushbu sovgʻa — kundalik tashvishlardan biroz uzoqlashib, dam olish va oʻzingizga vaqt ajratish uchun taklifdir.',
      'Bali massaji sanʼati, ustalarimizning mehrli qoʻllari va betakror muhitimizdan bahramand boʻling.',
      'Ushbu lahzalar sizga huzur, yengillik va yangi kuch bagʻishlasin.']
RU = ['Этот подарок — приглашение остановиться, отдохнуть и посвятить время себе.',
      'Погрузитесь в атмосферу гармонии, насладитесь искусством балийского массажа и заботой наших мастеров.',
      'Пусть эти мгновения станут вашим временем наслаждения и восстановления.']


def col(head, paras, sig):
    ps = ''.join(f'<p>{x}</p>' for x in paras)
    return f'<div class="col"><div class="hd">{head}</div>{ps}<div class="sig">{sig}</div></div>'


def card():
    return (f'<div class="card">'
            f'<div class="logo">{logo(11.5, 23)}</div>'
            '<div class="cols">'
            + col('Дорогой гость!', RU, 'С теплом и заботой, Silver Rain')
            + '<div class="vr"></div>'
            + col('Hurmatli mehmon!', UZ, 'Mehr va eʼtibor bilan, Silver Rain')
            + '</div></div>')


CSS = f'''@font-face{{font-family:PF;src:url(Playfair_Display_ital_1.ttf)}}
@font-face{{font-family:PR;src:url(Playfair_Display_regular.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
.card{{position:relative;width:150mm;height:100mm;background:{PAPER};color:{RED};font-family:PF,serif;font-style:italic;
  display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;-webkit-font-smoothing:antialiased}}
.card{{justify-content:flex-start;padding-top:9mm}}
.logo{{margin-bottom:6.5mm}}
.cols{{display:flex;width:128mm;height:56mm;text-align:left}}
.col{{flex:1;display:flex;flex-direction:column}}
.vr{{width:.2mm;background:{RED};opacity:.35;margin:0 7mm}}
.hd{{font-size:11pt;margin-bottom:2.6mm}}
p{{font-size:7.5pt;line-height:1.5;margin-bottom:1.6mm}}
.sig{{margin-top:auto;font-size:8.2pt}}
'''
BL = 3     # bleed, mm
SL = 10    # slug for crop marks, mm
trim = f'''@page{{size:150mm 100mm;margin:0}}html,body{{width:150mm;height:100mm;background:{PAPER}}}'''
open('card.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{trim}</style></head><body>{card()}</body></html>')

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
open('card-print.html', 'w').write(
    f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{prn}</style></head><body><div class="bleed"></div>{card()}'
    f'<svg class="mk" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}"><g stroke="#000" stroke-width=".15">{marks}</g></svg></body></html>')
