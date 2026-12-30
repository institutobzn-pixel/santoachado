# Post de Ano Novo 2027 (visual novo v4), feed 1080x1350 e story 1080x1920
import os, random
D = os.path.dirname(os.path.abspath(__file__))
from gen4 import BK, AR, CH, PK, GD, GOLDG, CSS, C, gline, gsp, foot

def bokeh(w, h, n, seed):
    r = random.Random(seed); out = ''
    for _ in range(n):
        s = r.randint(14, 90); x = r.randint(-30, w); y = r.randint(-30, h)
        if 300 < x < w - 300 and 260 < y < h - 260 and r.random() < .8: continue   # keep center calmer
        a = r.uniform(.18, .5)
        out += (f"<div class='abs' style='left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;"
                f"background:radial-gradient(circle,rgba(233,207,133,{a}) 0%,rgba(233,207,133,{a*.4}) 55%,rgba(233,207,133,0) 72%);filter:blur({r.uniform(0,2.5):.1f}px)'></div>")
    for _ in range(n * 3):
        x = r.randint(0, w); y = r.randint(0, h)
        if 200 < x < w - 200 and 200 < y < h - 200: continue
        s = r.randint(3, 7)
        out += f"<div class='abs gbg' style='left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;opacity:{r.uniform(.5,1):.2f}'></div>"
    return out

def orn(top, w=420):
    half = (w - 60) // 2
    return (f"<div class='abs' style='left:{540-w//2}px;top:{top}px;width:{w}px;height:24px;display:flex;align-items:center;justify-content:center;gap:12px'>"
            f"<div class='gbg' style='width:{half}px;height:2px'></div><div style='margin-top:-4px'>{gsp(0,0,26).replace('abs','')}</div>"
            f"<div class='gbg' style='width:{half}px;height:2px'></div></div>")

def page(w, h, y):
    if h < 1400:
        Q = dict(lt=64, L=170, tt=262, tf=70, ot=430, vt=470, vf=36, rt=632, mt=684, mf=29, bb=110, bh=330, ft=56, sk=0)
    else:
        Q = dict(lt=170, L=250, tt=460, tf=90, ot=680, vt=740, vf=46, rt=1020, mt=1100, mf=35, bb=200, bh=380, ft=120, sk=1)
    big = Q['sk']
    b = (bokeh(w, h, 46 if big else 36, h) +
         gsp(110, Q['tt'] + 20, 40) + gsp(905, Q['lt'] + 120, 34) + gsp(80, Q['rt'] + 40, 28) + gsp(950, Q['vt'] + 150, 30) +
         f"<img class='abs' src='logo.png' style='left:{540-Q['L']//2}px;top:{Q['lt']}px;width:{Q['L']}px;height:{Q['L']}px;border-radius:50%;box-shadow:0 14px 34px rgba(31,26,23,.22)'>" +
         C(Q['tt'], f"<div class='hd' style='color:{BK};font-size:{Q['tf']}px;line-height:1.05;letter-spacing:0'><span class='gold' style='padding:0 4px'>Gratidão</span> pelo ano<br>que se encerra!</div>") +
         orn(Q['ot']) +
         C(Q['vt'], f"<div class='hi' style='font-family:PFI;font-size:{Q['vf']}px;line-height:1.32;color:{BK};padding:0 50px'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>") +
         C(Q['rt'], f"<div class='lab' style='font-size:{24+4*big}px;color:#A8812C'>Romanos 15:13</div>") +
         C(Q['mt'], f"<div style='font-size:{Q['mf']}px;line-height:1.4;color:{BK};padding:0 70px'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>") +
         f"<div class='abs' style='left:110px;right:110px;bottom:{Q['bb']}px;height:{Q['bh']}px;background:{BK};border-radius:18px;box-shadow:0 20px 44px rgba(31,26,23,.3)'>"
         f"<div class='abs' style='inset:12px;border:2px solid rgba(201,162,74,.75);border-radius:12px'></div>"
         f"<div class='abs' style='left:0;right:0;top:{22+10*big}px;text-align:center'><span class='sc' style='font-size:{78+12*big}px;color:{CH}'>Feliz Ano Novo!</span></div>"
         f"<div class='abs' style='left:0;right:0;top:{96+16*big}px;text-align:center'><span class='hd gold' style='font-size:{140+20*big}px;letter-spacing:4px;padding:0 10px'>2027</span></div>"
         f"<div class='abs' style='left:0;right:0;top:{244+28*big}px;text-align:center;font-size:{26+3*big}px;line-height:1.35;color:{AR}'>Que seja repleto da paz, da graça e<br>das bênçãos do Senhor! <span style='color:{PK}'>♥</span></div>"
         f"</div>" +
         f"<div class='abs' style='left:0;right:0;bottom:{Q['ft']}px;text-align:center;font-weight:700;letter-spacing:6px;font-size:22px;color:{BK};opacity:.75'>@SANTOACHADOBZN</div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'><style>{CSS}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(90% 70% at 50% 40%,#FFFBF5 0%,#F8EEDF 55%,{AR} 100%)}}</style></head><body>"
            f"<div class='abs' style='inset:28px;border:2px solid rgba(201,162,74,.6);border-radius:6px;z-index:8'></div>"
            f"<div class='abs' style='inset:0;z-index:6'>{b}</div></body></html>")

open(os.path.join(D, 'ano-novo-feed.html'), 'w').write(page(1080, 1350, 0))
open(os.path.join(D, 'ano-novo-story.html'), 'w').write(page(1080, 1920, 150))
