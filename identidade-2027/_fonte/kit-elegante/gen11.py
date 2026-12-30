# Ano Novo 2027 com foto real — areia + rosa chá + dourado + preto (textos da Bimba)
import os, random
D = os.path.dirname(os.path.abspath(__file__))
from gen7 import G, GOLDG, star
BK, AR, CH = '#1F1A17', '#EFDBC0', '#FAD1E2'

def confetti(boxes, seed, n):
    r = random.Random(seed); out = ''
    for _ in range(n):
        x0, y0, x1, y1 = r.choice(boxes); x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        c = r.choice(['gold', 'gold', 'gold', CH]); rot = r.uniform(0, 180); k = r.random()
        bg = f"background:{GOLDG}" if c == 'gold' else f"background:{CH}"
        if k < .5:
            out += f"<div class='abs' style='left:{x:.0f}px;top:{y:.0f}px;width:{r.uniform(6,10):.0f}px;height:{r.uniform(12,20):.0f}px;border-radius:2px;{bg};transform:rotate({rot:.0f}deg);opacity:{r.uniform(.7,1):.2f}'></div>"
        else:
            s = r.uniform(5, 9)
            out += f"<div class='abs' style='left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;border-radius:50%;{bg};opacity:{r.uniform(.7,1):.2f}'></div>"
    return out

def T(l, r, top, html):
    return f"<div class='abs' style='left:{l}px;right:{r}px;top:{top}px;text-align:center'>{html}</div>"

def arch(x, y, w, h, pos):
    rad = w // 2
    return (f"<div class='abs' style='left:{x-14}px;top:{y-14}px;width:{w+28}px;height:{h+28}px;border-radius:{rad+14}px {rad+14}px 18px 18px;border:2px solid rgba(201,162,74,.8)'></div>"
            f"<div class='abs' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{rad}px {rad}px 8px 8px;overflow:hidden;box-shadow:0 22px 50px rgba(31,26,23,.28)'>"
            f"<img src='img/ny-sq5.jpg' style='width:100%;height:100%;object-fit:cover;object-position:{pos};display:block'></div>")

def texts(l, r, q):
    return (T(l, r, q['tt'], f"<div style='font-family:PF9;font-size:{q['tf']}px;line-height:1.1;color:{BK}'><span class='gold' style='padding:0 3px'>Gratidão</span> pelo ano {q['br']}que se encerra!</div>") +
        f"<div class='abs' style='left:{(l + 1080 - r)//2 - 90}px;top:{q['dv']}px;width:180px;height:2px;background:{GOLDG}'></div>" +
        T(l, r, q['vt'], f"<div style='font-family:PFI;font-style:italic;font-size:{q['vf']}px;line-height:1.36;color:{BK}'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>") +
        T(l, r, q['rt'], f"<div style='font-family:DM;font-weight:700;font-size:{q['rf']}px;letter-spacing:2px;color:#A8812C'>(Romanos 15:13)</div>") +
        T(l, r, q['mt'], f"<div style='font-family:DM;font-size:{q['mf']}px;line-height:1.45;color:{BK}'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>") +
        T(l, r, q['ft'], f"<div class='gold' style='font-family:PF9;font-size:{q['ff']}px;letter-spacing:3px;line-height:1.1;padding:0 4px;display:inline-block'>FELIZ ANO NOVO!</div>") +
        T(l, r, q['yt'], f"<div class='gold' style='font-family:PF9;font-size:{q['yf']}px;line-height:1;letter-spacing:5px;padding:0 8px;display:inline-block;filter:drop-shadow(0 6px 10px rgba(168,129,44,.25))'>2027</div>") +
        T(l, r, q['bt'], f"<div style='font-family:DM;font-size:{q['bf']}px;line-height:1.4;color:{BK}'>Que seja repleto da paz,<br>da graça e das bênçãos do Senhor!</div>"))

def page(w, h):
    if h < 1400:
        q = dict(tt=262, tf=52, br='<br>', dv=410, vt=444, vf=26, rt=622, rf=20, mt=668, mf=22, ft=860, ff=38, yt=912, yf=132, bt=1078, bf=22)
        body = (arch(78, 92, 430, 1176, '58% 50%') +
                f"<img class='abs' src='logo.png' style='left:{780-62}px;top:84px;width:124px;height:124px;border-radius:50%;box-shadow:0 8px 20px rgba(31,26,23,.18)'>" +
                texts(548, 70, q) +
                confetti([(40, 40, 560, 140), (40, 1180, 560, 1300), (500, 1200, 1040, 1300), (1004, 220, 1040, 1100), (40, 300, 70, 1100)], 11, 70) +
                star(470, 110, 34) + star(990, 250, 22) + star(560, 860, 22) + star(985, 1000, 26) + star(90, 1230, 24))
    else:
        q = dict(tt=930, tf=62, br='<br>', dv=1080, vt=1110, vf=33, rt=1290, rf=24, mt=1338, mf=26, ft=1478, ff=46, yt=1532, yf=126, bt=1672, bf=25)
        body = (arch(210, 100, 660, 770, '55% 30%') +
                f"<img class='abs' src='logo.png' style='right:70px;top:90px;width:150px;height:150px;border-radius:50%;box-shadow:0 8px 20px rgba(31,26,23,.18)'>" +
                texts(90, 90, q) +
                confetti([(40, 40, 200, 900), (880, 260, 1040, 900), (40, 1450, 200, 1880), (880, 1450, 1040, 1880), (200, 1790, 880, 1880)], 12, 110) +
                star(150, 160, 40) + star(890, 820, 30) + star(120, 700, 24) + star(950, 1500, 26) + star(130, 1600, 28))
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>.gold{{background:{GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent}}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(90% 70% at 70% 45%,#FFF9F2 0%,#F7ECDD 55%,{AR} 100%)}}</style></head><body>"
            f"<div class='abs' style='left:-120px;bottom:-160px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(250,209,226,.75) 0%,rgba(250,209,226,0) 70%)'></div>"
            f"<div class='abs' style='right:-140px;top:-120px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(250,209,226,.6) 0%,rgba(250,209,226,0) 70%)'></div>"
            f"<div class='abs' style='inset:0'>{body}</div>"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(201,162,74,.65)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(201,162,74,.3)'></div></body></html>")

open(os.path.join(D, 'an6-feed.html'), 'w').write(page(1080, 1350))
open(os.path.join(D, 'an6-story.html'), 'w').write(page(1080, 1920))
