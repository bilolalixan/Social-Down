"""Beanberry product label 'Бриошь с курицей', 40 x 55 mm, print file with 3 mm bleed + crop marks."""
import json
W, H = 40, 55
BL, SL = 3, 10
INK, BG = '#111111', '#ffffff'
BB = json.load(open('beanberry.json'))
LW = 14.5  # logo width, mm
LH = LW * BB[2] / BB[1]

THERMO = ('<svg viewBox="0 0 24 40" width="1.6mm" height="2.7mm" fill="none" stroke="currentColor" stroke-width="2.4">'
          '<path d="M8 25V6a4 4 0 0 1 8 0v19a8 8 0 1 1-8 0z"/><circle cx="12" cy="31" r="3.6" fill="currentColor" stroke="none"/>'
          '<path d="M12 28V12"/></svg>')
CAL = ('<svg viewBox="0 0 40 40" width="2.5mm" height="2.5mm" fill="none" stroke="currentColor" stroke-width="2.6">'
       '<rect x="3" y="6" width="34" height="31" rx="5"/><path d="M3 15h34M12 2v8M28 2v8"/>'
       + ''.join(f'<rect x="{x}" y="{y}" width="3" height="3" fill="currentColor" stroke="none"/>' for y in (20, 26) for x in (11, 16.5, 22, 27.5))
       + '</svg>')

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
.lab{{position:absolute;width:{W}mm;height:{H}mm;background:{BG};color:{INK};font-family:"Inter",sans-serif;overflow:hidden;
 padding:3.6mm 3.5mm 0}}
.hd{{display:flex;align-items:center;gap:2mm}}
.hd i{{flex:1;height:.18mm;background:{INK}}}
.hd svg{{display:block;overflow:visible}}
h1{{margin-top:2.3mm;font-weight:700;font-size:18.6pt;line-height:.98;letter-spacing:-.02em}}
.sl{{margin-top:2.0mm;font-weight:600;font-size:5.9pt;line-height:1.2}}
.tx{{font-weight:400;font-size:5.75pt;line-height:1.24;letter-spacing:-.005em}}
.rl{{height:.18mm;background:{INK}}}
.row{{display:flex;margin:1.6mm 0 1.6mm}}
.cell{{flex:1;white-space:nowrap;display:flex;align-items:center;gap:1.3mm}}
.cell:first-child{{padding-right:1.6mm}}.cell+.cell{{border-left:.18mm solid {INK};padding-left:1.8mm}}
.cell .s{{font-size:3.85pt;line-height:1.1}}
.cell .b{{font-weight:700;font-size:6.5pt;line-height:1.1;margin-top:.5mm;letter-spacing:-.01em}}
.dt{{margin:1.8mm 0 0 1.1mm;font-weight:600;font-size:5.6pt}}
.box{{margin:1.2mm 1.1mm 0;height:3.4mm;border:.18mm solid {INK};border-radius:1.1mm}}
"""

def label(x, y):
    return (f'<div class="lab" style="left:{x}mm;top:{y}mm">'
            f'<div class="hd"><i></i><svg width="{LW}mm" height="{LH:.2f}mm" viewBox="0 0 {BB[1]} {BB[2]}" fill="{INK}"><path fill-rule="evenodd" d="{BB[0]}"/></svg><i></i></div>'
            '<h1>Бриошь<br>с курицей</h1>'
            '<div class="sl">Состав:</div>'
            '<div class="tx">Бриошь, куриное филе, сыр, маринованные огурцы, вяленые томаты, романо, соус.</div>'
            '<div class="rl" style="margin-top:1.9mm"></div>'
            f'<div class="row"><div class="cell">{THERMO}<div><div class="s">Условия хранения:</div><div class="b">+3 _ +8</div></div></div>'
            f'<div class="cell">{CAL}<div><div class="s">Срок годности:</div><div class="b">5 суток</div></div></div></div>'
            '<div class="rl"></div>'
            '<div class="dt">Дата приготовления:</div><div class="box"></div></div>')

FONT = '@font-face{font-family:Inter;src:local("Inter")}'
open('label.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:{W}mm {H}mm;margin:0}}</style></head><body>{label(0,0)}</body></html>')

TW, TH = W + 2 * (BL + SL), H + 2 * (BL + SL)
o = BL + SL
mk = ''
for x in (o, o + W):
    mk += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{TH-SL+1}" x2="{x}" y2="{TH}"/>'
for y in (o, o + H):
    mk += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{TW-SL+1}" y1="{y}" x2="{TW}" y2="{y}"/>'
marks = f'<svg style="position:absolute;left:0;top:0" width="{TW}mm" height="{TH}mm" viewBox="0 0 {TW} {TH}"><g stroke="#000" stroke-width=".15">{mk}</g></svg>'
bleed = f'<div style="position:absolute;left:{SL}mm;top:{SL}mm;width:{W+2*BL}mm;height:{H+2*BL}mm;background:{BG}"></div>'
open('label-print.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:{TW}mm {TH}mm;margin:0}}html,body{{background:#fff}}</style></head><body>{bleed}{label(o,o)}{marks}</body></html>')
print(TW, TH)
