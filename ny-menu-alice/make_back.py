"""Back side of the half-A4 Beanberry menu (105 x 297 mm): small centred logo on a cheese-hole pattern."""
import json, random, math
W, H = 105, 297
BL, SL = 3, 10
CREAM, INK = '#f3e9de', '#111111'
HOLE, SHADE = '#e6d8c6', '#d5c4ae'
BB = json.load(open('beanberry.json'))
LOGO_W = 36

random.seed(27)
holes = []
# area including bleed, in mm relative to the trim box
x0, y0, x1, y1 = -BL, -BL, W + BL, H + BL
clear = (W / 2, H / 2, 30, 14)  # keep the logo area free: cx, cy, half-width, half-height
for _ in range(6000):
    r = random.choice([1.2, 1.6, 2.2, 3, 3.8, 4.8, 6, 7.5, 9.5]) * random.uniform(.85, 1.15)
    cx, cy = random.uniform(x0 - 4, x1 + 4), random.uniform(y0 - 4, y1 + 4)
    if abs(cx - clear[0]) < clear[2] + r and abs(cy - clear[1]) < clear[3] + r:
        continue
    if any(math.hypot(cx - a, cy - b) < r + c + 1.6 for a, b, c in holes):
        continue
    holes.append((cx, cy, r))
    if len(holes) > 260:
        break


def svg_holes(ox, oy):
    out = []
    for i, (cx, cy, r) in enumerate(holes):
        x, y = cx + ox, cy + oy
        out.append(f'<clipPath id="c{i}"><circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/></clipPath>'
                   f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{HOLE}"/>'
                   f'<circle cx="{x+r*.28:.2f}" cy="{y+r*.3:.2f}" r="{r:.2f}" fill="{CREAM}" clip-path="url(#c{i})" opacity=".55"/>'
                   f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{SHADE}" stroke-width=".18"/>')
    return ''.join(out)


def logo():
    h = LOGO_W * BB[2] / BB[1]
    return (f'<svg style="position:absolute;left:{(W-LOGO_W)/2}mm;top:{(H-h)/2:.2f}mm" width="{LOGO_W}mm" height="{h:.2f}mm" '
            f'viewBox="0 0 {BB[1]} {BB[2]}" fill="{INK}"><path fill-rule="evenodd" d="{BB[0]}"/></svg>')


# trim-size file
card = (f'<div style="position:relative;width:{W}mm;height:{H}mm;overflow:hidden;background:{CREAM}">'
        f'<svg style="position:absolute;left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{svg_holes(0, 0)}</svg>{logo()}</div>')
open('back.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0}}@page{{size:{W}mm {H}mm;margin:0}}</style></head><body>{card}</body></html>')

# print file with bleed and crop marks
TW, TH = W + 2 * (BL + SL), H + 2 * (BL + SL)
o = BL + SL
mk = ''
for x in (o, o + W):
    mk += f'<line x1="{x}" y1="0" x2="{x}" y2="{SL-1}"/><line x1="{x}" y1="{TH-SL+1}" x2="{x}" y2="{TH}"/>'
for y in (o, o + H):
    mk += f'<line x1="0" y1="{y}" x2="{SL-1}" y2="{y}"/><line x1="{TW-SL+1}" y1="{y}" x2="{TW}" y2="{y}"/>'
art = (f'<svg style="position:absolute;left:0;top:0" width="{TW}mm" height="{TH}mm" viewBox="0 0 {TW} {TH}">'
       f'<defs><clipPath id="bleed"><rect x="{SL}" y="{SL}" width="{W+2*BL}" height="{H+2*BL}"/></clipPath></defs>'
       f'<rect x="{SL}" y="{SL}" width="{W+2*BL}" height="{H+2*BL}" fill="{CREAM}"/>'
       f'<g clip-path="url(#bleed)">{svg_holes(o, o)}</g><g stroke="#000" stroke-width=".15">{mk}</g></svg>')
lg = logo().replace(f'left:{(W-LOGO_W)/2}mm', f'left:{o+(W-LOGO_W)/2}mm').replace(f'top:{(H-LOGO_W*BB[2]/BB[1])/2:.2f}mm', f'top:{o+(H-LOGO_W*BB[2]/BB[1])/2:.2f}mm')
open('back-print.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;padding:0}}@page{{size:{TW}mm {TH}mm;margin:0}}html,body{{background:#fff}}</style></head><body><div style="position:relative">{art}{lg}</div></body></html>')
print(len(holes))
