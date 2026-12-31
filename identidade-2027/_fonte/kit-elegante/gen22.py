# Ano Novo 2027 — 3 versões com as fotos enviadas como fundo (textos da Bimba, dourado + creme)
import os
D = os.path.dirname(os.path.abspath(__file__))
from gen7 import GOLDG, star
import random
GOLDG = 'linear-gradient(135deg,#F2D184 0%,#FFF1C4 35%,#E9C063 55%,#FFEDB8 75%,#DDB04F 100%)'
IV = '#FFFFFF'
SH = 'text-shadow:0 2px 8px rgba(120,10,60,.35)'
DS = 'filter:drop-shadow(0 2px 4px rgba(120,10,60,.45))'


CH = '#FAD1E2'
def confetti(boxes, seed, n):
    r = random.Random(seed); out = ''
    for _ in range(n):
        x0, y0, x1, y1 = r.choice(boxes); x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        c = r.choice(['gold', 'gold', 'gold', CH]); rot = r.uniform(0, 180); k = r.random()
        bg = f"background:{GOLDG}" if c == 'gold' else f"background:{CH}"
        if k < .5:
            out += f"<div class='abs' style='left:{x:.0f}px;top:{y:.0f}px;width:{r.uniform(6,10):.0f}px;height:{r.uniform(12,20):.0f}px;border-radius:2px;{bg};transform:rotate({rot:.0f}deg);opacity:{r.uniform(.7,1):.2f}'></div>"
        else:
            sz = r.uniform(5, 9)
            out += f"<div class='abs' style='left:{x:.0f}px;top:{y:.0f}px;width:{sz:.0f}px;height:{sz:.0f}px;border-radius:50%;{bg};opacity:{r.uniform(.7,1):.2f}'></div>"
    return out
BLOBS = ("<div class='abs' style='left:-120px;bottom:-160px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(250,170,205,.45) 0%,rgba(240,160,192,0) 70%)'></div>"
         "<div class='abs' style='right:-140px;top:-120px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(250,170,205,.38) 0%,rgba(240,160,192,0) 70%)'></div>")
DECO = (BLOBS + confetti([(44, 44, 1036, 76), (44, 80, 96, 1300), (992, 180, 1036, 1300), (96, 880, 300, 1300), (800, 880, 992, 1300)], 11, 85))
STARS = star(250, 108, 30) + star(990, 262, 22) + star(78, 620, 24) + star(1002, 560, 26) + star(150, 1240, 24) + star(950, 1252, 22) + star(870, 640, 18)

def T(l, r, top, html):
    return f"<div class='abs' style='left:{l}px;right:{r}px;top:{top}px;text-align:center'>{html}</div>"

def texts(c, q):
    l, r = c
    W = 1080
    return (T(*q['tc'], q['tt'], f"<div style='font-family:PF9;font-size:{q['tf']}px;line-height:1.12;color:{IV};{SH}'><span class='gold' style='padding:0 3px;{DS}'>Gratidão</span> pelo ano<br>que se encerra!</div>") +
        f"<div class='abs' style='left:{(q['tc'][0] + W - q['tc'][1])//2 - 80}px;top:{q['dv']}px;width:160px;height:2px;background:{GOLDG}'></div>" +
        T(l, r, q['vt'], f"<div style='font-family:PFI;font-style:italic;font-size:{q['vf']}px;line-height:1.38;color:{IV};{SH}'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>") +
        T(l, r, q['rt'], f"<div style='font-family:DM;font-weight:700;font-size:{q['rf']}px;letter-spacing:2px;color:#FAD1E2;{SH}'>(Romanos 15:13)</div>") +
        T(l, r, q['mt'], f"<div style='font-family:DM;font-size:{q['mf']}px;line-height:1.45;color:{IV};{SH}'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>") +
        T(l, r, q['ft'], f"<div class='gold' style='font-family:PF9;font-size:{q['ff']}px;letter-spacing:3px;line-height:1.1;padding:0 4px;display:inline-block;{DS}'>FELIZ ANO NOVO!</div>") +
        T(l, r, q['yt'], f"<div class='gold' style='font-family:PF9;font-size:{q['yf']}px;line-height:1;letter-spacing:5px;padding:0 8px;display:inline-block;filter:drop-shadow(0 0 14px rgba(255,230,170,.35)) drop-shadow(0 3px 6px rgba(120,10,60,.45))'>2027</div>") +
        T(l, r, q['bt'], f"<div style='font-family:DM;font-size:{q['bf']}px;line-height:1.4;color:{IV};{SH}'>Que seja repleto da paz,<br>da graça e das bênçãos do Senhor!</div>"))

def page(w, h, img, extra, col, q, logo):
    lx, ly, ls = logo
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>.gold{{background:{GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent}}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(90% 70% at 60% 42%,#F05C9E 0%,#E83E8C 55%,#D22F78 100%)}}</style></head><body>"
            f"{img}{extra}"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(250,220,150,.8)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(250,220,150,.4)'></div>"
            f"<div class='abs' style='left:{lx - ls//2}px;top:{ly}px;width:{ls}px;height:{ls}px;border-radius:50%;padding:5px;background:{GOLDG};box-sizing:border-box;box-shadow:0 6px 16px rgba(110,10,55,.35)'><img src='logo.png' style='width:100%;height:100%;border-radius:50%;display:block'></div>"
            f"{texts(col, q)}</body></html>")

def im(src, left, top, width, mask=''):
    m = f"-webkit-mask-image:{mask};mask-image:{mask};" if mask else ''
    return f"<img class='abs' src='img/{src}' style='left:{left}px;top:{top}px;width:{width}px;{m}'>"

FADE_X = 'linear-gradient(to right,transparent 0%,#000 14%,#000 86%,transparent 100%)'
V = {}
# 1 — estrelinha na mão
V['1'] = dict(
    story=(im('bg11.jpg', 0, 5, 1080), "<div class='abs' style='left:0;right:0;top:800px;bottom:0;background:linear-gradient(to bottom,rgba(0,0,0,0) 0%,rgba(0,0,0,.72) 25%,rgba(0,0,0,.82) 100%)'></div>",
           (90, 90), dict(tc=(90, 90), tt=100, tf=60, dv=262, vt=930, vf=36, rt=1100, rf=26, mt=1160, mf=29, ft=1360, ff=54, yt=1430, yf=210, bt=1680, bf=30), (956, 64, 124)),
    feed=(im('bg11.jpg', -160, 0, 761), '', (490, 58),
          dict(tc=(490, 58), tt=215, tf=56, dv=362, vt=392, vf=30, rt=578, rf=23, mt=630, mf=27, ft=830, ff=40, yt=892, yf=165, bt=1092, bf=27), (756, 66, 104)),
)
# 2 — fogos no céu
V['2'] = dict(
    story=(im('bg12.jpg', -40, 100, 1161), '', (90, 90),
           dict(tc=(90, 90), tt=120, tf=62, dv=290, vt=322, vf=36, rt=490, rf=26, mt=550, mf=29, ft=760, ff=56, yt=830, yf=200, bt=1056, bf=30), (956, 64, 124)),
    feed=(DECO + im('bg12-alpha-light.png', 40, 60, 1000, FADE_X).replace("style='", "style='filter:drop-shadow(0 0 8px rgba(255,236,190,.55)) drop-shadow(0 1px 2px rgba(120,10,60,.3));", 1), STARS, (115, 115),
          dict(tc=(90, 90), tt=80, tf=60, dv=230, vt=254, vf=32, rt=400, rf=24, mt=446, mf=28, ft=560, ff=48, yt=620, yf=168, bt=796, bf=28), (958, 62, 104)),
)
# 3 — estrelinha na diagonal
V['3'] = dict(
    story=(im('bg13.jpg', -96, -40, 1273), '', (470, 60),
           dict(tc=(90, 90), tt=84, tf=58, dv=232, vt=1010, vf=32, rt=1238, rf=24, mt=1290, mf=26, ft=1490, ff=44, yt=1556, yf=160, bt=1745, bf=26), (956, 64, 124)),
    feed=(im('bg13.jpg', -235, 0, 895), '', (525, 52),
          dict(tc=(525, 52), tt=196, tf=50, dv=325, vt=352, vf=28, rt=520, rf=21, mt=572, mf=25, ft=800, ff=37, yt=862, yf=155, bt=1068, bf=26), (777, 64, 104)),
)
for k, v in [('2', V['2'])]:
    for kind, (w, h) in (('feed', (1080, 1350)),):
        img, extra, col, q, logo = v[kind]
        open(os.path.join(D, f'an17-{k}-{kind}.html'), 'w').write(page(w, h, img, extra, col, q, logo))
