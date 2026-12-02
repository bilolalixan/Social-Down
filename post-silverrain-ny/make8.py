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
.s::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,.2) 35%,rgba(0,0,0,.25) 60%,rgba(0,0,0,.7) 100%)}
.z{position:absolute;z-index:2}
.h{font-size:92px;font-weight:300;letter-spacing:-.045em;line-height:1.02}
.t{margin-top:34px;font-size:34px;font-weight:300;line-height:1.38;letter-spacing:-.01em;color:rgba(255,255,255,.88)}
.sw{margin-top:56px;display:inline-flex;align-items:center;gap:22px;font-size:26px;font-weight:400;letter-spacing:.08em;text-transform:uppercase;opacity:.85}
.sw i{display:block;width:90px;height:1px;background:#fff;position:relative}
.sw i::after{content:"";position:absolute;right:0;top:-6px;width:12px;height:12px;border-top:1px solid #fff;border-right:1px solid #fff;transform:rotate(45deg)}
.top{top:110px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:27px;font-weight:300;opacity:.75}
'''
left = ('<section class="s" style="background-image:url(hq1.png)">'
        '<div class="z top"><div>Для троих</div></div>'
        '<div class="z" style="left:90px;right:90px;bottom:150px">'
        '<div class="h">Подарок<br>для близких</div>'
        '<div class="t">Маме, сестре и подруге:<br>время, посвящённое себе.</div>'
        '<div class="sw">Листайте<i></i></div></div></section>')
mid = ('<section class="s" style="background-image:url(hq2.png)">'
       '<div class="z" style="left:0;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
       f'{drop(330)}<div style="margin-top:46px">{word(330)}</div>'
       '<div style="margin-top:150px;width:100px;height:1px;background:rgba(255,255,255,.5)"></div>'
       '<div class="h" style="margin-top:44px;font-size:80px;text-align:center">Новогодние<br>подарки</div></div></section>')
right = ('<section class="s" style="background-image:url(hq3.png)">'
         '<div class="z top"><div>Для одного</div></div>'
         '<div class="z" style="left:90px;right:90px;bottom:150px;text-align:right">'
         '<div class="h">Кому<br>подарить?</div>'
         '<div class="t">Один, вдвоём или втроём.<br>Отдых, который запомнится.</div>'
         '<div class="sw">Листайте<i></i></div></div></section>')
open('covers2.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{left}{mid}{right}</body></html>')
