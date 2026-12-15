import math, os
D = os.path.dirname(os.path.abspath(__file__))

def burst(color='#FFE14A', n=18, r1=50, r2=41, stroke='#141011'):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append(f"{50 + r * math.cos(a):.2f},{50 + r * math.sin(a):.2f}")
    return f"<svg viewBox='-2 -2 104 104'><polygon points='{' '.join(pts)}' fill='{color}' stroke='{stroke}' stroke-width='2.2' stroke-linejoin='round'/></svg>"

def spark(x, y, s, c='#fff', rot=0):
    return (f"<svg class='sp' style='left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg)' viewBox='0 0 100 100'>"
            f"<path d='M50 0 C54 36 64 46 100 50 C64 54 54 64 50 100 C46 64 36 54 0 50 C36 46 46 36 50 0Z' fill='{c}'/></svg>")

def lines(x, y, rot=0, c='#141011', s=1):
    return (f"<svg class='sp' style='left:{x}px;top:{y}px;width:{130*s}px;height:{170*s}px;transform:rotate({rot}deg)' viewBox='0 0 130 170'>"
            f"<g stroke='{c}' stroke-width='14' stroke-linecap='round'><line x1='10' y1='40' x2='70' y2='8'/>"
            f"<line x1='20' y1='88' x2='118' y2='82'/><line x1='10' y1='136' x2='70' y2='162'/></g></svg>")

def base(w, h, body, head=True, tab=True):
    strip = "<div class='strip'><span>@santoachadobzn&nbsp;&nbsp;&nbsp;@santoachadobzn&nbsp;&nbsp;&nbsp;@santoachadobzn&nbsp;&nbsp;&nbsp;@santoachadobzn</span></div>"
    t = "<div class='tab'><img src='logo.png'></div>" if tab else ""
    hd = "<div class='head'>Brechó Beneficente<br>Santo Achado</div>" if head else ""
    return (f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='vib.css'>"
            f"<style>body{{width:{w}px;height:{h}px}}</style></head><body>{strip}{t}{hd}{body}</body></html>")

def ls(top, size=150, dot=96):
    return (f"<div class='ls' style='top:{top}px'><i style='width:{dot}px;height:{dot}px'></i>"
            f"<b style='font-size:{size}px'>LIVE SHOP</b></div>")

P = {}

# ---------- 1. card da live 14/12 ----------
P['v-live14'] = (1080, 1350, base(1080, 1350, ls(300) + """
<div class='abs k' style='left:168px;top:470px;font-size:108px'>PREÇOS MISTOS</div>
<div class='abs wh' style='left:172px;top:630px;width:350px;font-size:42px;line-height:1.22'>Vestidos, bermudas, saias, blazers e muito mais!</div>
<div class='abs blk' style='right:46px;top:605px;font-size:190px;text-align:right'>14/12</div>
<div class='abs blk' style='right:42px;top:790px;font-size:180px;text-align:right'>19h30</div>
<div class='abs' style='right:52px;top:975px'><span class='pill r' style='font-size:38px;padding:12px 28px'><span class='dot'></span>SEGUNDA · AO VIVO</span></div>
<img class='abs' src='megafone.png' style='left:96px;top:930px;width:470px;transform:rotate(-6deg);z-index:2'>

<div class='abs out' style='right:48px;top:1085px;font-size:80px;text-align:right;transform:rotate(-3deg)'>Com sorteio<br>de brinde!</div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(130, 300, 30) + spark(990, 600, 46) + spark(560, 1270, 40)))

# ---------- 2. Natal 21/12 ----------
P['v-live21'] = (1080, 1350, base(1080, 1350, ls(300) + """
<div class='abs k' style='left:168px;top:470px;font-size:78px'>ESPECIAL DE NATAL</div>
<div class='abs wh' style='left:172px;top:630px;width:350px;font-size:42px;line-height:1.22'>Achados lindos pra presentear e brilhar no Natal!</div>
<div class='abs blk' style='right:46px;top:605px;font-size:190px;text-align:right'>21/12</div>
<div class='abs blk' style='right:42px;top:790px;font-size:180px;text-align:right'>19h30</div>
<div class='abs' style='right:52px;top:975px'><span class='pill r' style='font-size:38px;padding:12px 28px'><span class='dot'></span>SEGUNDA · AO VIVO</span></div>
<img class='abs' src='tree.png' style='left:150px;top:900px;width:400px;z-index:2'>
<div class='abs out' style='right:48px;top:1085px;font-size:80px;text-align:right;transform:rotate(-3deg)'>Peças de<br>R$5 a R$10!</div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(150, 900, 50, '#FFE14A') + spark(540, 960, 40, '#FFE14A') + spark(560, 1250, 30) + spark(990, 600, 46)))

# ---------- 3. Última live 28/12 ----------
P['v-live28'] = (1080, 1350, base(1080, 1350, ls(300) + """
<div class='abs k' style='left:168px;top:470px;font-size:74px'>ÚLTIMA LIVE DO ANO</div>
<div class='abs wh' style='left:172px;top:630px;width:350px;font-size:42px;line-height:1.22'>Live com sorteio pra fechar o ano com chave de ouro!</div>
<div class='abs blk' style='right:46px;top:605px;font-size:190px;text-align:right'>28/12</div>
<div class='abs blk' style='right:42px;top:790px;font-size:180px;text-align:right'>19h30</div>
<div class='abs' style='right:52px;top:975px'><span class='pill r' style='font-size:38px;padding:12px 28px'><span class='dot'></span>SEGUNDA · AO VIVO</span></div>
<img class='abs' src='gift.png' style='left:150px;top:960px;width:380px;z-index:2;transform:rotate(-5deg)'>
<div class='abs out' style='right:48px;top:1085px;font-size:80px;text-align:right;transform:rotate(-3deg)'>Peças de<br>R$5 a R$10!</div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(150, 930, 50, '#FFE14A') + spark(520, 900, 44, '#FFE14A') + spark(990, 600, 46) + spark(600, 1260, 34)))

# ---------- modelos de post ----------
P['v-t-live'] = (1080, 1350, base(1080, 1350, ls(300) + """
<div class='abs k' style='left:168px;top:470px;font-size:104px'>HOJE TEM LIVE!</div>
<div class='ring' style='left:165px;top:650px;width:340px;height:340px'><div><img src='host.jpg' style='object-position:50% 18%'></div><div class='livetag'>AO VIVO</div></div>
<div class='abs' style='right:52px;top:650px;text-align:right'><span class='pill k2' style='font-size:44px;padding:12px 30px'>TODA SEGUNDA</span></div>
<div class='abs blk' style='right:40px;top:745px;font-size:180px;text-align:right'>19h30</div>
<div class='abs wh' style='right:52px;top:950px;width:420px;text-align:right;font-size:44px;line-height:1.2'>Ative o lembrete e<br>garanta seu achado</div>
<div class='abs out' style='left:170px;top:1120px;font-size:96px;transform:rotate(-3deg)'>Com sorteio de brinde!</div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(560, 640, 50, '#FFE14A') + spark(150, 1010, 36)))

P['v-t-achado'] = (1080, 1350, base(1080, 1350, """
<div class='abs blk' style='left:168px;top:300px;font-size:150px;letter-spacing:-5px'>ACHADO</div>
<div class='abs k' style='left:170px;top:445px;font-size:100px'>DA SEMANA</div>
<div class='photo' style='left:190px;top:610px;width:440px;height:600px;transform:rotate(-5deg)'><img src='sueter.jpg' style='object-position:50% 20%'><div class='cap'>peça única ♡</div></div>
<div class='star' style='left:600px;top:560px;width:380px;height:380px;transform:rotate(10deg)'>""" + burst() + """<div style='font-size:66px'>SÓ<br><span style='font-size:130px;letter-spacing:-6px'>R$10</span></div></div>
<div class='abs wh' style='left:700px;top:960px;width:340px;font-size:42px;line-height:1.22'>Suéter de tricô<br>tam. M</div>
<div class='abs out' style='left:690px;top:1110px;font-size:76px;transform:rotate(-4deg)'>Corre que<br>é única!</div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(140, 620, 40) + spark(620, 1240, 46, '#FFE14A')))

P['v-t-novidade'] = (1080, 1350, base(1080, 1350, """
<div class='abs blk' style='left:168px;top:300px;font-size:160px;letter-spacing:-5px'>CHEGOU</div>
<div class='abs k' style='left:170px;top:455px;font-size:118px'>NOVIDADE!</div>
<div class='photo' style='left:170px;top:640px;width:330px;height:430px;transform:rotate(-6deg)'><img src='look.jpg'></div>
<div class='photo' style='left:420px;top:690px;width:330px;height:430px;transform:rotate(3deg);z-index:4'><img src='neon.jpg'></div>
<div class='photo' style='left:680px;top:620px;width:330px;height:430px;transform:rotate(7deg)'><img src='verde.jpg'></div>
<div class='abs' style='left:170px;top:1180px;z-index:5'><span class='pill k2' style='font-size:46px;padding:16px 36px'><span class='dot' style='background:var(--red)'></span>VEM VER NA LIVE DE SEGUNDA</span></div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(620, 470, 50, '#FFE14A') + spark(980, 1080, 44)))

P['v-t-promo'] = (1080, 1350, base(1080, 1350, """
<div class='abs' style='left:170px;top:300px'><span class='pill r' style='font-size:52px;padding:14px 38px'><span class='dot'></span>SÓ HOJE</span></div>
<div class='abs k' style='left:168px;top:420px;font-size:150px'>TUDO POR</div>
<div class='star' style='left:300px;top:540px;width:700px;height:700px;transform:rotate(-6deg)'>""" + burst('#FFE14A', 22, 50, 43) + """<div style='font-size:290px;letter-spacing:-16px'>R$5</div></div>
<img class='abs' src='megafone.png' style='left:70px;top:860px;width:400px;transform:rotate(-8deg);z-index:6'>
<div class='abs wh' style='left:170px;top:600px;width:240px;font-size:38px;line-height:1.2'>saias, blusas, calças e vestidos</div>
<div class='abs' style='right:50px;top:1240px;z-index:7'><span class='pill k2' style='font-size:40px;padding:14px 32px'>LOJA · TERÇA · 15h ÀS 19h30</span></div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(160, 520, 40)))

P['v-t-versiculo'] = (1080, 1350, base(1080, 1350, """
<div class='abs' style='left:170px;top:300px'><span class='pill k2' style='font-size:40px;padding:14px 34px'>PALAVRA DA SEMANA</span></div>
<div class='abs' style='left:150px;top:380px;font-family:AN;font-size:380px;color:#fff;opacity:.35;line-height:1'>“</div>
<div class='abs k' style='left:170px;top:560px;width:860px;font-size:96px;line-height:1.02'>Reveste-se de força e dignidade; sorri diante do futuro.</div>
<div class='abs' style='left:170px;top:1010px'><span class='pill y' style='font-size:44px;padding:14px 34px'>PROVÉRBIOS 31:25</span></div>
<div class='abs' style='left:170px;top:1160px;font-family:DA;font-size:64px;color:#fff;text-shadow:0 4px 12px rgba(60,0,30,.35)'>Aqui tem Deus em cada detalhe</div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(960, 1000, 54, '#FFE14A') + spark(880, 1080, 30)))

P['v-t-bastidores'] = (1080, 1350, base(1080, 1350, """
<div class='abs k' style='left:170px;top:300px;font-size:88px'>POR TRÁS DO</div>
<div class='abs blk' style='left:166px;top:390px;font-size:180px;letter-spacing:-7px'>BRECHÓ</div>
<div class='photo' style='left:180px;top:620px;width:540px;height:500px;transform:rotate(-4deg)'><img src='neon.jpg' style='object-position:50% 30%'><div class='cap'>nossa loja ♡</div></div>
<div class='abs out' style='left:640px;top:650px;font-size:96px;transform:rotate(6deg);z-index:5;text-align:center'>Chegou<br>doação!</div>
<div class='abs wh' style='left:750px;top:920px;width:300px;font-size:36px;line-height:1.22'>Obrigada a cada pessoa que doa e faz o Santo Achado acontecer ♡</div>
<div class='abs' style='left:170px;top:1230px;z-index:5'><span class='pill w' style='font-size:38px;padding:14px 32px'>CADA PEÇA AJUDA QUEM PRECISA</span></div>
""" + spark(940, 340, 60) + spark(1010, 420, 34) + spark(150, 620, 44, '#FFE14A') + spark(1000, 1180, 40)))

# ---------- story e reels (1080x1920) ----------
P['v-story-live'] = (1080, 1920, base(1080, 1920, ls(360, 150) + """
<div class='abs k' style='left:168px;top:540px;font-size:150px'>HOJE TEM</div>
<div class='abs blk' style='left:160px;top:690px;font-size:300px;letter-spacing:-12px'>LIVE!</div>
<div class='ring' style='left:165px;top:1050px;width:360px;height:360px'><div><img src='host.jpg' style='object-position:50% 18%'></div><div class='livetag'>AO VIVO</div></div>
<div class='abs blk' style='right:40px;top:1080px;font-size:170px;text-align:right'>19h30</div>
<div class='abs wh' style='right:50px;top:1270px;width:400px;text-align:right;font-size:44px;line-height:1.2'>peças de<br>R$5 a R$10</div>
<div class='abs out' style='left:170px;top:1530px;font-size:96px;transform:rotate(-3deg)'>Com sorteio de brinde!</div>
<div class='abs' style='left:250px;top:1720px;width:700px;height:120px;border:5px dashed rgba(255,255,255,.85);border-radius:30px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px;letter-spacing:3px'>FIGURINHA DE LEMBRETE AQUI</div>
""" + spark(940, 400, 60) + spark(1010, 480, 34) + spark(620, 1060, 50, '#FFE14A') + spark(990, 960, 40)))

def reel(photo, pos, txt, extra=''):
    return base(1080, 1920, f"""
<div class='photo' style='left:200px;top:380px;width:780px;height:860px;transform:rotate(-3deg);padding:22px'><img src='{photo}' style='object-position:{pos}'></div>
<div class='abs' style='left:150px;top:1250px;width:900px;font-size:84px;letter-spacing:-2px;z-index:6;transform:rotate(-2deg)'>{txt}</div>
{extra}<div class='abs' style='left:170px;top:1730px;z-index:6'><span class='pill r' style='font-size:40px;padding:14px 34px'><span class='dot'></span>ASSISTA ATÉ O FINAL</span></div>""" + spark(150, 360, 60) + spark(980, 1240, 50, '#FFE14A') + spark(1000, 380, 34), head=False)

P['v-reel-look'] = (1080, 1920, reel('look.jpg', '50% 30%', "<span class='tagk'>LOOK COMPLETO</span><br><span class='tagy'>ATÉ R$20</span>",
    "<div class='abs wh' style='left:170px;top:1560px;font-size:46px;width:820px'>montado só com peças do brechó</div>"))
P['v-reel-pov'] = (1080, 1920, reel('verde.jpg', '50% 30%', "<span class='tagw'>POV:</span><br><span class='tagk'>ACHEI UMA CAMISA</span><br><span class='tagk'>DE SEDA POR</span> <span class='tagy'>R$10</span>"))
P['v-reel-cinco'] = (1080, 1920, reel('zebra.jpg', '50% 25%', "<span class='tagy'>5 PEÇAS</span><br><span class='tagk'>DA LIVE DE AMANHÃ</span>",
    "<div class='star' style='left:760px;top:280px;width:280px;height:280px;transform:rotate(10deg)'>" + burst() + "<div style='font-size:50px'>LIVE<br>19h30</div></div>"))
P['v-reel-volunt'] = (1080, 1920, reel('neon.jpg', '50% 30%', "<span class='tagk'>UM DIA DE</span><br><span class='tagy'>VOLUNTÁRIA</span>",
    "<div class='abs wh' style='left:170px;top:1560px;font-size:46px;width:820px'>quem faz o Santo Achado acontecer ♡</div>"))

if __name__ == '__main__':
    import sys
    args = []
    for k, (w, h, html) in P.items():
        open(os.path.join(D, k + '.html'), 'w').write(html)
        args.append(f"{k}.html:{w}:{h}")
    print(' '.join(args))
