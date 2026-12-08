CSS = '''@font-face{font-family:PFI;src:url(Playfair_Display_ital_1.ttf)}
@font-face{font-family:PF;src:url(Playfair_Display_wght_400.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;background:#000 center/cover;font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased}
.s::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 16%,rgba(0,0,0,0) 46%,rgba(0,0,0,.82) 72%,rgba(0,0,0,.96) 100%)}
.z{position:absolute;z-index:2}
.top{left:80px;right:80px;top:70px;display:flex;justify-content:space-between;font-size:26px;font-weight:400;letter-spacing:-.005em}
.top .n{opacity:.5}
.txt{left:80px;right:80px;bottom:110px}
.h{font-family:PF;font-size:74px;line-height:1.08;letter-spacing:-.02em}
.h i{font-family:PFI;font-style:normal;color:#cfcfcf}
.ln{width:90px;height:2px;background:#fff;opacity:.6;margin-bottom:38px}
'''


def slide(n, bg, html):
    style = f'background-image:url({bg})' if bg else 'background:#0b0b0b'
    return (f'<section class="s" style="{style}"><div class="z top"><div>Bilol alixan</div><div class="n">0{n} / 04</div></div>'
            f'<div class="z txt"><div class="ln"></div>{html}</div></section>')


S = [
    slide(1, 'i1.png', '<div class="h">Biznes — bu <i>teatr</i>,<br>ish esa — <i>sahna</i>.</div>'),
    slide(2, 'i2.png', '<div class="h" style="font-size:58px;line-height:1.12">Mijoz kelganda o‘z rolini bajarolmagan, '
                       '<i>aktyor</i> ekanligini unutgan xodimlar — <i>oyliksiz</i>.</div>'),
    slide(3, 'i3.png', '<div class="h">Teatrlar esa —<br><i>kassasiz</i> qoladi.</div>'),
]
last = ('<section class="s" style="background:#0b0b0b"><div class="z top"><div>Bilol alixan</div><div class="n">04 / 04</div></div>'
        '<div class="z" style="left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">'
        '<div class="ln"></div>'
        '<div class="h" style="font-size:70px">Marketing va biznes haqida <i>sodda tilda</i>,<br>qiymatli insaytlar.</div>'
        '<div style="margin-top:56px;font-size:34px;line-height:1.4;color:#8a8a8a;letter-spacing:-.01em">Bunday postlarni o‘tkazib yubormaslik uchun<br>'
        '<span style="color:#fff">obuna bo‘ling.</span></div>'
        '<div style="margin-top:80px;display:inline-flex;align-self:flex-start;padding:20px 38px;border:1.5px solid rgba(255,255,255,.75);border-radius:100px;font-size:30px">Obuna bo‘lish</div>'
        '</div></section>')
open('c.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}{last}</body></html>')
