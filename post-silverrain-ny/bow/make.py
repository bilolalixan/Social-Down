import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']
CREAM = '#f8e7c2'


def drop(h):
    return f'<svg width="{sw*h/sh:.1f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="{CREAM}" style="display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w):
    return f'<svg width="{w}" height="{wh*w/ww:.1f}" viewBox="0 0 {ww} {wh}" fill="{CREAM}" style="display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


CSS = f'''@font-face{{font-family:G;src:url(Gabriela.ttf)}}
@font-face{{font-family:C;src:url(Cormorant.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#000}}
.s{{position:relative;width:1080px;height:1440px;overflow:hidden;background:url(bow.png) center/cover;color:{CREAM}}}
.s::after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 50% 32%,rgba(40,0,4,.35),rgba(40,0,4,0) 70%),linear-gradient(180deg,rgba(30,0,3,.35),rgba(30,0,3,0) 30%,rgba(30,0,3,0) 70%,rgba(30,0,3,.35))}}
.z{{position:absolute;z-index:2;left:0;right:0;display:flex;flex-direction:column;align-items:center;text-align:center}}
.glow{{filter:drop-shadow(0 2px 10px rgba(40,0,0,.55)) drop-shadow(0 0 20px rgba(255,196,120,.4)) drop-shadow(0 0 2px rgba(255,220,170,.6))}}
.small{{font-family:C;font-weight:500;font-size:27px;letter-spacing:.32em;text-transform:uppercase;line-height:1.5}}
.big{{font-family:G;font-size:150px;line-height:.92;letter-spacing:-.01em}}
.sub{{font-family:C;font-weight:500;font-size:34px;line-height:1.3;letter-spacing:.01em}}
'''
html = (f'<section class="s">'
        f'<div class="z glow" style="top:86px">{drop(118)}<div style="margin-top:16px">{word(150)}</div></div>'
        '<div class="z glow" style="top:345px"><div class="small">Новый год · 2027</div>'
        '<div class="big" style="margin-top:34px">Новогодние<br>подарки</div>'
        '<div class="sub" style="margin-top:38px">Подарите близким отдых,<br>тепло и заботу</div></div>'
        '</section>')
open('bow.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
