# Ano Novo 2027 — modelo do arco (gen12) com fundo rosa chá e dourado mais forte, um post por foto
import os
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'gen12.py')).read()
rep = [
    ("from gen7 import G, GOLDG, star", "from gen7 import G, GOLDG, star\nGOLDG = 'linear-gradient(135deg,#8A6418 0%,#C9A24A 38%,#9C7623 58%,#D6B45A 80%,#8A6418 100%)'"),
    ("radial-gradient(90% 70% at 70% 45%,#FFF9F2 0%,#F7ECDD 55%,{AR} 100%)", "radial-gradient(90% 70% at 70% 45%,#FDEAF1 0%,#F9D3E1 55%,#F3BCD0 100%)"),
    ("rgba(250,209,226,.75)", "rgba(240,160,192,.55)"), ("rgba(250,209,226,.6)", "rgba(240,160,192,.45)"),
    ("q = dict(tt=262, tf=52, br='<br>', dv=410, vt=444, vf=26, rt=622, rf=20, mt=668, mf=22, ft=860, ff=38, yt=912, yf=132, bt=1078, bf=22)",
     "q = dict(tt=250, tf=51, br='<br>', dv=396, vt=428, vf=28, rt=630, rf=22, mt=680, mf=24, ft=872, ff=40, yt=928, yf=142, bt=1098, bf=24)"),
    ("open(os.path.join(D, 'an7-story.html'), 'w').write(page(1080, 1920))\n", ""),
]
for a, b in rep:
    assert a in src, a[:40]; src = src.replace(a, b)
for name, img, pos in [('taca', 'bg14.webp', '60% 50%'), ('estrelinha', 'bg15.jpg', '52% 50%'), ('brinde', 'bg16.jpg', '50% 50%'), ('casal', 'ny-sp.jpg', '60% 50%')]:
    s = src.replace("img/ny-sp.jpg", f"img/{img}").replace("arch(78, 92, 430, 1176, '60% 50%')", f"arch(78, 92, 430, 1176, '{pos}')").replace("an7-feed.html", f"an12-{name}.html")
    exec(compile(s, 'gen17', 'exec'), {'__file__': os.path.join(D, 'gen17.py'), '__name__': 'x'})
