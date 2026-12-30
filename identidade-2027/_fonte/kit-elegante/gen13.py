# Ano Novo 2027 — 3 versões com as fotos enviadas como fundo (textos da Bimba, dourado + creme)
import os
D = os.path.dirname(os.path.abspath(__file__))
from gen7 import GOLDG
IV = '#F6ECDD'
SH = 'text-shadow:0 2px 12px rgba(0,0,0,.85)'
DS = 'filter:drop-shadow(0 2px 8px rgba(0,0,0,.85))'

def T(l, r, top, html):
    return f"<div class='abs' style='left:{l}px;right:{r}px;top:{top}px;text-align:center'>{html}</div>"

def texts(c, q):
    l, r = c
    W = 1080
    return (T(*q['tc'], q['tt'], f"<div style='font-family:PF9;font-size:{q['tf']}px;line-height:1.12;color:{IV};{SH}'><span class='gold' style='padding:0 3px;{DS}'>Gratidão</span> pelo ano<br>que se encerra!</div>") +
        f"<div class='abs' style='left:{(q['tc'][0] + W - q['tc'][1])//2 - 80}px;top:{q['dv']}px;width:160px;height:2px;background:{GOLDG}'></div>" +
        T(l, r, q['vt'], f"<div style='font-family:PFI;font-style:italic;font-size:{q['vf']}px;line-height:1.38;color:{IV};{SH}'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>") +
        T(l, r, q['rt'], f"<div style='font-family:DM;font-weight:700;font-size:{q['rf']}px;letter-spacing:2px;color:#E9CF85;{SH}'>(Romanos 15:13)</div>") +
        T(l, r, q['mt'], f"<div style='font-family:DM;font-size:{q['mf']}px;line-height:1.45;color:{IV};{SH}'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>") +
        T(l, r, q['ft'], f"<div class='gold' style='font-family:PF9;font-size:{q['ff']}px;letter-spacing:3px;line-height:1.1;padding:0 4px;display:inline-block;{DS}'>FELIZ ANO NOVO!</div>") +
        T(l, r, q['yt'], f"<div class='gold' style='font-family:PF9;font-size:{q['yf']}px;line-height:1;letter-spacing:5px;padding:0 8px;display:inline-block;filter:drop-shadow(0 0 18px rgba(233,207,133,.35)) drop-shadow(0 3px 8px rgba(0,0,0,.9))'>2027</div>") +
        T(l, r, q['bt'], f"<div style='font-family:DM;font-size:{q['bf']}px;line-height:1.4;color:{IV};{SH}'>Que seja repleto da paz,<br>da graça e das bênçãos do Senhor!</div>"))

def page(w, h, img, extra, col, q, logo):
    lx, ly, ls = logo
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>.gold{{background:{GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent}}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:#000}}</style></head><body>"
            f"{img}{extra}"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(201,162,74,.7)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(201,162,74,.3)'></div>"
            f"<div class='abs' style='left:{lx - ls//2}px;top:{ly}px;width:{ls}px;height:{ls}px;border-radius:50%;padding:5px;background:{GOLDG};box-sizing:border-box;box-shadow:0 6px 20px rgba(0,0,0,.6)'><img src='logo.png' style='width:100%;height:100%;border-radius:50%;display:block'></div>"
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
    feed=(im('bg11.jpg', -60, 0, 761), '', (590, 60),
          dict(tc=(590, 60), tt=235, tf=44, dv=350, vt=380, vf=24, rt=560, rf=19, mt=602, mf=21, ft=800, ff=34, yt=852, yf=130, bt=1010, bf=21), (805, 80, 112)),
)
# 2 — fogos no céu
V['2'] = dict(
    story=(im('bg12.jpg', -40, 100, 1161), '', (90, 90),
           dict(tc=(90, 90), tt=120, tf=62, dv=290, vt=322, vf=36, rt=490, rf=26, mt=550, mf=29, ft=760, ff=56, yt=830, yf=200, bt=1056, bf=30), (956, 64, 124)),
    feed=(im('bg12.jpg', 90, -30, 900, FADE_X), '', (110, 110),
          dict(tc=(110, 110), tt=92, tf=46, dv=212, vt=236, vf=24, rt=346, rf=19, mt=384, mf=21, ft=490, ff=36, yt=538, yf=128, bt=684, bf=21), (958, 66, 104)),
)
# 3 — estrelinha na diagonal
V['3'] = dict(
    story=(im('bg13.jpg', -96, -40, 1273), '', (470, 60),
           dict(tc=(90, 90), tt=84, tf=58, dv=232, vt=1010, vf=32, rt=1238, rf=24, mt=1290, mf=26, ft=1490, ff=44, yt=1556, yf=160, bt=1745, bf=26), (956, 64, 124)),
    feed=(im('bg13.jpg', -150, 0, 895), '', (600, 60),
          dict(tc=(600, 60), tt=235, tf=42, dv=345, vt=372, vf=23, rt=578, rf=18, mt=616, mf=20, ft=822, ff=31, yt=868, yf=120, bt=1012, bf=20), (810, 80, 112)),
)
for k, v in V.items():
    for kind, (w, h) in (('story', (1080, 1920)), ('feed', (1080, 1350))):
        img, extra, col, q, logo = v[kind]
        open(os.path.join(D, f'an8-{k}-{kind}.html'), 'w').write(page(w, h, img, extra, col, q, logo))
