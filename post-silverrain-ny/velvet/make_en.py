import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']


def drop(h):
    return f'<svg width="{sw*h/sh:.1f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w):
    return f'<svg width="{w}" height="{wh*w/ww:.1f}" viewBox="0 0 {ww} {wh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


CSS = '''@font-face{font-family:OR;src:url(InstrumentSerif-Regular.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;background:#050505;position:relative;overflow:hidden;font-family:"Inter Display","Inter",sans-serif;color:#fff}
.ph{position:absolute;left:36px;top:36px;width:1008px;height:1368px;border-radius:46px;overflow:hidden;background:url(bg.png) center/cover;filter:saturate(.92) contrast(1.05) brightness(.9)}
.sh{position:absolute;left:36px;top:36px;width:1008px;height:1368px;border-radius:46px;background:radial-gradient(ellipse 60% 40% at 50% 46%,rgba(30,0,0,.35),rgba(30,0,0,0) 75%),linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,.05) 25%,rgba(0,0,0,.05) 75%,rgba(0,0,0,.4) 100%)}
.t{position:absolute;color:#fff;text-transform:uppercase;font-size:23px;line-height:1.05;letter-spacing:.005em;text-shadow:0 0 14px rgba(0,0,0,.45)}
.logo{position:absolute;left:0;right:0;top:92px;display:flex;flex-direction:column;align-items:center;filter:drop-shadow(0 0 12px rgba(0,0,0,.35))}
h1{position:absolute;left:0;right:0;top:470px;text-align:center;font-family:OR;font-weight:400;font-size:250px;line-height:.78;letter-spacing:-.045em;text-shadow:0 2px 30px rgba(0,0,0,.35)}
.date{position:absolute;top:888px;font-size:33px;font-weight:400;letter-spacing:-.01em;text-transform:uppercase;text-shadow:0 0 14px rgba(0,0,0,.5)}
.f{position:absolute;bottom:84px;font-size:17px;line-height:1.1;text-transform:uppercase;opacity:.92;text-shadow:0 0 10px rgba(0,0,0,.5)}
.grain{position:absolute;inset:0;opacity:.22;mix-blend-mode:overlay}
'''
html = ('<div class="ph"></div><div class="sh"></div>'
        f'<div class="logo">{drop(96)}<div style="margin-top:12px">{word(124)}</div></div>'
        '<div class="t" style="left:440px;top:330px">Time<br>for yourself</div>'
        '<div class="t" style="left:96px;top:410px">Warm<br>escape</div>'
        '<div class="t" style="left:820px;top:430px">Care for<br>loved ones</div>'
        '<h1>New Year<br>Gifts</h1>'
        '<div class="date" style="left:250px">Holiday season</div><div class="date" style="left:640px">2027</div>'
        '<div class="t" style="left:120px;top:960px">Calm<br>&amp; comfort</div>'
        '<div class="t" style="left:760px;top:1000px">A gift for<br>every guest</div>'
        '<div class="t" style="left:470px;top:1100px">Scent of<br>the season</div>'
        '<div class="f" style="left:84px">Silver Rain<br>Est. 2011</div>'
        '<div class="f" style="left:470px">Spa &amp; wellness<br>Tashkent</div>'
        '<div class="f" style="right:84px;text-align:left">The One · The Duo<br>The Trio</div>'
        '<svg class="grain" width="1080" height="1440"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
        '<feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.2 -.1"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>')
open('p-en.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
