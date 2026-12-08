"""Font variants of the Beanberry menu, built on top of menu3-cream-line-beanberry*.html."""
FACES = ('@font-face{font-family:MONO;src:url(F_Monomakh.ttf)}'
         '@font-face{font-family:OSW5;src:url(F_Oswald_wght_500.ttf)}'
         '@font-face{font-family:OSW3;src:url(F_Oswald_wght_300.ttf)}'
         '@font-face{font-family:PAC;src:url(F_Pacifico.ttf)}')
V = {
    # A: Monomakh (old-Russian "Традиции" style)
    'monomakh': '.lg .big{font-family:MONO;font-style:normal;font-size:36pt;line-height:1.05}'
                '.lg .sub{font-family:MONO;font-size:8pt}'
                '.lg .nm{font-family:MONO;font-size:12pt;letter-spacing:.01em}'
                '.lg .pr{font-family:MONO;font-style:normal;font-size:9.5pt;opacity:.7}',
    # B: condensed grotesk (closest free match to Morfin Sans)
    'condensed': '.lg .big{font-family:OSW5;font-style:normal;font-size:34pt;line-height:1;text-transform:uppercase;letter-spacing:.01em}'
                 '.lg .sub{font-family:OSW3;font-size:8pt;letter-spacing:.4em}'
                 '.lg .nm{font-family:OSW5;font-size:10.5pt;letter-spacing:.06em;text-transform:uppercase}'
                 '.lg .pr{font-family:OSW3;font-style:normal;font-size:9pt;letter-spacing:.08em;opacity:.75}',
    # C: bold brush script title (closest free match to Christopher) + condensed body
    'script': '.lg .big{font-family:PAC;font-style:normal;font-size:30pt;line-height:1.25;transform:rotate(-4deg)}'
              '.lg .sub{font-family:OSW3;font-size:8pt;letter-spacing:.4em}'
              '.lg .nm{font-family:OSW5;font-size:10.5pt;letter-spacing:.06em;text-transform:uppercase}'
              '.lg .pr{font-family:OSW3;font-style:normal;font-size:9pt;letter-spacing:.08em;opacity:.75}',
}
for src in ('menu3-cream-line-beanberry.html', 'menu3-cream-line-beanberry-print.html'):
    html = open(src).read()
    for k, css in V.items():
        out = html.replace('</style>', FACES + css + '</style>', 1)
        open(src.replace('cream-line-beanberry', 'bb-' + k), 'w').write(out)
