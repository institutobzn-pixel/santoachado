# Ano Novo 2027 — festivo: fundo preto, fogos e confete dourados, textos da Bimba
import os, random, math
D = os.path.dirname(os.path.abspath(__file__))
G = "<linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#B8195F'/><stop offset='.35' stop-color='#FF8DC0'/><stop offset='.55' stop-color='#E83E8C'/><stop offset='.78' stop-color='#FFB3D6'/><stop offset='1' stop-color='#C2186A'/></linearGradient>"
GOLDG = 'linear-gradient(135deg,#C2186A 0%,#FF8DC0 35%,#E83E8C 55%,#FFB8D9 75%,#B8195F 100%)'
IV = '#F6ECDD'

def burst(cx, cy, R, n, seed, op=1.0, w=3):
    r = random.Random(seed); out = []
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-.05, .05); L = R * r.uniform(.55, 1)
        x1, y1 = cx + math.cos(a) * R * .18, cy + math.sin(a) * R * .18
        x2, y2 = cx + math.cos(a) * L, cy + math.sin(a) * L
        out.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='url(#g)' stroke-width='{w}' stroke-linecap='round' opacity='{op*r.uniform(.55,1):.2f}'/>")
        out.append(f"<circle cx='{x2+math.cos(a)*10:.1f}' cy='{y2+math.sin(a)*10:.1f}' r='{w*1.1:.1f}' fill='#FFB3D6' opacity='{op:.2f}'/>")
        if r.random() < .5:
            m = r.uniform(.6, .9)
            out.append(f"<circle cx='{cx+math.cos(a)*L*m:.1f}' cy='{cy+math.sin(a)*L*m:.1f}' r='{w*.7:.1f}' fill='#FF8DC0' opacity='{op*.8:.2f}'/>")
    return ''.join(out)

def confetti(w, h, seed, n, avoid):
    r = random.Random(seed); out = []
    cols = ['#FF8DC0', '#E83E8C', '#FFB8D9', '#C2186A']
    for _ in range(n):
        x, y = r.uniform(40, w - 40), r.uniform(40, h - 40)
        if any(a[0] < x < a[2] and a[1] < y < a[3] for a in avoid): continue
        c = r.choice(cols); k = r.random(); rot = r.uniform(0, 180)
        if k < .45:
            out.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='{r.uniform(6,12):.0f}' height='{r.uniform(14,24):.0f}' rx='2' fill='{c}' transform='rotate({rot:.0f} {x:.0f} {y:.0f})' opacity='{r.uniform(.6,1):.2f}'/>")
        elif k < .7:
            out.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r.uniform(3,6):.1f}' fill='{c}' opacity='{r.uniform(.6,1):.2f}'/>")
        else:
            s = r.uniform(18, 30)
            out.append(f"<path d='M{x:.0f},{y:.0f} q{s/2:.0f},{-s/2:.0f} {s:.0f},0 t{s:.0f},0' fill='none' stroke='{c}' stroke-width='4' stroke-linecap='round' transform='rotate({rot:.0f} {x:.0f} {y:.0f})' opacity='{r.uniform(.6,1):.2f}'/>")
    return ''.join(out)

def bokeh(w, h, seed, n):
    r = random.Random(seed); out = ''
    for _ in range(n):
        s = r.randint(20, 110); x, y = r.randint(-40, w), r.randint(-40, h); a = r.uniform(.08, .25)
        out += (f"<div class='abs' style='left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;"
                f"background:radial-gradient(circle,rgba(242,93,160,{a}) 0%,rgba(242,93,160,{a*.4:.2f}) 50%,rgba(242,93,160,0) 72%)'></div>")
    return out

def hanger_icon(cx, top, s):
    return (f"<svg class='abs' style='left:{cx-160*s}px;top:{top}px' width='{320*s}' height='{110*s}' viewBox='0 0 320 110'><defs>{G}</defs>"
            f"<g fill='none' stroke='url(#g)' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'>"
            f"<path d='M146,26 C146,8 176,6 178,24 C180,40 160,46 160,60'/><path d='M160,60 L22,100 L298,100 Z'/></g></svg>")

def T(top, html, pad=90):
    return f"<div class='abs' style='left:{pad}px;right:{pad}px;top:{top}px;text-align:center'>{html}</div>"

def page(w, h):
    st = h > 1400
    q = (dict(lt=150, L=160, tt=340, tf=74, dv=530, vt=580, vf=40, rt=800, rf=26, mt=860, mf=31, ft=1110, ff=62, yt=1195, yf=250, bt=1525, bf=32)
         if st else
         dict(lt=62, L=128, tt=130, tf=60, dv=292, vt=330, vf=32, rt=478, rf=22, mt=526, mf=25, ft=706, ff=50, yt=776, yf=200, bt=1046, bf=26))
    yc = q['yt'] + q['yf'] * .55
    avoid = [(110, q['tt'] - 40, w - 110, q['mt'] + 170), (170, q['ft'] - 50, w - 170, q['bt'] + 110), (w - 260, 0, w, q['lt'] + q['L'] + 30)]
    svg = (f"<svg class='abs' style='left:0;top:0' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{G}</defs>"
           + burst(150, q['lt'] + 90, 120, 22, 1, .85) 
           + burst(170, yc + 40, 130, 24, 3, .55, 2.5) + burst(w - 170, yc - 20, 150, 26, 4, .55, 2.5)
           + burst(540, yc, 330 if st else 270, 40, 5, .16, 2)
           + confetti(w, h, h, 260 if st else 190, avoid) + "</svg>")
    body = (bokeh(w, h, h + 3, 34) + svg +
        f"<div class='abs' style='right:66px;top:{q['lt']}px;width:{q['L']+12}px;height:{q['L']+12}px;border-radius:50%;padding:6px;background:{GOLDG};box-shadow:0 0 40px rgba(242,93,160,.35)'>"
        f"<img src='logo.png' style='width:100%;height:100%;border-radius:50%;display:block'></div>" +
        T(q['tt'], f"<div style='font-family:PF9;font-size:{q['tf']}px;line-height:1.12;color:{IV}'><span class='gold' style='padding:0 3px'>Gratidão</span> pelo ano<br>que se encerra!</div>") +
        f"<div class='abs gbg' style='left:420px;top:{q['dv']}px;width:240px;height:2px'></div>" +
        T(q['vt'], f"<div style='font-family:PFI;font-style:italic;font-size:{q['vf']}px;line-height:1.36;color:{IV}'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>", 110) +
        T(q['rt'], f"<div style='font-family:DM;font-size:{q['rf']}px;letter-spacing:2px;color:#FF8DC0'>(Romanos 15:13)</div>") +
        T(q['mt'], f"<div style='font-family:DM;font-size:{q['mf']}px;line-height:1.45;color:{IV};opacity:.92'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>", 130) +
        T(q['ft'], f"<div class='gold' style='font-family:PF9;font-size:{q['ff']}px;letter-spacing:4px;line-height:1.1;padding:0 6px;display:inline-block'>FELIZ ANO NOVO!</div>") +
        T(q['yt'], f"<div class='gold' style='font-family:PF9;font-size:{q['yf']}px;line-height:1;letter-spacing:6px;padding:0 10px;display:inline-block;filter:drop-shadow(0 0 24px rgba(242,93,160,.45))'>2027</div>") +
        T(q['bt'], f"<div style='font-family:DM;font-size:{q['bf']}px;line-height:1.4;color:{IV}'>Que seja repleto da paz,<br>da graça e das bênçãos do Senhor!</div>"))
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>.gold{{background:{GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent}}.gbg{{background:{GOLDG}}}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(70% 55% at 50% 62%,#3A1A2A 0%,#1F1A17 55%,#110E0C 100%)}}</style></head><body>"
            f"<div class='abs' style='inset:0'>{body}</div>"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(232,62,140,.7)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(232,62,140,.35)'></div></body></html>")

open(os.path.join(D, 'an5-feed.html'), 'w').write(page(1080, 1350))
open(os.path.join(D, 'an5-story.html'), 'w').write(page(1080, 1920))
