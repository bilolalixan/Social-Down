CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;background:#000 center/cover;font-family:"Inter Display","Inter",sans-serif;-webkit-font-smoothing:antialiased;
  display:flex;align-items:center;justify-content:center;text-align:center}
.t{max-width:860px;font-weight:300;font-size:60px;line-height:1.2;letter-spacing:-.03em}
'''


def slide(bg, text, extra=''):
    style = f'background-image:url({bg})' if bg else 'background:#000'
    return f'<section class="s" style="{style}"><div class="t" style="{extra}">{text}</div></section>'


S = [
    slide('i1.png', 'Biznes — bu teatr,<br>ish esa — sahna.'),
    slide('i2.png', 'Mijoz kelganda o‘z rolini bajarolmagan,<br>aktyor ekanligini unutgan xodimlar —<br>oyliksiz.', 'font-size:52px'),
    slide('i3.png', 'Teatrlar esa — kassasiz qoladi.'),
    slide('', 'Marketing va biznes haqidagi<br>sodda tildagi, qiymatli insaytlar uchun<br><span style="color:#8a8a8a">obuna bo‘ling.</span>',
          'font-weight:400;font-size:52px'),
]
open('c.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
