# Ano Novo 2027 com os textos da Bimba — só dourado + preto, delicado
import os
D = os.path.dirname(os.path.abspath(__file__))
from gen7 import G, GOLDG, star
import random
def dust(w, h, seed, n):
    r = random.Random(seed); out = ''
    for _ in range(n * 2):
        x, y = r.randint(48, w - 48), r.randint(48, h - 48)
        if 120 < x < w - 120: continue
        s = r.choice([3, 4, 5])
        out += f"<div class='abs' style='left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:{GOLDG};opacity:{r.uniform(.35,.85):.2f}'></div>"
    return out
BK = '#1F1A17'

def hanger(cx, top, s):
    W, H = 620, 720
    return f"""<svg class='abs' style='left:{cx-W*s/2}px;top:{top}px' width='{W*s}' height='{H*s}' viewBox='0 0 {W} {H}'>
<defs>{G}<filter id='sh' x='-60%' y='-40%' width='220%' height='200%'><feDropShadow dx='0' dy='10' stdDeviation='12' flood-color='#1F1A17' flood-opacity='.22'/></filter></defs>
<g fill='none' stroke='url(#g)' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'>
 <path d='M286,58 C286,30 334,26 338,56 C342,82 310,92 310,118'/>
 <path d='M310,118 L46,268 Q30,280 48,284 L572,284 Q590,280 574,268 Z'/></g>
<g transform='rotate(-4 310 330)' filter='url(#sh)'>
 <path d='M310,316 L420,380 L420,620 L200,620 L200,380 Z' fill='{BK}'/>
 <path d='M310,330 L408,388 L408,608 L212,608 L212,388 Z' fill='none' stroke='url(#g)' stroke-width='2'/>
 <circle cx='310' cy='372' r='12' fill='none' stroke='url(#g)' stroke-width='4'/>
 <text x='310' y='528' text-anchor='middle' font-family='PF9' font-size='70' fill='url(#g)'>2027</text></g>
<path d='M310,284 L312,362' stroke='#C9A24A' stroke-width='2.5' fill='none'/></svg>"""

def divider(top, w=360):
    h = (w - 50) // 2
    st_ = star(0, 0, 22).replace("class='abs' ", '')
    return (f"<div class='abs' style='left:{540-w//2}px;top:{top}px;width:{w}px;display:flex;align-items:center;justify-content:center;gap:14px'>"
            f"<div style='width:{h}px;height:1.5px;background:{GOLDG}'></div>{st_}<div style='width:{h}px;height:1.5px;background:{GOLDG}'></div></div>")

def T(top, html, pad=90):
    return f"<div class='abs' style='left:{pad}px;right:{pad}px;top:{top}px;text-align:center'>{html}</div>"

def page(w, h):
    if h < 1400:
        q = dict(lt=66, L=132, lr=66, tt=128, tf=60, dv=290, vt=330, vf=32, rt=480, rf=22, mt=530, mf=25, ft=672, ff=48, ht=728, hs=.68, bt=1194, bf=25)
    else:
        q = dict(lt=150, L=160, lr=72, tt=340, tf=74, dv=540, vt=590, vf=40, rt=810, rf=26, mt=875, mf=31, ft=1080, ff=60, ht=1150, hs=.8, bt=1712, bf=31)
    body = (dust(w, h, h + 7, 110) + star(120, q['tt'] + 10, 30) + star(150, q['lt'] + 20, 24) + star(110, q['ft'] + 40, 22) + star(920, q['ht'] + 120, 28) +
        f"<img class='abs' src='logo.png' style='right:{q['lr']}px;top:{q['lt']}px;width:{q['L']}px;height:{q['L']}px;border-radius:50%'>" +
        T(q['tt'], f"<div style='font-family:PF9;font-size:{q['tf']}px;line-height:1.12;color:{BK}'><span class='gold' style='padding:0 3px'>Gratidão</span> pelo ano<br>que se encerra!</div>") +
        divider(q['dv']) +
        T(q['vt'], f"<div style='font-family:PFI;font-style:italic;font-size:{q['vf']}px;line-height:1.36;color:{BK}'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>", 110) +
        T(q['rt'], f"<div style='font-family:DM;font-size:{q['rf']}px;letter-spacing:2px;color:#A8812C'>(Romanos 15:13)</div>") +
        T(q['mt'], f"<div style='font-family:DM;font-size:{q['mf']}px;line-height:1.45;color:{BK}'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>", 130) +
        T(q['ft'], f"<div class='gold' style='font-family:PF9;font-size:{q['ff']}px;letter-spacing:3px;line-height:1.1;padding:0 6px;display:inline-block'>FELIZ ANO NOVO!</div>") +
        hanger(540, q['ht'], q['hs']) +
        T(q['bt'], f"<div style='font-family:DM;font-size:{q['bf']}px;line-height:1.4;color:{BK}'>Que seja repleto da paz,<br>da graça e das bênçãos do Senhor!</div>"))
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>.gold{{background:{GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent}}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(80% 60% at 50% 42%,#FFFDF9 0%,#FAF4EA 60%,#F2E7D6 100%)}}</style></head><body>"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(201,162,74,.65)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(201,162,74,.35)'></div>"
            f"<div class='abs' style='inset:0'>{body}</div></body></html>")

open(os.path.join(D, 'an3-feed.html'), 'w').write(page(1080, 1350))
open(os.path.join(D, 'an3-story.html'), 'w').write(page(1080, 1920))
