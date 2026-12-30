# Ano Novo 2027 — modelo "varal de polaroids" com as fotos da loja, fundo rosa (textos da Bimba)
import os, random
D = os.path.dirname(os.path.abspath(__file__))
GOLDG = 'linear-gradient(135deg,#8A6418 0%,#C9A24A 38%,#9C7623 58%,#D6B45A 80%,#8A6418 100%)'
PL = '#4A1F35'

def T(top, html, l=90, r=90):
    return f"<div class='abs' style='left:{l}px;right:{r}px;top:{top}px;text-align:center'>{html}</div>"

def sag(x, x0=40, x1=1040, y0=118, d=70):
    t = (x - x0) / (x1 - x0)
    return y0 + 4 * d * t * (1 - t)

def polaroid(cx, src, pos, rot, px=.5):
    w, ph = 224, 232
    top = sag(cx) - 6
    pin = (f"<div class='abs' style='left:{w*px-11:.0f}px;top:-26px;width:22px;height:54px;border-radius:4px;"
           f"background:linear-gradient(90deg,#C99A6B,#E7C49B 45%,#B9875A);box-shadow:0 2px 4px rgba(74,31,53,.3)'>"
           f"<div style='position:absolute;left:3px;right:3px;top:24px;height:4px;background:#8C6A44;border-radius:2px'></div></div>")
    return (f"<div class='abs' style='left:{cx - w/2:.0f}px;top:{top:.0f}px;width:{w}px;height:{ph+70}px;background:#FFFDF9;"
            f"padding:11px 11px 0;box-sizing:border-box;transform:rotate({rot}deg);transform-origin:50% 0;box-shadow:0 14px 26px rgba(122,42,78,.25)'>"
            f"<div style='width:100%;height:{ph}px;overflow:hidden'><img src='img/{src}' style='width:100%;height:100%;object-fit:cover;object-position:{pos};display:block'></div>{pin}</div>")

def confetti(boxes, seed, n):
    r = random.Random(seed); out = ''
    for _ in range(n):
        x0, y0, x1, y1 = r.choice(boxes); x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        bg = f"background:{GOLDG}" if r.random() < .7 else "background:#E86A9A"
        if r.random() < .55:
            out += f"<div class='abs' style='left:{x:.0f}px;top:{y:.0f}px;width:{r.uniform(6,10):.0f}px;height:{r.uniform(12,20):.0f}px;border-radius:2px;{bg};transform:rotate({r.uniform(0,180):.0f}deg)'></div>"
        else:
            s = r.uniform(5, 9)
            out += f"<div class='abs' style='left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px;border-radius:50%;{bg}'></div>"
    return out

def page():
    w, h = 1080, 1350
    pts = ' '.join(f"{x},{sag(x):.1f}" for x in range(40, 1041, 20))
    string = (f"<svg class='abs' width='{w}' height='{h}' style='left:0;top:0'>"
              f"<polyline points='{pts}' fill='none' stroke='#C9A24A' stroke-width='3'/></svg>")
    pics = (polaroid(172, 'look.jpg', '80% 4%', -5, .25) + polaroid(416, 'host.jpg', '50% 25%', 3, .78) +
            polaroid(664, 'sueter.jpg', '45% 0%', -3, .2) + polaroid(908, 'jeans.jpg', '50% 15%', 5, .2))
    texts = (T(548, f"<div style='font-family:PF9;font-size:56px;line-height:1.1;color:{PL}'><span class='gold' style='padding:0 3px'>Gratidão</span> pelo ano<br>que se encerra!</div>") +
             f"<div class='abs' style='left:460px;top:684px;width:160px;height:2px;background:{GOLDG}'></div>" +
             T(704, f"<div style='font-family:PFI;font-style:italic;font-size:29px;line-height:1.36;color:{PL}'>“Ora, o Deus de esperança vos encha de todo o gozo e paz em crença, para que abundeis em esperança pela virtude do Espírito Santo.”</div>", 100, 100) +
             T(830, f"<div style='font-family:DM;font-weight:700;font-size:22px;letter-spacing:2px;color:#9C7623'>(Romanos 15:13)</div>") +
             T(868, f"<div style='font-family:DM;font-size:25px;line-height:1.42;color:{PL}'>Que possamos continuar caminhando juntos neste novo ciclo, cumprindo com alegria o propósito para o qual fomos chamados.</div>", 100, 100) +
             T(960, f"<div class='gold' style='font-family:PF9;font-size:46px;letter-spacing:3px;line-height:1.1;padding:0 4px;display:inline-block'>FELIZ ANO NOVO!</div>") +
             T(1014, f"<div class='gold' style='font-family:PF9;font-size:150px;line-height:1;letter-spacing:6px;padding:0 8px;display:inline-block;filter:drop-shadow(0 4px 6px rgba(138,100,24,.25))'>2027</div>") +
             T(1172, f"<div style='font-family:DM;font-size:27px;line-height:1.38;color:{PL}'>Que seja repleto da paz,<br>da graça e das bênçãos do Senhor!</div>"))
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>.gold{{background:{GOLDG};-webkit-background-clip:text;background-clip:text;color:transparent}}"
            f"html,body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(90% 70% at 50% 55%,#FDEAF1 0%,#F9D3E1 55%,#F3BCD0 100%)}}</style></head><body>"
            f"{confetti([(50, 470, 200, 540), (880, 470, 1030, 540), (50, 960, 190, 1160), (890, 960, 1030, 1160), (50, 1250, 1030, 1300)], 5, 55)}"
            f"<div class='abs' style='inset:30px;border:1.5px solid rgba(201,162,74,.75)'></div>"
            f"<div class='abs' style='inset:40px;border:1px solid rgba(201,162,74,.35)'></div>"
            f"{string}{pics}"
            f"<div class='abs' style='left:{540-48}px;top:44px;width:96px;height:96px;border-radius:50%;padding:4px;background:{GOLDG};box-sizing:border-box;box-shadow:0 6px 14px rgba(122,42,78,.22)'><img src='logo.png' style='width:100%;height:100%;border-radius:50%;display:block'></div>"
            f"{texts}</body></html>")

open(os.path.join(D, 'an14-varal.html'), 'w').write(page())
