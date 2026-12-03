import json
P = json.load(open('/tmp/claude-0/-home-user-Social-Down/43c41a0e-1397-56a9-ae81-7fcc7bd40cc6/scratchpad/lock/paths.json'))
sd, sw, sh = P['sym']
wd, ww, wh = P['wm']


B = json.load(open('bali.json'))['bali']


def bali(w):
    bd, bw, bh = B
    return f'<svg width="{w}" height="{bh*w/bw:.1f}" viewBox="0 0 {bw} {bh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{bd}"/></svg>'


def drop(h):
    return f'<svg width="{sw*h/sh:.1f}" height="{h}" viewBox="0 0 {sw} {sh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{sd}"/></svg>'


def word(w):
    return f'<svg width="{w}" height="{wh*w/ww:.1f}" viewBox="0 0 {ww} {wh}" fill="#fff" style="display:block"><path fill-rule="evenodd" d="{wd}"/></svg>'


CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{position:relative;width:1080px;height:1440px;overflow:hidden;color:#fff;font-family:"SF Pro Display","Inter Display",sans-serif;-webkit-font-smoothing:antialiased;background-size:cover;background-position:center}
.s::after{content:"";position:absolute;inset:0;background:var(--g)}
.z{position:absolute;z-index:2}
.sh{text-shadow:0 0 22px rgba(0,20,10,.45)}
.h{left:96px;font-size:84px;font-weight:400;letter-spacing:-.055em;line-height:1.04}
.t{right:96px;width:500px;font-size:35px;font-weight:400;letter-spacing:-.04em;line-height:1.22;color:rgba(255,255,255,.95)}
.sw{left:96px;bottom:110px;display:flex;align-items:center;gap:22px;font-size:25px;font-weight:400;letter-spacing:.08em;text-transform:uppercase;opacity:.9}
.sw i{display:block;width:90px;height:1px;background:#fff;position:relative}
.sw i::after{content:"";position:absolute;right:0;top:-6px;width:12px;height:12px;border-top:1px solid #fff;border-right:1px solid #fff;transform:rotate(45deg)}
/* package slides */
.top{top:90px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:300}
.qtag{display:inline-block;font-size:24px;font-weight:400;letter-spacing:.04em;padding:9px 20px;border:1.5px solid rgba(255,255,255,.6);border-radius:100px;margin-bottom:28px}
.qh{font-size:104px;font-weight:400;letter-spacing:-.045em;line-height:1}
.sub{margin-top:18px;font-size:31px;font-weight:300;letter-spacing:-.01em;color:rgba(255,255,255,.88)}
.rows{list-style:none;border-top:1px solid rgba(255,255,255,.3)}
.rows li{display:flex;justify-content:space-between;align-items:baseline;gap:20px;padding:19px 0;border-bottom:1px solid rgba(255,255,255,.3);font-size:31px;font-weight:300;line-height:1.25}
.rows li b{font-weight:400;white-space:nowrap}
.price{font-size:88px;font-weight:400;letter-spacing:-.045em;line-height:1}
.price small{font-size:34px;font-weight:300;letter-spacing:-.01em;margin-left:10px;color:rgba(255,255,255,.75)}
.gift{display:inline-flex;align-items:center;gap:22px;padding:20px 34px 20px 26px;margin-bottom:34px;border:1.5px solid rgba(241,215,156,.75);border-radius:100px;background:rgba(241,215,156,.1)}
.g1{font-size:38px;font-weight:400;letter-spacing:-.03em;line-height:1.05;color:#f8e6bd}
.g2{margin-top:4px;font-size:24px;font-weight:300;color:rgba(255,255,255,.75)}
.info{font-size:26px;font-weight:300;line-height:1.36;color:rgba(255,255,255,.88)}
'''
TOPDARK = '--g:linear-gradient(180deg,rgba(0,14,7,.55) 0%,rgba(0,14,7,.3) 35%,rgba(0,14,7,0) 60%,rgba(0,14,7,.35) 100%)'


def side(bg, h1, t1, h2, t2):
    return (f'<section class="s" style="background-image:url({bg}.png);{TOPDARK}">'
            f'<div class="z h sh" style="top:120px">{h1}</div>'
            f'<div class="z t sh" style="top:385px;right:150px">{t1}</div>'
            f'<div class="z h sh" style="top:581px">{h2}</div>'
            f'<div class="z t sh" style="top:846px;right:150px">{t2}</div>'
            '<div class="z sw sh">Листайте<i></i></div></section>')


covers = [
    side('robe_s', 'Новогодний подарок<br>для близких', 'Тот, что запомнится<br>дольше любой вещи.',
         'SPA-пакеты<br>Bali', 'Один, вдвоём или втроём.<br>И подарок каждому гостю.'),
    (f'<section class="s" style="background-image:url(gift.png);--g:linear-gradient(180deg,rgba(0,14,7,.25),rgba(0,14,7,0) 40%)">'
     f'<div class="z" style="left:0;right:0;top:330px;display:flex;flex-direction:column;align-items:center;filter:drop-shadow(0 0 16px rgba(0,20,10,.4))">'
     f'{bali(380)}'
     '<div style="margin-top:70px;width:100px;height:1px;background:rgba(255,255,255,.55)"></div>'
     '<div class="sh" style="margin-top:40px;font-size:76px;font-weight:400;letter-spacing:-.055em;line-height:1.04;text-align:center">Новогодние<br>подарки</div></div></section>'),
    side('towels_s', 'Не дарите вещи.<br>Дарите отдых.', 'Тепло, забота и время,<br>посвящённое себе.',
         'Кому<br>подарить?', 'Маме, сестре, подруге<br>или любимому человеку.'),
]

PK = [
    ('THE TRIO', 'Для троих', 'All inclusive · 180 минут · 3 гостя · VIP-зона',
     ['Акватермальная зона', 'Пилинг на выбор', 'Массаж на выбор'], 'Каждому гостю — подарок от нас|Новогодний подарок от Bali', '5 700 000', 'Для трёх подруг, сестёр или мамы с дочками.'),
    ('THE DUO', 'Для двоих', '150 минут · 2 гостя · VIP-зона',
     ['Акватермальная зона', 'Кофейный пилинг', 'Балийский массаж на креме', 'Маска для лица', 'Лаундж-зона с чайным сетом'],
     'Каждому гостю — подарок от нас|Новогодний подарок от Bali', '4 200 000', 'Для пары, мамы с дочкой или двух подруг.'),
    ('THE ONE', 'Для одного', '90 минут · 1 гость · общая зона',
     ['Акватермальная зона', 'Ароматерапия', 'Лаундж-зона с чайным сетом'], 'Каждому гостю — подарок от нас|Новогодний подарок от Bali', '1 200 000', 'Для тех, кто хочет побыть наедине с собой.'),
]
SG = '--g:linear-gradient(180deg,rgba(0,9,5,.7) 0%,rgba(0,9,5,.45) 25%,rgba(0,9,5,.3) 36%,rgba(0,9,5,.78) 52%,rgba(0,9,5,.88) 100%)'
slides = []
for name, tag, sub, items, gift, price, who in PK:
    rows = ''.join(f'<li><span>{i}</span></li>' for i in items)
    g1, g2 = gift.split('|')
    badge = (f'<div class="gift"><svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#f1d79c" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">'
             '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v8a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-8"/><path d="M12 8v13"/>'
             '<path d="M12 8C10.5 4.5 7 4 6.5 6S9 8 12 8Z"/><path d="M12 8c1.5-3.5 5-4 5.5-2S15 8 12 8Z"/></svg>'
             f'<div><div class="g1">{g1}</div><div class="g2">{g2}</div></div></div>')
    slides.append(f'<section class="s" style="background-image:url({ {'THE TRIO':'trio','THE DUO':'duo'}.get(name,'bed') }.png);{SG}">'
                  f'<div class="z top">{bali(160)}<div></div></div>'
                  f'<div class="z" style="left:80px;right:80px;top:230px"><div class="qtag">{tag}</div><div class="qh">{name}</div><div class="sub">{sub}</div></div>'
                  f'<div class="z" style="left:80px;right:80px;bottom:110px">{badge}<ul class="rows">{rows}</ul>'
                  f'<div style="margin-top:40px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px">'
                  f'<div class="price">{price}<small>UZS</small></div><div class="info" style="text-align:right;max-width:330px">{who}</div></div></div></section>')
open('gen.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(covers)}{"".join(slides)}</body></html>')
