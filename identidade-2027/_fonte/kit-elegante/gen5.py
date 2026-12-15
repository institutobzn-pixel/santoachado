# Cards das lives/avisos de dezembro (modelo "card da live"), feed 1080x1350 e story 1080x1920
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
from gen import sp, live_pill, label_pill, row, center, foot, heart

def bg_html(photos, w, ph_h=1350, pos=None):
    pos = pos or ['50% 50%'] * len(photos)
    n = len(photos); cw = w / n
    out = ''
    for i, p in enumerate(photos):
        out += (f"<img class='abs' src='img/{p}' style='left:{i*cw}px;top:0;width:{cw}px;height:{ph_h}px;object-fit:cover;object-position:{pos[i]}'>")
    if n > 1:
        out += f"<div class='abs' style='left:{cw-4}px;top:0;width:8px;height:{ph_h}px;background:#fff;opacity:.9'></div>"
    return out

def page(w, h, photos, body, fade, pos=None):
    ft, fe = fade
    grad = (f"<div class='abs' style='left:0;right:0;top:{ft}px;height:{fe-ft}px;"
            f"background:linear-gradient(180deg,rgba(232,62,140,0) 0%,rgba(232,62,140,.35) 35%,rgba(232,62,140,.85) 70%,#E83E8C 100%)'></div>"
            f"<div class='panel' style='top:{fe}px'></div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='ele.css'>"
            f"<style>html,body{{width:{w}px;height:{h}px;background:#E83E8C}}</style></head>"
            f"<body>{bg_html(photos, w, ph_h=fe, pos=pos)}{grad}<div class='frame'></div>"
            f"<img class='logo' src='logo.png' style='right:62px;top:62px;width:150px;height:150px'>"
            f"<div class='abs' style='inset:0;z-index:6'>{body}</div></body></html>")

def cpill(top, txt, fs=24, cls='c'):
    return center(top, f"<span class='pill {cls}' style='font-size:{fs}px;padding:16px 34px'>{sp(fs-2)} {txt} {sp(fs-2)}</span>")

CARDS = {}
def card(name, photos, top_pill, blocks, pos=None):
    # blocks: funcao(dy) -> html; dy = deslocamento vertical (0 feed, 580 story)
    CARDS[name] = (photos, top_pill, blocks, pos)

# 1) Sábado 19/12 — último feirão R$3 + festival de bolo
card('dez-19-feirao', ['sh1.jpg', 'ck3.jpg'], label_pill('SÁBADO NA LOJA'), lambda y: (
    center(640 + y, "<div class='sc' style='font-size:72px'>o último do ano</div>") +
    center(712 + y, "<div class='hd' style='font-size:150px'>Feirão R$3</div>") +
    center(880 + y, "<div class='hd' style='font-size:60px'>+ Festival de Bolo de Fatia</div>") +
    center(955 + y, "<div style='font-size:32px;font-weight:700;letter-spacing:1px'>doce e salgado 🍰</div>") +
    row(1030 + y, [('Sábado', '19/12'), ('Das', '14h às 19h')], vsize=80)), pos=['50% 35%', '50% 62%'])

# 2) Segunda 21/12 — última live do ano
card('dez-21-live', ['xm7.jpg'], live_pill(), lambda y: (
    center(690 + y, "<div class='sc' style='font-size:76px'>a última live</div>") +
    center(770 + y, "<div class='hd' style='font-size:170px'>do Ano</div>") +
    row(980 + y, [('Segunda', '21/12'), ('Ao vivo', '19h30')]) +
    cpill(1148 + y, 'peças de R$5 e R$10')), pos=['50% 30%'])

# 3) 22 e 23/12 — últimos dias de atendimento + retirada
card('dez-22-23-retirada', ['xm3.jpg'], label_pill('ÚLTIMOS DIAS DO ANO'), lambda y: (
    center(640 + y, "<div class='sc' style='font-size:72px'>loja aberta · último prazo de</div>") +
    center(712 + y, "<div class='hd' style='font-size:150px'>Retirada</div>") +
    center(880 + y, "<div style='font-size:34px;font-weight:700;line-height:1.35'>das compras da live deste ano!<br>últimos dias de atendimento presencial</div>") +
    row(1000 + y, [('Terça', '22/12'), ('Quarta', '23/12')], vsize=80) +
    cpill(1150 + y, 'aberto das 13h às 19h')), pos=['50% 50%'])

if __name__ == '__main__':
    args = []
    for k, (photos, tp, blocks, pos) in CARDS.items():
        open(os.path.join(D, k + '-feed.html'), 'w').write(page(1080, 1350, photos, tp + blocks(0) + foot(), (540, 760), pos))
        tps = tp.replace('top:78px', 'top:120px')
        open(os.path.join(D, k + '-story.html'), 'w').write(page(1080, 1920, photos, tps + blocks(560) + foot(70), (1020, 1260), pos))
        args += [f"{k}-feed.html:1080:1350", f"{k}-story.html:1080:1920"]
    print(' '.join(args))
