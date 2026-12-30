# Ano Novo 2027 — versão delicada: só dourado + preto sobre marfim
import os, random
D = os.path.dirname(os.path.abspath(__file__))
G = "<linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#9A7424'/><stop offset='.35' stop-color='#E9CF85'/><stop offset='.55' stop-color='#C9A24A'/><stop offset='.78' stop-color='#F3DFA0'/><stop offset='1' stop-color='#A8812C'/></linearGradient>"
GOLDG = 'linear-gradient(135deg,#9A7424 0%,#E9CF85 35%,#C9A24A 55%,#F6E3A6 75%,#A8812C 100%)'

def hanger(cx, top, s=1.0):
    W, H = 620, 720
    svg = f"""<svg class='abs' style='left:{cx-W*s/2}px;top:{top}px' width='{W*s}' height='{H*s}' viewBox='0 0 {W} {H}'>
<defs>{G}<filter id='sh' x='-60%' y='-40%' width='220%' height='200%'><feDropShadow dx='0' dy='10' stdDeviation='12' flood-color='#1F1A17' flood-opacity='.22'/></filter></defs>
<g fill='none' stroke='url(#g)' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'>
 <path d='M286,58 C286,30 334,26 338,56 C342,82 310,92 310,118'/>
 <path d='M310,118 L46,268 Q30,280 48,284 L572,284 Q590,280 574,268 Z'/>
</g>
<g transform='rotate(-4 310 330)' filter='url(#sh)'>
 <path d='M310,316 L420,380 L420,620 L200,620 L200,380 Z' fill='#1F1A17'/>
 <path d='M310,330 L408,388 L408,608 L212,608 L212,388 Z' fill='none' stroke='url(#g)' stroke-width='2'/>
 <circle cx='310' cy='372' r='12' fill='none' stroke='url(#g)' stroke-width='4'/>
 <text x='310' y='512' text-anchor='middle' font-family='PF9' font-size='66' fill='url(#g)' letter-spacing='1'>2027</text>
 <line x1='262' y1='556' x2='358' y2='556' stroke='url(#g)' stroke-width='2'/>
</g>
<path d='M310,284 L312,362' stroke='#C9A24A' stroke-width='2.5' fill='none'/></svg>"""
    return svg

def dust(w, h, seed, n):
    r = random.Random(seed); out = ''
    for _ in range(n):
        x, y = r.randint(40, w - 40), r.randint(40, h - 40)
        if 180 < x < w - 180 and 200 < y < h - 200: continue
        s = r.choice([3, 4, 5, 6])
        out += f"<div class='abs' style='left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{GOLDG};opacity:{r.uniform(.35,.85):.2f}'></div>"
    return out

def star(x, y, s):
    return (f"<svg class='abs' style='left:{x}px;top:{y}px' width='{s}' height='{s}' viewBox='-10 -10 20 20'><defs>{G}</defs>"
            f"<path d='M0,-10 C1,-2 2,-1 10,0 C2,1 1,2 0,10 C-1,2 -2,1 -10,0 C-2,-1 -1,-2 0,-10Z' fill='url(#g)'/></svg>")

def page(w, h):
    st = h > 1400
    lt, L = (200, 170) if st else (90, 130)
    ht = 560 if st else 330
    tt = 1330 if st else 1010
    body = (dust(w, h, h, 120) + star(150, ht + 60, 34) + star(880, ht + 10, 26) + star(860, tt - 80, 20) +
        f"<img class='abs' src='logo.png' style='left:{540-L//2}px;top:{lt}px;width:{L}px;height:{L}px;border-radius:50%'>" +
        hanger(540, ht, 1.12 if st else .88) +
        f"<div class='abs' style='left:0;right:0;top:{tt}px;text-align:center'>"
        f"<div style='font-family:PFI;font-style:italic;font-size:{86 if st else 76}px;color:#1F1A17;line-height:1'>Feliz Ano Novo</div>"
        f"<div style='width:120px;height:2px;background:{GOLDG};margin:{34 if st else 28}px auto'></div>"
        f"<div style='font-family:DM;font-weight:700;font-size:{24 if st else 22}px;letter-spacing:7px;color:#A8812C'>GRATIDÃO POR CADA ACHADO DE 2026</div></div>" +
        f"<div class='abs' style='left:0;right:0;bottom:{110 if st else 62}px;text-align:center;font-family:DM;font-weight:700;letter-spacing:6px;font-size:20px;color:#1F1A17;opacity:.6'>@SANTOACHADOBZN</div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(80% 60% at 50% 42%,#FFFDF9 0%,#FAF4EA 60%,#F2E7D6 100%)}}</style></head><body>"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(201,162,74,.65)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(201,162,74,.35)'></div>"
            f"<div class='abs' style='inset:0'>{body}</div></body></html>")

open(os.path.join(D, 'an2-feed.html'), 'w').write(page(1080, 1350))
open(os.path.join(D, 'an2-story.html'), 'w').write(page(1080, 1920))
