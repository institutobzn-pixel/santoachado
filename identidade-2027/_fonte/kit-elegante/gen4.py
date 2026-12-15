# v4: paleta preto + areia + rosa chá + rosa pink + dourado
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
from gen import sp, heart, hanger, PHONE_ICON

BK, AR, CH, PK, GD = '#1F1A17', '#EFDBC0', '#FAD1E2', '#E83E8C', '#C9A24A'
GOLDG = 'linear-gradient(135deg,#9A7424 0%,#E9CF85 35%,#C9A24A 55%,#F6E3A6 75%,#A8812C 100%)'
CSS = f"""
.gold {{ background:{GOLDG}; -webkit-background-clip:text; background-clip:text; color:transparent; }}
.gbg {{ background:{GOLDG}; }}
.k2 {{ font-weight:700; letter-spacing:5px; font-size:24px; text-transform:uppercase; }}
.v2 {{ font-family:PF9, serif; line-height:1; font-variant-numeric:lining-nums; }}
"""

def doc(w, h, bg, hole, photo, body, preview, frame):
    if hole:
        x, y, hw, hh, r = hole
        img = (f"<img class='abs' src='img/{photo}' style='left:{x}px;top:{y}px;width:{hw}px;height:{hh}px;object-fit:cover'>" if preview else "")
        base = (f"{img}<div class='abs' style='left:{x}px;top:{y}px;width:{hw}px;height:{hh}px;border-radius:{r};"
                f"box-shadow:0 0 0 4000px {bg}'></div>")
        bodybg = 'transparent'
    else:
        base, bodybg = '', bg
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'><style>{CSS}"
            f"html,body{{width:{w}px;height:{h}px;background:{bodybg};overflow:hidden}}</style></head><body>{base}"
            f"<div class='abs' style='inset:28px;border:2px solid {frame};border-radius:6px;z-index:8'></div>"
            f"<img class='logo' src='logo.png' style='right:62px;top:62px;width:150px;height:150px;z-index:9'>"
            f"<div class='abs' style='inset:0;z-index:6'>{body}</div></body></html>")

def C(top, html, w=1080):
    return f"<div class='abs' style='left:60px;width:{w-120}px;top:{top}px;text-align:center'>{html}</div>"
def pill(txt, bg, fg, top=78, left=66, fs=22, dot=None):
    d = f"<i style='width:18px;height:18px;border-radius:50%;background:{dot};display:inline-block;box-shadow:0 0 0 6px {dot}33'></i>" if dot else ''
    return (f"<div class='abs' style='left:{left}px;top:{top}px;display:inline-flex;align-items:center;gap:14px;background:{bg};color:{fg};"
            f"font-weight:700;letter-spacing:5px;font-size:{fs}px;padding:14px 28px;border-radius:100px;box-shadow:0 8px 24px rgba(0,0,0,.18)'>{d}{txt}</div>")
def cpill(top, txt, bg, fg, fs=24, star=None):
    s = sp(fs - 2, star or fg)
    return C(top, f"<span style='display:inline-flex;align-items:center;gap:12px;background:{bg};color:{fg};font-weight:700;letter-spacing:3px;"
                  f"text-transform:uppercase;font-size:{fs}px;padding:16px 34px;border-radius:100px'>{s} {txt} {s}</span>")
def row2(top, items, kc, vc, bar, vs=64):
    cells = []
    for i, (k, v) in enumerate(items):
        if i: cells.append(f"<div style='width:2px;background:{bar};align-self:stretch;margin:0 34px'></div>")
        cells.append(f"<div style='text-align:center'><div class='k2' style='color:{kc}'>{k}</div><div class='v2' style='font-size:{vs}px;color:{vc}'>{v}</div></div>")
    return f"<div class='abs' style='left:0;width:1080px;top:{top}px;display:flex;justify-content:center'>{''.join(cells)}</div>"
def outline(x, y, w, h, r, c=GD, off=16, wgt=2):
    return f"<div class='abs' style='left:{x-off}px;top:{y-off}px;width:{w+2*off}px;height:{h+2*off}px;border:{wgt}px solid {c};border-radius:{r}'></div>"
def gline(top, w=160):
    return f"<div class='abs gbg' style='left:{540-w//2}px;top:{top}px;width:{w}px;height:3px;border-radius:2px'></div>"
def foot(c, bottom=58):
    return f"<div class='abs' style='left:0;right:0;bottom:{bottom}px;text-align:center;font-weight:700;letter-spacing:6px;font-size:22px;color:{c}'>@SANTOACHADOBZN</div>"
def ptag(l, t, price, r=0):
    return (f"<div class='abs' style='left:{l}px;top:{t}px;transform:rotate({r}deg);display:flex;align-items:center;filter:drop-shadow(0 8px 14px rgba(0,0,0,.3))'>"
            f"<div style='width:0;height:0;border-top:30px solid transparent;border-bottom:30px solid transparent;border-right:26px solid {BK}'></div>"
            f"<div style='background:{BK};font-family:PF9;font-size:42px;padding:4px 20px 4px 6px;border-radius:0 10px 10px 0;display:flex;align-items:center;gap:10px'>"
            f"<i style='width:10px;height:10px;border-radius:50%;background:{AR}'></i><span class='gold'>{price}</span></div></div>")
def num(cx, cy, n, s=78):
    return (f"<div class='abs gbg' style='left:{cx-s//2}px;top:{cy-s//2}px;width:{s}px;height:{s}px;border-radius:50%;color:{BK};font-family:PF9;font-size:{int(s*.58)}px;"
            f"display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.4);border:3px solid {BK}'>{n}</div>")
def gsp(l, t, s): return f"<div class='abs' style='left:{l}px;top:{t}px'>{sp(s, GD)}</div>"

P = {}
# ---------- POSTS 1080x1350 ----------
WA = (90, 250, 900, 650, '24px')
P['f-achado'] = (1080, 1350, AR, WA, 'rack1.jpg', 'rgba(31,26,23,.22)',
    pill('ACHADOS DA SEMANA', BK, AR, dot=GD) + outline(*WA) +
    ptag(450, 640, 'R$15', -5) + ptag(650, 520, 'R$10', 4) + ptag(745, 390, 'R$12', -3) +
    C(925, f"<div class='sc' style='font-size:74px;color:{PK}'>achados da</div>") +
    C(990, f"<div class='hd' style='font-size:150px;color:{BK}'>Semana</div>") +
    gline(1152) +
    C(1172, f"<div style='font-size:32px;font-weight:700;color:{BK};letter-spacing:1px'>tricôs, casacos e estampas · peças únicas</div>") + foot('rgba(31,26,23,.6)'))

WN = (190, 200, 700, 700, '350px 350px 20px 20px')
P['f-novidade'] = (1080, 1350, BK, WN, 'rack3.jpg', 'rgba(201,162,74,.55)',
    pill('NOVIDADES NA ARARA', CH, BK) + outline(*WN[:4], '366px 366px 32px 32px') +
    gsp(96, 520, 44) + gsp(930, 640, 34) + gsp(120, 760, 26) + gsp(900, 470, 22) +
    C(930, f"<div class='sc' style='font-size:76px;color:{CH}'>chegou</div>") +
    C(995, "<div class='hd gold' style='font-size:156px;padding:0 10px'>Novidade</div>") +
    C(1170, f"<div style='font-size:32px;font-weight:700;color:{AR};letter-spacing:1px'>vestidos, blazers e muito mais</div>") + foot('rgba(239,219,192,.7)'))

P['f-promo'] = (1080, 1350, CH, None, None, 'rgba(31,26,23,.2)',
    pill('SÓ HOJE', BK, '#fff', dot='#FF2D3F') +
    f"<div class='abs' style='left:190px;top:205px;width:700px;height:700px;border-radius:50%;border:3px solid {GD}'></div>" +
    f"<div class='abs' style='left:214px;top:229px;width:652px;height:652px;border-radius:50%;border:1px dashed {GD}'></div>" +
    gsp(170, 260, 50) + gsp(860, 800, 40) + gsp(880, 300, 26) +
    C(250, f"<div class='sc' style='font-size:96px;color:{PK}'>tudo por</div>") +
    C(330, f"<div class='hd' style='font-size:440px;letter-spacing:-12px;color:{BK}'>R$5</div>") +
    f"<div class='abs' style='left:0;right:0;top:900px;bottom:0;background:{BK}'></div>" +
    C(950, "<div class='hd gold' style='font-size:84px;padding:0 8px'>Promoção relâmpago</div>") +
    C(1050, f"<div style='font-size:30px;font-weight:700;color:{AR}'>saias, blusas, calças e vestidos selecionados</div>") +
    row2(1115, [('Loja', 'terça'), ('Horário', '15h às 19h30')], CH, '#fff', 'rgba(201,162,74,.7)', vs=54) + foot('rgba(239,219,192,.7)', 50))

P['f-versiculo'] = (1080, 1350, BK, None, None, 'rgba(201,162,74,.55)',
    pill('PALAVRA DA SEMANA', GD, BK) +
    C(190, "<div class='gold' style='font-family:PF9;font-size:300px;line-height:.8'>&ldquo;</div>") +
    C(430, f"<div class='hd hi' style='font-size:72px;line-height:1.14;letter-spacing:0;color:{AR}'>Reveste-se de força e dignidade; sorri diante do futuro.</div>") +
    gline(820, 120) +
    C(850, "<div class='lab gold' style='font-size:28px'>Provérbios 31:25</div>") +
    C(950, f"<div class='sc' style='font-size:84px;color:{PK}'>Aqui tem Deus</div>") +
    C(1045, f"<div class='sc' style='font-size:84px;color:{PK}'>em cada detalhe</div>") + foot('rgba(239,219,192,.7)'))

WB = (270, 210, 540, 540, '4px')
P['f-bastidores'] = (1080, 1350, PK, WB, 'thr1.jpg', 'rgba(255,255,255,.6)',
    pill('BASTIDORES', BK, CH) +
    f"<div class='abs' style='left:238px;top:178px;width:604px;height:720px;border:32px solid {AR};border-bottom-width:150px;border-radius:6px;box-shadow:0 24px 50px rgba(90,0,40,.35)'></div>" +
    f"<div class='abs gbg' style='left:470px;top:160px;width:140px;height:40px;transform:rotate(-4deg);opacity:.92'></div>" +
    f"<div class='abs' style='left:238px;top:775px;width:604px;text-align:center' ><span class='sc' style='font-size:62px;color:{BK}'>separando doações ♡</span></div>" +
    heart(860, 300, 56, CH, 14) + heart(160, 560, 44, BK, -12) + gsp(850, 700, 34) +
    C(935, f"<div class='sc' style='font-size:72px;color:{CH}'>por trás do</div>") +
    C(1000, "<div class='hd' style='font-size:150px'>Brechó</div>") +
    C(1160, "<div style='font-size:30px;font-weight:700;line-height:1.35'>obrigada a cada pessoa que faz o Santo Achado acontecer</div>") + foot('rgba(255,255,255,.8)', 46))

# ---------- STORY / REELS 1080x1920 ----------
CH_ = (250, 190, 580, 1080, '64px')
call = (f"<div class='abs' style='left:250px;top:190px;width:580px;height:1080px;border-radius:64px;overflow:hidden'>"
    "<div style='position:absolute;inset:0;background:linear-gradient(180deg,rgba(31,26,23,.72) 0%,rgba(31,26,23,.15) 38%,rgba(31,26,23,.1) 62%,rgba(31,26,23,.75) 100%)'></div>"
    "<div style='position:absolute;left:0;right:0;top:70px;text-align:center'>"
    f"<div class='gbg' style='width:150px;height:150px;margin:0 auto;border-radius:50%;border:5px solid #fff;display:flex;align-items:center;justify-content:center;font-family:PF9;font-size:80px;color:{BK}'>A</div>"
    "<div style='margin-top:22px;font-family:PF9;font-size:64px;color:#fff'>Amiga 💕</div>"
    "<div style='margin-top:8px;font-size:28px;color:rgba(255,255,255,.85);letter-spacing:1px'>chamada de vídeo…</div></div>"
    f"<div style='position:absolute;left:40px;right:40px;top:470px;background:#fff;color:{BK};border-radius:28px;padding:22px 26px;font-size:30px;font-weight:700;line-height:1.3;box-shadow:0 10px 30px rgba(0,0,0,.25)'>"
    "Amiga, corre! 🛍️ A live do brechó começa às 19h30, tem peça linda por R$5!</div>"
    "<div style='position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:space-around;text-align:center;color:#fff;font-size:24px;font-weight:700'>"
    "<div><div style='width:120px;height:120px;border-radius:50%;background:#FF3B30;display:flex;align-items:center;justify-content:center'>" + PHONE_ICON.format(s=60, r=135) + "</div><div style='margin-top:12px'>Recusar</div></div>"
    "<div><div style='width:120px;height:120px;border-radius:50%;background:#34C759;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px rgba(52,199,89,.3)'>" + PHONE_ICON.format(s=60, r=0) + "</div><div style='margin-top:12px'>Aceitar</div></div>"
    "</div></div>")
P['f-convite'] = (1080, 1920, BK, CH_, 'ph3.jpg', 'rgba(201,162,74,.55)',
    f"<div class='abs gbg' style='left:230px;top:170px;width:620px;height:1120px;border-radius:82px;z-index:-1;"
    f"-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;padding:16px;box-shadow:0 30px 60px rgba(0,0,0,.5)'></div>" +
    f"<div class='abs' style='left:442px;top:190px;width:196px;height:30px;background:{BK};border-radius:0 0 18px 18px'></div>" +
    call + heart(120, 420, 70, PK, -12) + heart(900, 580, 56, CH, 14) + gsp(880, 300, 40) + gsp(130, 900, 30) +
    C(1370, f"<div class='sc' style='font-size:96px;color:{PK}'>amiga, bora?</div>") +
    C(1470, "<div class='hd' style='font-size:160px'>Live hoje</div>") +
    row2(1660, [('Segunda', '14/12'), ('Ao vivo', '19h30')], GD, '#fff', 'rgba(201,162,74,.7)', vs=84) + foot(CH + 'AA', 60))

WL = (70, 220, 940, 980, '28px')
P['f-look'] = (1080, 1920, AR, WL, 'fl1.jpg', 'rgba(31,26,23,.22)',
    pill('REELS', BK, AR, top=110, fs=24) + outline(*WL) + gsp(940, 1180, 40) + gsp(90, 1240, 28) +
    C(1250, f"<div class='sc' style='font-size:100px;color:{PK}'>look completo até</div>") +
    C(1335, f"<div class='hd' style='font-size:380px;letter-spacing:-10px;line-height:.92;color:{BK}'>R$20</div>") +
    gline(1722, 260) +
    cpill(1748, 'só peças do brechó', BK, AR, fs=28, star=GD) + foot('rgba(31,26,23,.55)', 44))

WP = (70, 220, 940, 980, '470px 470px 28px 28px')
P['f-pov'] = (1080, 1920, CH, WP, 'sb4.jpg', 'rgba(31,26,23,.2)',
    pill('REELS', BK, CH, top=110, fs=24) + outline(*WP[:4], '486px 486px 40px 40px', c=PK) +
    heart(940, 700, 56, PK, 14) + heart(80, 980, 44, BK, -10) +
    C(1260, f"<div class='sc' style='font-size:100px;color:{PK}'>pov: achei uma</div>") +
    C(1360, f"<div class='hd' style='font-size:136px;line-height:1;color:{BK}'>camisa de seda</div>") +
    C(1500, f"<div class='hd' style='font-size:136px;line-height:1;color:{BK}'>por <span style='color:{PK}'>R$10</span></div>") +
    cpill(1710, 'assista até o final', BK, '#fff', fs=28, star=PK) + foot('rgba(31,26,23,.55)', 44))

WC = (60, 200, 960, 1040, '28px')
def mp(X, Y):  # coordenada da foto (1080x1350) -> janela
    s = max(WC[2] / 1080, WC[3] / 1350); oy = (1350 * s - WC[3]) / 2; ox = (1080 * s - WC[2]) / 2
    return int(WC[0] + X * s - ox), int(WC[1] + Y * s - oy)
P['f-cinco'] = (1080, 1920, BK, WC, 'thr4.jpg', 'rgba(201,162,74,.55)',
    pill('REELS', GD, BK, top=110, fs=24) + outline(*WC) +
    ''.join(num(60 + x, 200 + y, i + 1) for i, (x, y) in enumerate([(505, 640), (580, 790), (650, 540), (745, 660), (865, 570)])) +
    C(1290, f"<div class='sc' style='font-size:100px;color:{PK}'>5 peças da</div>") +
    C(1390, "<div class='hd gold' style='font-size:150px;line-height:1;padding:0 10px'>live de amanhã</div>") +
    cpill(1730, 'segunda · 19h30', CH, BK, fs=28, star=PK) + foot('rgba(239,219,192,.6)', 44))

# ---------- DESTAQUES (capas circulares) ----------
ICON = {
 'live': "<circle cx='50' cy='50' r='12' fill='{c}'/><path d='M28 28a31 31 0 0 0 0 44M72 28a31 31 0 0 1 0 44M18 18a45 45 0 0 0 0 64M82 18a45 45 0 0 1 0 64' fill='none' stroke='{c}' stroke-width='6' stroke-linecap='round'/>",
 'achados': "<path d='M43 26C43 14 57 13 57 23C57 30 50 31 50 38L12 66Q6 71 13 72L87 72Q94 71 88 66L50 38' fill='none' stroke='{c}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>",
 'precos': "<path d='M48 14H82V48L46 84L14 52Z' fill='none' stroke='{c}' stroke-width='6' stroke-linejoin='round'/><circle cx='68' cy='28' r='6' fill='{c}'/>",
 'doacoes': "<path d='M50 84C24 64 12 50 12 34C12 22 21 14 32 14C40 14 46 19 50 25C54 19 60 14 68 14C79 14 88 22 88 34C88 50 76 64 50 84Z' fill='none' stroke='{c}' stroke-width='6' stroke-linejoin='round'/>",
 'endereco': "<path d='M50 88C50 88 20 58 20 38A30 30 0 0 1 80 38C80 58 50 88 50 88Z' fill='none' stroke='{c}' stroke-width='6' stroke-linejoin='round'/><circle cx='50' cy='38' r='10' fill='none' stroke='{c}' stroke-width='6'/>",
}
DEST = [('d-live', 'live', PK, '#fff'), ('d-achados', 'achados', BK, GD), ('d-precos', 'precos', AR, BK),
        ('d-doacoes', 'doacoes', CH, PK), ('d-endereco', 'endereco', BK, CH)]
def dest_html(icon, bg, fg):
    svg = f"<svg viewBox='0 0 100 100' style='width:150px;height:150px'>{ICON[icon].format(c=fg)}</svg>"
    ring = GOLDG
    return (f"<!doctype html><html><head><style>html,body{{margin:0;width:360px;height:360px;background:transparent}}</style></head><body>"
            f"<div style='position:absolute;inset:0;border-radius:50%;background:{ring}'></div>"
            f"<div style='position:absolute;inset:9px;border-radius:50%;background:#fff'></div>"
            f"<div style='position:absolute;inset:20px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center'>{svg}</div>"
            f"</body></html>")

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    pv = mode == 'preview'
    args = []
    for k, (w, h, bg, hole, photo, frame, body) in P.items():
        fn = k + ('-pv' if pv else '-ov') + '.html'
        open(os.path.join(D, fn), 'w').write(doc(w, h, bg, hole, photo, body, pv, frame))
        args.append(f"{fn}:{w}:{h}")
    for k, icon, bg, fg in DEST:
        open(os.path.join(D, k + '.html'), 'w').write(dest_html(icon, bg, fg))
        args.append(f"{k}.html:360:360")
    print(' '.join(args))
