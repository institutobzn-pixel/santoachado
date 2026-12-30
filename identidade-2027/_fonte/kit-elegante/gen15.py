# Ano Novo 2027 — 3 posts de feed com as fotos novas (textos da Bimba)
import os
D = os.path.dirname(os.path.abspath(__file__))
import gen13
from gen13 import page

def bg(c):
    return f"<div class='abs' style='inset:0;background:{c}'></div>"
def img(src, left, top, width, extra=''):
    return f"<img class='abs' src='img/{src}' style='left:{left}px;top:{top}px;width:{width}px;{extra}'>"

COL = dict(tc=(490, 58), tt=215, tf=56, dv=362, vt=392, vf=30, rt=578, rf=23, mt=630, mf=27, ft=830, ff=40, yt=892, yf=165, bt=1092, bf=27)
FULL = dict(tc=(90, 90), tt=80, tf=60, dv=230, vt=254, vf=32, rt=400, rf=24, mt=446, mf=28, ft=560, ff=48, yt=620, yf=168, bt=796, bf=28)

P = {}
# A — taça e fogos: foto à esquerda, texto à direita sobre azul-noite
P['taca'] = (bg('#0B0F1C') + img('bg14.webp', -330, 0, 1125),
             "<div class='abs' style='inset:0;background:linear-gradient(to right,rgba(11,15,28,0) 0%,rgba(11,15,28,0) 37%,rgba(11,15,28,.88) 50%,rgba(11,15,28,.92) 100%)'></div>",
             (490, 58), COL, (756, 66, 104))
# B — estrelinha na parede: foto grande, texto à direita sobre marrom
P['estrelinha-parede'] = (bg('#2A1810') + img('bg15.jpg', -320, -100, 1333),
             "<div class='abs' style='inset:0;background:linear-gradient(to right,rgba(42,24,16,0) 0%,rgba(42,24,16,0) 24%,rgba(42,24,16,.45) 38%,rgba(42,24,16,.82) 50%,rgba(42,24,16,.9) 62%,rgba(42,24,16,1) 86%,rgba(42,24,16,1) 100%)'></div>",
             (490, 58), COL, (756, 66, 104))
# C — brinde: taças embaixo, texto em cima sobre cinza escuro
P['brinde'] = (bg('#141416') + img('bg16.jpg', -210, 500, 1500, '-webkit-mask-image:linear-gradient(to bottom,transparent 0%,#000 35%);mask-image:linear-gradient(to bottom,transparent 0%,#000 35%)'),
             "<div class='abs' style='inset:0;background:linear-gradient(to bottom,rgba(20,20,22,.9) 0%,rgba(20,20,22,.85) 55%,rgba(20,20,22,.25) 72%,rgba(20,20,22,0) 85%)'></div>",
             (115, 115), FULL, (958, 62, 104))
for k, (i, e, c, q, l) in P.items():
    open(os.path.join(D, f'an10-{k}.html'), 'w').write(page(1080, 1350, i, e, c, q, l))
