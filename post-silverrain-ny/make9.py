import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']


def drop(h):
    return f'<svg width="{sw*h/sh:.0f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w):
    return f'<svg width="{w}" height="{wh*w/ww:.0f}" viewBox="0 0 {ww} {wh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;font-family:"SF Pro Display","Inter Display",sans-serif;-webkit-font-smoothing:antialiased;background-size:cover;background-position:center}
.s::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.42) 0%,rgba(0,0,0,.3) 40%,rgba(0,0,0,.3) 65%,rgba(0,0,0,.6) 100%)}
.c{position:absolute;z-index:1;border:1.2px solid rgba(255,255,255,.38);border-radius:50%}
.z{position:absolute;z-index:2}
.h{left:96px;font-size:84px;font-weight:400;letter-spacing:-.055em;line-height:1.04}
.t{right:96px;width:500px;font-size:35px;font-weight:400;letter-spacing:-.04em;line-height:1.22;color:rgba(255,255,255,.95)}
.sw{left:96px;bottom:120px;display:flex;align-items:center;gap:22px;font-size:25px;font-weight:400;letter-spacing:.08em;text-transform:uppercase;opacity:.85}
.sw i{display:block;width:90px;height:1px;background:#fff;position:relative}
.sw i::after{content:"";position:absolute;right:0;top:-6px;width:12px;height:12px;border-top:1px solid #fff;border-right:1px solid #fff;transform:rotate(45deg)}
'''


def circ(spec):
    return ''.join(f'<div class="c" style="width:{2*r}px;height:{2*r}px;left:{cx-r}px;top:{cy-r}px"></div>' for cx, cy, r in spec)


left = ('<section class="s" style="background-image:url(hq1.png)">'
        + circ([(560, 520, 620), (620, 1520, 640)]) +
        '<div class="z h" style="top:300px">Новогодний подарок<br>для близких</div>'
        '<div class="z t" style="top:600px">Тот, что запомнится<br>дольше любой вещи.</div>'
        '<div class="z h" style="top:860px">SPA-пакеты<br>Silver Rain</div>'
        '<div class="z t" style="top:1120px">Один, вдвоём или втроём.<br>И подарок каждому гостю.</div>'
        '<div class="z sw">Листайте<i></i></div></section>')
mid = ('<section class="s" style="background-image:url(hq2.png)">'
       + circ([(540, 600, 640)]) +
       '<div class="z" style="left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
       f'{drop(330)}<div style="margin-top:46px">{word(330)}</div>'
       '<div style="margin-top:140px;width:100px;height:1px;background:rgba(255,255,255,.5)"></div>'
       '<div style="margin-top:44px;font-size:78px;font-weight:400;letter-spacing:-.055em;line-height:1.04;text-align:center">Новогодние<br>подарки</div></div></section>')
right = ('<section class="s" style="background-image:url(hq3.png)">'
         + circ([(520, 560, 620), (460, 1540, 640)]) +
         '<div class="z h" style="top:300px">Не дарите вещи.<br>Дарите отдых.</div>'
         '<div class="z t" style="top:600px">Тепло, забота и время,<br>посвящённое себе.</div>'
         '<div class="z h" style="top:860px">Кому<br>подарить?</div>'
         '<div class="z t" style="top:1120px">Маме, сестре, подруге<br>или любимому человеку.</div>'
         '<div class="z sw">Листайте<i></i></div></section>')
open('covers2.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{left}{mid}{right}</body></html>')
