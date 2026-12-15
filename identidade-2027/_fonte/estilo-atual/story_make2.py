"""Monta a arte da live em formato story (1080x1920), ocupando a tela inteira.
Uso: python3 story_make.py pasta_assets saida.jpg
Textos por ambiente: TITULO, ESQUERDA (linhas |), DATA, HORA, DESTAQUE (linhas |), OBJETO (png), OBJ_W
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

A, OUT = sys.argv[1], sys.argv[2]
TITULO = os.environ.get('TITULO', 'PREÇOS MISTOS')
ESQ = os.environ.get('ESQUERDA', 'Vestidos,|bermudas, saias,|blazers e muito|mais!').split('|')
DATA = os.environ.get('DATA', '14/12')
HORA = os.environ.get('HORA', '19h30')
DEST = os.environ.get('DESTAQUE', 'COM|SORTEIO|DE BRINDE!').split('|')
OBJ = os.environ.get('OBJETO', os.path.join(A, 'megafone.png'))
OBJ_W = int(os.environ.get('OBJ_W', 533))
OBJ_X = int(os.environ.get('OBJ_X', 80))
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INTER_XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
LIB_B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
LIB_R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'

SW, SH = 1080, 1920
EDGE, SIDE = 178, 150
S = SIDE / EDGE                                  # ~0.84, scale for elements taken from the model

bg = Image.open(os.path.join(A, 'bg_clean.png')).convert('RGB')
story = Image.new('RGBA', (SW, SH))
story.paste(bg.crop((0, 0, EDGE, bg.height)).resize((SIDE, SH), Image.LANCZOS), (0, 0))
story.paste(bg.crop((EDGE, 0, bg.width, bg.height)).resize((SW - SIDE, SH), Image.LANCZOS), (SIDE, 0))

# vertical @santoachadobzn, tiled along the whole sidebar
st = Image.open(os.path.join(A, 'sidetext.png'))
st = st.resize((round(st.width * S), round(st.height * S)), Image.LANCZOS)
y = -int(st.height * 0.35)
while y < SH:
    story.alpha_composite(st, (round(40 * S), y)) if y >= 0 else story.alpha_composite(st.crop((0, -y, st.width, st.height)), (round(40 * S), 0))
    y += st.height


def scaled(name, s):
    im = Image.open(os.path.join(A, name)).convert('RGBA')
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


# logo tab, extended upwards so the logo sits below Instagram's top bar
tab = scaled('tab.png', S)
EXT = 110
tabx = Image.new('RGBA', (tab.width, tab.height + EXT))
top_row = tab.crop((0, 40, tab.width, 41)).resize((tab.width, EXT))
tab.paste(tab.crop((0, 40, tab.width, 41)).resize((tab.width, 40)), (0, 0))
tabx.paste(top_row, (0, 0)); tabx.paste(tab, (0, EXT))
import numpy as np
ta = np.asarray(tabx).copy()
white = np.median(ta[EXT + 60:EXT + 120, tab.width // 2:, :3].reshape(-1, 3), axis=0)
zone = ta[:EXT + 40]
zone[..., :3] = np.where(zone[..., 3:4] > 0, white, zone[..., :3])
tabx = Image.fromarray(ta, 'RGBA')
story.alpha_composite(tabx, (SW - tab.width, 0))

story.alpha_composite(scaled('header.png', S), (196, 282))
HEADER = os.environ.get('HEADER')
if not HEADER:
    story.alpha_composite(scaled('liveshop.png', 0.88), (162, 468))


def layer_text(img, items, shadow_off, shadow_blur, shadow_alpha, stroke=0, xscale=1.0):
    k = 1 / xscale
    big = (int(img.size[0] * k) + 10, img.size[1])
    sh = Image.new('L', big, 0); ds = ImageDraw.Draw(sh)
    tx = Image.new('RGBA', big, (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    for (x, y), txt, font, color, spacing in items:
        x = x * k
        for ch in txt:
            ds.text((x + shadow_off[0] * k, y + shadow_off[1]), ch, font=font, fill=255, stroke_width=stroke)
            dt.text((x, y), ch, font=font, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += font.getlength(ch) + spacing
    if xscale != 1.0:
        sh = sh.resize((int(big[0] * xscale), big[1]), Image.LANCZOS)
        tx = tx.resize((int(big[0] * xscale), big[1]), Image.LANCZOS)
    sh = sh.crop((0, 0) + img.size); tx = tx.crop((0, 0) + img.size)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow_blur)).point(lambda v: int(v * shadow_alpha))
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    return Image.alpha_composite(Image.alpha_composite(img, shadow), tx)


def tw(t, f, sp=0):
    return sum(f.getlength(c) for c in t) + sp * (len(t) - 1)


# object (megaphone / tree / gift) at the bottom left
obj = Image.open(OBJ).convert('RGBA')
oh = round(obj.height * OBJ_W / obj.width)
obj = obj.resize((OBJ_W, oh), Image.LANCZOS)
story.alpha_composite(obj, (OBJ_X, SH - oh - int(os.environ.get('OBJ_BOTTOM', 0))))

OBJ2 = os.environ.get('OBJETO2')
if OBJ2:
    o2 = Image.open(OBJ2).convert('RGBA'); w2 = int(os.environ.get('OBJ2_W', 380))
    o2 = o2.resize((w2, round(o2.height * w2 / o2.width)), Image.LANCZOS)
    story.alpha_composite(o2, (int(os.environ.get('OBJ2_X', 640)), SH - o2.height - int(os.environ.get('OBJ2_BOTTOM', 30))))

# title
if not TITULO:
    pass
ts = 100
while TITULO and tw(TITULO, ImageFont.truetype(INTER_B, ts)) > 870: ts -= 1
ft = ImageFont.truetype(INTER_B, ts); cp = ft.getbbox('P')
if TITULO:
    story = layer_text(story, [((192 - ft.getbbox(TITULO[0])[0], 650 - cp[1]), TITULO, ft, (255, 255, 255, 255), 0)], (2, 3), 3, 0.35)

# left block
ls_ = 52
while max(tw(L, ImageFont.truetype(LIB_B, ls_)) for L in ESQ) > 425: ls_ -= 1
fl = ImageFont.truetype(LIB_B, ls_); c0 = fl.getbbox('C')[1]
story = layer_text(story, [((188, 830 + i * 74 - c0), L, fl, (255, 255, 255, 255), 0) for i, L in enumerate(ESQ)], (2, 3), 2.5, 0.35)

# date + time
RX = 632
fd = ImageFont.truetype(INTER_XB, 140); b0 = fd.getbbox('0')
hs = 140
while tw(HORA, ImageFont.truetype(INTER_XB, hs), 3) > 420: hs -= 2
fh_ = ImageFont.truetype(INTER_XB, hs); bh = fh_.getbbox('0')
hy = 1004 + (b0[3] - b0[1] - (bh[3] - bh[1])) // 2
story = layer_text(story, [((RX - fd.getbbox(DATA[0])[0], 812 - b0[1]), DATA, fd, (0, 0, 0, 255), 3),
                           ((RX - fh_.getbbox(HORA[0])[0], hy - bh[1]), HORA, fh_, (0, 0, 0, 255), 3)], (4, 5), 3.5, 0.45)
if HEADER:
    hz = 132
    while tw(HEADER, ImageFont.truetype(INTER_XB, hz), 2) > 870: hz -= 2
    fz = ImageFont.truetype(INTER_XB, hz); bz = fz.getbbox('H')
    HL = HEADER.split('|')
    if len(HL) > 1:
        hz = 150
        while max(tw(L, ImageFont.truetype(INTER_XB, hz), 2) for L in HL) > 870: hz -= 2
        fz = ImageFont.truetype(INTER_XB, hz); bz = fz.getbbox('H')
    story = layer_text(story, [((176 - fz.getbbox(L[0])[0], 478 + i * int(hz * 1.0) + (96 - (bz[3] - bz[1])) // 2 - bz[1]), L, fz, (0, 0, 0, 255), 2) for i, L in enumerate(HL)], (3, 4), 3, 0.3)

# outlined highlight
fh = ImageFont.truetype(LIB_R, int(os.environ.get('DEST_SIZE', 98))); ce = fh.getbbox('E')[1]
story = layer_text(story, [((RX, 1196 + i * 112 - ce), L, fh, (255, 255, 255, 255), 0) for i, L in enumerate(DEST)], (3, 4), 2.5, 0.5, stroke=6, xscale=0.76)

story.convert('RGB').save(OUT, quality=95)
print('ok', OUT, 'title size', ts, 'dest widths', [round(tw(L, fh) * 0.76) for L in DEST], 'left', [round(tw(L, fl)) for L in ESQ])
