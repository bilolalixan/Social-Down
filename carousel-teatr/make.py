"""Cinematic layout: image on top like a film still, the line below on black like a subtitle; each slide is an 'act'."""
CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;background:#000;font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased}
.img{position:absolute;left:0;top:0;width:1080px;height:1100px;background:center/cover}
.cap{position:absolute;left:90px;right:90px;top:1100px;bottom:0;display:flex;flex-direction:column;justify-content:center}
.act{font-size:24px;font-weight:400;letter-spacing:.32em;text-transform:uppercase;color:#7a7a7a;margin-bottom:22px}
.t{font-weight:300;font-size:54px;line-height:1.18;letter-spacing:-.03em}
.t span{color:#8c8c8c}
.end{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 90px}
'''


def slide(img, act, text):
    return (f'<section class="s"><div class="img" style="background-image:url({img})"></div>'
            f'<div class="cap"><div class="act">{act}</div><div class="t">{text}</div></div></section>')


S = [
    slide('w1.png', 'I akt', 'Biznes — bu teatr, <span>ish esa — sahna.</span>'),
    slide('w2.png', 'II akt', '<i style="font-style:normal;font-size:44px">Mijoz kelganda o‘z rolini bajarolmagan, aktyor ekanligini unutgan xodimlar — <span>oyliksiz.</span></i>'),
    slide('w3.png', 'III akt', 'Teatrlar esa — <span>kassasiz qoladi.</span>'),
    ('<section class="s"><div class="end"><div class="act">Parda</div>'
     '<div class="t" style="font-weight:400;font-size:62px;line-height:1.15">Marketing va biznes haqidagi sodda tildagi, qiymatli insaytlar uchun '
     '<span>obuna bo‘ling.</span></div></div></section>'),
]
open('c.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
