"""Three illustrated versions of the New Year packages page (A4), all with 2027."""
import math
from make import CSS, body, BG

W, H = 794, 1123
TITLE_OLD = '<div class="title">Новогодние<br>пакеты</div>'
TITLE_NEW = '<div class="title">Новогодние<br>пакеты <span style="opacity:.55">2027</span></div>'
BODY = body.replace(TITLE_OLD, TITLE_NEW)
GRAIN = ('<svg class="layer" width="794" height="1123" style="mix-blend-mode:overlay;opacity:.35">'
         '<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gr)"/></svg>')
EXTRA_CSS = '.layer{position:absolute;left:0;top:0;pointer-events:none}.pg>*:not(.layer){z-index:2}'


# 1) Art-deco fan pattern, embossed into the maroon (like the third reference)
def deco(R=66, lines=13):
    out = []
    rows = int(H / (R * .62)) + 3
    cols = int(W / (2 * R)) + 3
    for r in range(rows):
        cy = r * R * .62 - R * .2
        for c in range(cols):
            cx = c * 2 * R - (R if r % 2 else 0)
            g = [f'<path d="M{cx-R:.1f},{cy:.1f} A{R},{R} 0 0 1 {cx+R:.1f},{cy:.1f} Z" fill="{BG}"/>']
            seg = [f'M{cx-R:.1f},{cy:.1f} A{R},{R} 0 0 1 {cx+R:.1f},{cy:.1f}',
                   f'M{cx-R*.62:.1f},{cy:.1f} A{R*.62:.1f},{R*.62:.1f} 0 0 1 {cx+R*.62:.1f},{cy:.1f}']
            for k in range(1, lines):
                a = math.pi * k / lines
                seg.append(f'M{cx:.1f},{cy:.1f} L{cx-R*math.cos(a):.1f},{cy-R*math.sin(a):.1f}')
            d = ' '.join(seg)
            g.append(f'<path d="{d}" fill="none" stroke="rgba(0,0,0,.42)" stroke-width="1.1" transform="translate(.7,.7)"/>')
            g.append(f'<path d="{d}" fill="none" stroke="rgba(255,190,170,.13)" stroke-width=".9"/>')
            out.append(''.join(g))
    return f'<svg class="layer" width="{W}" height="{H}">' + ''.join(out) + '</svg>'


# 2) Tartan frame around the page (like the first reference)
def tartan(frame=26):
    """Hand-built tartan: plain vector stripes, rotated 45 degrees and clipped to the border."""
    sett = [  # (width, colour, opacity) across one repeat
        (26, '#1b2d28', 1), (3, '#0a0a0a', .9), (14, '#7a0c10', 1), (1.6, '#dccb93', 1), (14, '#7a0c10', 1),
        (3, '#0a0a0a', .9), (26, '#1b2d28', 1), (5, '#0a0a0a', .75), (1.6, '#b5141c', 1), (5, '#0a0a0a', .75)]
    tile = sum(t[0] for t in sett)
    span = 1500  # big enough to cover the page after rotation
    v, h = [], []
    start = -span
    while start < span:
        x = start
        for w, col, op in sett:
            v.append(f'<rect x="{x:.2f}" y="{-span}" width="{w}" height="{2*span}" fill="{col}" fill-opacity="{op}"/>')
            h.append(f'<rect x="{-span}" y="{x:.2f}" width="{2*span}" height="{w}" fill="{col}" fill-opacity="{op*.5:.2f}"/>')
            x += w
        start += tile
    f = frame
    clip = (f'M0,0 H{W} V{H} H0 Z M{f},{f} V{H-f} H{W-f} V{f} Z')
    return (f'<svg class="layer" width="{W}" height="{H}"><defs><clipPath id="fc"><path d="{clip}" clip-rule="evenodd"/></clipPath></defs>'
            f'<g clip-path="url(#fc)"><rect width="{W}" height="{H}" fill="#1b2d28"/>'
            f'<g transform="translate({W/2},{H/2}) rotate(45)">' + ''.join(v) + ''.join(h) + '</g></g>'
            f'<rect x="{f+.5}" y="{f+.5}" width="{W-2*f-1}" height="{H-2*f-1}" fill="none" stroke="#dccb93" stroke-opacity=".6" stroke-width=".8"/></svg>')


# 3) Soft blurred Christmas tree glowing behind the page (like the second reference)
def tree():
    cx = 397
    # one smooth silhouette: tip, three curling tiers, trunk
    d = (f'M{cx},120 C{cx+40},260 {cx+90},330 {cx+150},370 C{cx+95},380 {cx+70},375 {cx+60},372 '
         f'C{cx+120},470 {cx+190},540 {cx+250},585 C{cx+170},600 {cx+130},592 {cx+110},588 '
         f'C{cx+180},700 {cx+260},780 {cx+320},830 C{cx+200},860 {cx+110},850 {cx+55},842 '
         f'L{cx+55},1010 L{cx-55},1010 L{cx-55},842 '
         f'C{cx-110},850 {cx-200},860 {cx-320},830 C{cx-260},780 {cx-180},700 {cx-110},588 '
         f'C{cx-130},592 {cx-170},600 {cx-250},585 C{cx-190},540 {cx-120},470 {cx-60},372 '
         f'C{cx-70},375 {cx-95},380 {cx-150},370 C{cx-90},330 {cx-40},260 {cx},120 Z')
    return (f'<svg class="layer" width="{W}" height="{H}"><defs><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>'
            '<linearGradient id="tg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9e92" stop-opacity=".42"/>'
            '<stop offset=".7" stop-color="#b8322c" stop-opacity=".38"/><stop offset="1" stop-color="#7a1210" stop-opacity=".3"/></linearGradient></defs>'
            f'<path d="{d}" fill="url(#tg)" filter="url(#bl)"/></svg>')


for name, layer in (('deco', deco()), ('tartan', tartan()), ('tree', tree())):
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA_CSS}</style></head><body>'
            f'<div class="pg">{layer}{"" if name == "tartan" else GRAIN}{BODY}</div></body></html>')
    open(f'menu-{name}.html', 'w').write(html)
