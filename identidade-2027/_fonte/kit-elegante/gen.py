import os, sys
D = os.path.dirname(os.path.abspath(__file__))
SP = "<svg viewBox='0 0 100 100' style='width:{s}px;height:{s}px;vertical-align:middle'><path d='M50 0 C54 36 64 46 100 50 C64 54 54 64 50 100 C46 64 36 54 0 50 C36 46 46 36 50 0Z' fill='{c}'/></svg>"
def sp(s=26, c='#E83E8C'): return SP.format(s=s, c=c)

GEN = {'arara.png', 'arvore.png', 'presente.png', 'flatlay.png'}
def page(w, h, photo, body, preview, fade_top, fade_end, pos='50% 50%'):
    ph_h = 1350
    if photo is None:
        bg = f"<div class='abs' style='left:0;top:0;width:{w}px;height:{ph_h}px;background:radial-gradient(90% 70% at 50% 30%, #FFF4F8 0%, #FAD1E2 55%, #F4A9C9 100%)'></div>"
    elif preview or photo not in GEN:
        bg = f"<img class='abs' src='img/{photo}' style='left:0;top:0;width:{w}px;height:{ph_h}px;object-fit:cover;object-position:{pos}'>"
    else:
        bg = ""
    transparent = (not preview) and photo in GEN
    grad = (f"<div class='abs' style='left:0;right:0;top:{fade_top}px;height:{fade_end-fade_top}px;"
            f"background:linear-gradient(180deg,rgba(232,62,140,0) 0%,rgba(232,62,140,.35) 35%,rgba(232,62,140,.85) 70%,#E83E8C 100%)'></div>"
            f"<div class='panel' style='top:{fade_end}px'></div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>html,body{{width:{w}px;height:{h}px;background:{'transparent' if transparent else '#E83E8C'}}}</style></head>"
            f"<body>{bg}{grad}<div class='frame'></div>"
            f"<img class='logo' src='logo.png' style='right:62px;top:62px;width:150px;height:150px'>{body}</body></html>")

def live_pill(top=78, left=66, txt='AO VIVO', fs=24):
    return f"<div class='live' style='left:{left}px;top:{top}px;font-size:{fs}px;padding:14px 28px'><i></i>{txt}</div>"

def label_pill(txt, top=78, left=66, fs=22):
    return f"<div class='live' style='left:{left}px;top:{top}px;font-size:{fs}px;padding:14px 28px;color:#E83E8C'>{txt}</div>"

def row(top, items, w=1080, vsize=84):
    cells = []
    for i, (k, v) in enumerate(items):
        if i: cells.append("<div class='bar'></div>")
        cells.append(f"<div style='text-align:center'><div class='k'>{k}</div><div class='v' style='font-size:{vsize}px'>{v}</div></div>")
    return f"<div class='row' style='left:0;width:{w}px;top:{top}px;justify-content:center'>{''.join(cells)}</div>"

def center(top, html, w=1080):
    return f"<div class='abs' style='left:60px;width:{w-120}px;top:{top}px;text-align:center'>{html}</div>"

def foot(bottom=58): return f"<div class='foot' style='bottom:{bottom}px'>@SANTOACHADOBZN</div>"


HEART = "<svg viewBox='0 0 100 90' style='position:absolute;{st}'><path d='M50 88 C20 64 0 46 0 26 C0 11 12 0 26 0 C37 0 45 6 50 14 C55 6 63 0 74 0 C88 0 100 11 100 26 C100 46 80 64 50 88Z' fill='{c}'/></svg>"
def heart(l, t, s, c='#E83E8C', r=0, o=1): return HEART.format(st=f"left:{l}px;top:{t}px;width:{s}px;height:{s*.9}px;transform:rotate({r}deg);opacity:{o}", c=c)
def hanger(l, t, w, c='#E83E8C', sw=7, r=0):
    return (f"<svg viewBox='0 0 200 120' style='position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{w*.6}px;transform:rotate({r}deg);overflow:visible'>"
            f"<path d='M86 26 C86 8 114 6 114 22 C114 32 100 33 100 44 L14 98 Q4 106 16 108 L184 108 Q196 106 186 98 L100 44' fill='none' stroke='{c}' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round'/></svg>")
def dress(l, t, w, c='#fff', o=1):
    return (f"<svg viewBox='0 0 100 140' style='position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{w*1.4}px;opacity:{o}'>"
            f"<path d='M38 4 L44 4 Q50 14 56 4 L62 4 L66 30 Q60 40 62 48 L92 134 Q50 142 8 134 L38 48 Q40 40 34 30 Z' fill='{c}'/></svg>")
def phone(l, t, w):
    h = w * 1.9
    rack = ''.join(dress(40 + i*52, 170, 44, c, 0.95) for i, c in enumerate(['#FFFFFF', '#FAD1E2', '#EFDBC0', '#FFFFFF']))
    return (f"<div class='abs' style='left:{l}px;top:{t}px;width:{w}px;height:{h}px;border-radius:{w*.16}px;background:#1F1A17;padding:{w*.045}px;box-shadow:0 30px 60px rgba(184,25,95,.35);transform:rotate(-6deg);z-index:3'>"
            f"<div style='position:relative;width:100%;height:100%;border-radius:{w*.12}px;overflow:hidden;background:linear-gradient(160deg,#F7A8CB 0%,#E83E8C 70%,#C9206F 100%)'>"
            f"<div style='position:absolute;left:50%;top:10px;width:30%;height:16px;margin-left:-15%;background:#1F1A17;border-radius:10px'></div>"
            f"<div style='position:absolute;left:18px;top:42px;background:#FF2D3F;color:#fff;font-weight:700;font-size:20px;letter-spacing:2px;padding:6px 14px;border-radius:8px'>LIVE</div>"
            f"<div style='position:absolute;left:104px;top:42px;background:rgba(0,0,0,.3);color:#fff;font-weight:700;font-size:20px;padding:6px 12px;border-radius:8px'>♥ 248</div>"
            f"<div style='position:absolute;left:30px;right:30px;top:160px;height:6px;background:#fff;border-radius:3px'></div>{rack}"
            f"<div style='position:absolute;left:18px;bottom:100px;background:rgba(255,255,255,.9);color:#1F1A17;font-size:19px;font-weight:700;padding:8px 14px;border-radius:16px'>quero o vestido! 😍</div>"
            f"<div style='position:absolute;left:18px;bottom:44px;background:rgba(255,255,255,.9);color:#1F1A17;font-size:19px;font-weight:700;padding:8px 14px;border-radius:16px'>separa pra mim ♡</div>"
            f"</div></div>")

# ======== v3: fotos reais dentro de celular, etiquetas, números ========
PHONE_ICON = "<svg viewBox='0 0 24 24' style='width:{s}px;height:{s}px;transform:rotate({r}deg)'><path fill='#fff' d='M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z'/></svg>"
def page_hole(w, h, photo, body, preview, hole, fade_top, fade_end, outside='#F9D3E3'):
    l, t, hw, hh, r, rot = hole
    bg = f"<img class='abs' src='img/{photo}' style='left:0;top:0;width:{w}px;height:{h}px;object-fit:cover'>" if preview else ""
    holediv = (f"<div class='abs' style='left:{l}px;top:{t}px;width:{hw}px;height:{hh}px;border-radius:{r}px;transform:rotate({rot}deg);"
               f"box-shadow:0 0 0 3000px {outside}'></div>")
    frame = (f"<div class='abs' style='left:{l-16}px;top:{t-16}px;width:{hw+32}px;height:{hh+32}px;border-radius:{r+16}px;border:16px solid #1F1A17;"
             f"transform:rotate({rot}deg);box-shadow:0 30px 60px rgba(184,25,95,.35);z-index:4'>"
             f"<div style='position:absolute;left:50%;top:-2px;width:{hw*.32}px;margin-left:-{hw*.16}px;height:26px;background:#1F1A17;border-radius:0 0 18px 18px'></div></div>")
    grad = (f"<div class='abs' style='left:0;right:0;top:{fade_top}px;height:{fade_end-fade_top}px;z-index:2;"
            f"background:linear-gradient(180deg,rgba(232,62,140,0) 0%,rgba(232,62,140,.6) 50%,#E83E8C 100%)'></div>"
            f"<div class='panel' style='top:{fade_end}px;z-index:2'></div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>html,body{{width:{w}px;height:{h}px;background:transparent}} .z5{{z-index:5}}</style></head>"
            f"<body>{bg}{holediv}{grad}{frame}<div class='frame'></div>"
            f"<img class='logo' src='logo.png' style='right:62px;top:62px;width:150px;height:150px;z-index:7'><div class='abs' style='inset:0;z-index:6'>{body}</div></body></html>")

H = {}
def scr(l, t, rot, html):  # conteúdo dentro da tela (mesma rotação do celular)
    return f"<div class='abs z5' style='left:{l}px;top:{t}px;transform-origin:0 0;z-index:5'>{html}</div>"

# Post Live: celular mostrando a live com roupas de verdade
LH = (380, 100, 330, 600, 46, -4)
cm = lambda n, t: f"<div style='display:inline-block;background:rgba(31,26,23,.55);color:#fff;font-size:20px;padding:8px 14px;border-radius:16px;margin-top:8px'><b>{n}</b> {t}</div><br>"
H['e-t-live'] = (1080, 1350, 'arara.png', LH, (690, 790),
    live_pill(txt='HOJE TEM LIVE') +
    f"<div class='abs' style='left:{LH[0]}px;top:{LH[1]}px;width:{LH[2]}px;height:{LH[3]}px;transform:rotate({LH[5]}deg);z-index:5'>"
    "<div style='position:absolute;left:18px;top:40px;background:#FF2D3F;color:#fff;font-weight:700;font-size:20px;letter-spacing:2px;padding:6px 14px;border-radius:8px'>● LIVE</div>"
    "<div style='position:absolute;left:126px;top:40px;background:rgba(31,26,23,.5);color:#fff;font-weight:700;font-size:20px;padding:6px 12px;border-radius:8px'>👁 1,2 mil</div>"
    "<div style='position:absolute;left:16px;bottom:24px;width:300px'>" + cm('Ana', 'quero o verde! 😍') + cm('Bia', 'separa pra mim ♡') + cm('Lu', 'tem tam. M?') + "</div>"
    "</div>" +
    heart(745, 300, 64, '#E83E8C', 12) + heart(790, 400, 46, '#FF6FAE', -10) + heart(760, 480, 34, '#E83E8C', 6) + heart(280, 220, 52, '#FF6FAE', -14) +
    center(770, "<div class='sc' style='font-size:72px'>toda segunda</div>") +
    center(840, "<div class='hd' style='font-size:140px'>Live Shop</div>") +
    row(1000, [('Começa às', '19h30'), ('No', 'Instagram')], vsize=76) +
    center(1150, f"<span class='pill c' style='font-size:24px;padding:16px 34px'>{sp(22)} ative o lembrete {sp(22)}</span>") + foot(), )

# Story convite: amiga chamando
CH = (250, 190, 580, 1080, 64, 0)
H['e-story-convite'] = (1080, 1920, 'flatlay.png', CH, (1300, 1400),
    f"<div class='abs' style='left:{CH[0]}px;top:{CH[1]}px;width:{CH[2]}px;height:{CH[3]}px;border-radius:{CH[4]}px;overflow:hidden;z-index:5'>"
    "<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(31,26,23,.72) 0%,rgba(31,26,23,.15) 38%,rgba(31,26,23,.1) 62%,rgba(31,26,23,.75) 100%)'></div>"
    "<div style='position:absolute;left:0;right:0;top:70px;text-align:center'>"
    "<div style='width:150px;height:150px;margin:0 auto;border-radius:50%;background:linear-gradient(135deg,#FF8FC0,#E83E8C);border:5px solid #fff;display:flex;align-items:center;justify-content:center;font-family:PF9;font-size:80px;color:#fff'>A</div>"
    "<div style='margin-top:22px;font-family:PF9;font-size:64px;color:#fff'>Amiga 💕</div>"
    "<div style='margin-top:8px;font-size:28px;color:rgba(255,255,255,.85);letter-spacing:1px'>chamada de vídeo…</div></div>"
    "<div style='position:absolute;left:40px;right:40px;top:470px;background:#fff;color:#1F1A17;border-radius:28px;padding:22px 26px;font-size:30px;font-weight:700;line-height:1.3;box-shadow:0 10px 30px rgba(0,0,0,.25)'>"
    "Amiga, corre! 🛍️ A live do brechó começa às 19h30, tem peça linda por R$5!</div>"
    "<div style='position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:space-around;text-align:center;color:#fff;font-size:24px;font-weight:700'>"
    "<div><div style='width:120px;height:120px;border-radius:50%;background:#FF3B30;display:flex;align-items:center;justify-content:center'>" + PHONE_ICON.format(s=60, r=135) + "</div><div style='margin-top:12px'>Recusar</div></div>"
    "<div><div style='width:120px;height:120px;border-radius:50%;background:#34C759;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px rgba(52,199,89,.3)'>" + PHONE_ICON.format(s=60, r=0) + "</div><div style='margin-top:12px'>Aceitar</div></div>"
    "</div></div>" +
    heart(120, 400, 70, '#E83E8C', -12) + heart(900, 560, 56, '#FF6FAE', 14) + heart(880, 300, 36, '#E83E8C', 8) +
    center(1400, "<div class='sc' style='font-size:96px'>amiga, bora?</div>") +
    center(1500, "<div class='hd' style='font-size:150px'>Live hoje</div>") +
    row(1680, [('Segunda', '14/12'), ('Ao vivo', '19h30')], vsize=84) +
    foot(60))

# Achados da semana com etiquetas de preço
def tag(l, t, price, r=0):
    return (f"<div class='abs' style='left:{l}px;top:{t}px;transform:rotate({r}deg);z-index:6;display:flex;align-items:center'>"
            f"<div style='width:0;height:0;border-top:30px solid transparent;border-bottom:30px solid transparent;border-right:26px solid #fff'></div>"
            f"<div style='background:#fff;color:#E83E8C;font-family:PF9;font-size:44px;padding:4px 20px 4px 8px;border-radius:0 12px 12px 0;box-shadow:0 8px 20px rgba(184,25,95,.3)'>{price}</div></div>")


P = {}
def post(name, photo, body, fade=(560, 790), pos='50% 50%'):
    P[name] = (1080, 1350, photo, body, fade, pos)
def tall(name, photo, body, fade=(1000, 1330), pos='50% 30%'):
    P[name] = (1080, 1920, photo, body, fade, pos)

# ---- cards da live ----
def card_live(name, photo, script, title, tsize, date, pill, fade=(560, 790)):
    dy = 0 if tsize < 150 else 30
    post(name, photo, live_pill() +
        center(690, f"<div class='sc' style='font-size:76px'>{script}</div>") +
        center(770, f"<div class='hd' style='font-size:{tsize}px'>{title}</div>") +
        row(950 + dy, [('Segunda', date), ('Ao vivo', '19h30')]) +
        center(1118 + dy, f"<span class='pill c' style='font-size:24px;padding:16px 34px'>{sp(22)} {pill} {sp(22)}</span>") +
        foot(), fade)

card_live('e-live14', 'arara.png', 'live de', 'Preços Mistos', 118, '14/12', 'com sorteio de brinde')
card_live('e-live21', 'arvore.png', 'especial de', 'Natal', 170, '21/12', 'peças de R$5 a R$10')
card_live('e-live28', 'presente.png', 'a última live', 'do Ano', 170, '28/12', 'peças de R$5 a R$10')

# ---- 6 modelos ----
post('e-t-live', None, live_pill(txt='HOJE TEM LIVE') + phone(380, 120, 300) +
    heart(720, 220, 70, '#E83E8C', 12) + heart(790, 330, 44, '#FF6FAE', -10) + heart(250, 300, 52, '#FF6FAE', -14) + heart(700, 440, 36, '#fff', 8) +
    center(690, "<div class='sc' style='font-size:76px'>toda segunda</div>") +
    center(770, "<div class='hd' style='font-size:150px'>Live Shop</div>") +
    row(950, [('Começa às', '19h30'), ('No', 'Instagram')], vsize=84) +
    center(1118, f"<span class='pill c' style='font-size:24px;padding:16px 34px'>{sp(22)} ative o lembrete {sp(22)}</span>") + foot(), fade=(620, 780))

post('e-t-achado', 'flatlay.png', label_pill('ACHADOS DA SEMANA') +
    tag(330, 300, 'R$15', -6) + tag(640, 330, 'R$10', 4) + tag(860, 470, 'R$12', -4) +
    center(720, "<div class='sc' style='font-size:76px'>achados da</div>") +
    center(800, "<div class='hd' style='font-size:150px'>Semana</div>") +
    center(980, "<div style='font-size:36px;font-weight:700;letter-spacing:1px'>blazer, tricô e bolsa · peças únicas</div>") +
    center(1080, f"<span class='pill w' style='font-size:24px;padding:16px 34px'>{sp(22)} corre que é peça única {sp(22)}</span>") + foot())

post('e-t-novidade', 'arara.png', label_pill('NOVIDADES NA ARARA') +
    center(700, "<div class='sc' style='font-size:76px'>chegou</div>") +
    center(780, "<div class='hd' style='font-size:160px'>Novidade</div>") +
    center(975, "<div style='font-size:36px;font-weight:700'>vestidos, blazers e muito mais</div>") +
    center(1080, f"<span class='pill c' style='font-size:24px;padding:16px 34px'>{sp(22)} vem ver na live de segunda {sp(22)}</span>") + foot())

post('e-t-promo', None, "<div class='live' style='left:66px;top:78px;font-size:24px;padding:14px 28px;background:#FF2D3F;color:#fff'><i style='background:#fff;box-shadow:0 0 0 6px rgba(255,255,255,.3)'></i>SÓ HOJE</div>" +
    center(230, "<div class='sc' style='font-size:96px;color:#E83E8C'>tudo por</div>") +
    center(300, "<div class='hd' style='font-size:420px;letter-spacing:-10px;color:#E83E8C;text-shadow:0 18px 40px rgba(184,25,95,.25)'>R$5</div>") +
    center(800, "<div class='hd' style='font-size:84px'>Promoção relâmpago</div>") +
    center(930, "<div style='font-size:36px;font-weight:700'>saias, blusas, calças e vestidos selecionados</div>") +
    row(1010, [('Loja', 'terça'), ('Horário', '15h às 19h30')], vsize=56) +
    center(1170, f"<span class='pill c' style='font-size:24px;padding:16px 34px'>{sp(22)} corre que é peça única {sp(22)}</span>") + foot(), fade=(640, 780))

post('e-t-versiculo', None, label_pill('PALAVRA DA SEMANA') +
    center(200, "<div style='font-family:PF9;font-size:360px;line-height:.8;color:#E83E8C;opacity:.9'>&ldquo;</div>") +
    center(470, "<div class='hd hi' style='font-size:74px;line-height:1.12;letter-spacing:0;color:#B8195F'>Reveste-se de força e dignidade; sorri diante do futuro.</div>") +
    center(860, "<div class='lab' style='font-size:28px;color:#fff'>Provérbios 31:25</div>") +
    center(960, "<div class='sc' style='font-size:78px;color:#fff'>Aqui tem Deus</div>") +
    center(1050, "<div class='sc' style='font-size:78px;color:#fff'>em cada detalhe</div>") + foot(), fade=(700, 830))

post('e-t-bastidores', None, label_pill('BASTIDORES') +
    hanger(250, 250, 300, '#E83E8C', 7, -8) + hanger(520, 230, 300, '#B8195F', 7, 6) + heart(470, 420, 120, '#E83E8C') +
    heart(800, 200, 50, '#FF6FAE', 14) + heart(200, 470, 40, '#FF6FAE', -12) +
    center(700, "<div class='sc' style='font-size:76px'>por trás do</div>") +
    center(780, "<div class='hd' style='font-size:160px'>Brechó</div>") +
    center(965, "<div style='font-size:36px;font-weight:700;line-height:1.35'>Chegou doação! Obrigada a cada pessoa<br>que faz o Santo Achado acontecer ♡</div>") +
    center(1110, f"<span class='pill c' style='font-size:24px;padding:16px 34px'>{sp(22)} cada peça ajuda quem precisa {sp(22)}</span>") + foot(), fade=(620, 780))

# ---- story e reels (1080x1920) ----
tall('e-story-live', 'arara.png', live_pill(top=120, txt='HOJE TEM LIVE', fs=28) +
    center(1290, "<div class='sc' style='font-size:96px'>hoje tem</div>") +
    center(1370, "<div class='hd' style='font-size:230px'>Live</div>") +
    row(1618, [('Segunda', '14/12'), ('Ao vivo', '19h30')], vsize=92) +
    center(1790, f"<span class='pill c' style='font-size:28px;padding:18px 38px'>{sp(24)} com sorteio de brinde {sp(24)}</span>"), pos='50% 20%')

def reel(name, photo, script, big, sub, pos='50% 25%'):
    tall(name, photo, label_pill('REELS', top=120, fs=24) +
        center(1270, f"<div class='sc' style='font-size:100px'>{script}</div>") +
        center(1370, f"<div class='hd' style='font-size:130px;line-height:1'>{big}</div>") +
        center(1680, f"<span class='pill c' style='font-size:28px;padding:18px 38px'>{sp(24)} {sub} {sp(24)}</span>") +
        foot(70), pos=pos)

tall('e-reel-look', 'flatlay.png', label_pill('REELS', top=120, fs=24) +
    center(1150, "<div class='sc' style='font-size:100px'>look completo até</div>") +
    center(1230, "<div class='hd' style='font-size:400px;letter-spacing:-12px;line-height:1;text-shadow:0 20px 50px rgba(120,0,50,.35)'>R$20</div>") +
    center(1690, f"<span class='pill c' style='font-size:30px;padding:18px 40px'>{sp(26)} só peças do brechó {sp(26)}</span>") + foot(70), fade=(860, 1130))
reel('e-reel-pov', 'arara.png', 'pov: achei uma', 'camisa de seda<br>por R$10', 'assista até o final')
tall('e-reel-cinco', 'arara.png', label_pill('REELS', top=120, fs=24) + "<div class='abs' style='left:202px;top:330px;width:76px;height:76px;border-radius:50%;background:#fff;color:#E83E8C;font-family:PF9;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(184,25,95,.35);z-index:6'>1</div><div class='abs' style='left:432px;top:330px;width:76px;height:76px;border-radius:50%;background:#fff;color:#E83E8C;font-family:PF9;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(184,25,95,.35);z-index:6'>2</div><div class='abs' style='left:562px;top:330px;width:76px;height:76px;border-radius:50%;background:#fff;color:#E83E8C;font-family:PF9;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(184,25,95,.35);z-index:6'>3</div><div class='abs' style='left:672px;top:380px;width:76px;height:76px;border-radius:50%;background:#fff;color:#E83E8C;font-family:PF9;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(184,25,95,.35);z-index:6'>4</div><div class='abs' style='left:802px;top:330px;width:76px;height:76px;border-radius:50%;background:#fff;color:#E83E8C;font-family:PF9;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(184,25,95,.35);z-index:6'>5</div>" +
    center(1250, "<div class='sc' style='font-size:100px'>5 peças da</div>") +
    center(1350, "<div class='hd' style='font-size:140px;line-height:1'>live de amanhã</div>") +
    center(1680, f"<span class='pill c' style='font-size:28px;padding:18px 38px'>{sp(24)} segunda · 19h30 {sp(24)}</span>") + foot(70))




if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    args = []
    for k, (w, h, photo, body, fade, pos) in P.items():
        pv = mode == 'preview'
        fn = k + ('-pv' if pv else '-ov') + '.html'
        open(os.path.join(D, fn), 'w').write(page(w, h, photo, body, pv, *fade, pos=pos))
        args.append(f"{fn}:{w}:{h}")
    for k, (w, h, photo, hole, fade, body) in H.items():
        pv = mode == 'preview'
        fn = k + ('-pv' if pv else '-ov') + '.html'
        open(os.path.join(D, fn), 'w').write(page_hole(w, h, photo, body, pv, hole, *fade))
        args.append(f"{fn}:{w}:{h}")
    print(' '.join(args))
