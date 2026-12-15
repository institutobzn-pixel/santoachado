"""Card da live (modelo 'Peças Premium') com textos trocados.
Uso: python3 card3.py modelo.jpg saida.jpg
Textos por variáveis de ambiente: TITULO, ESQUERDA (linhas com |), DATA, HORA (mantida), DESTAQUE (linhas com |)
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, OUT = sys.argv[1], sys.argv[2]
TITULO = os.environ.get('TITULO', 'ÚLTIMA LIVE DO ANO')
ESQ = os.environ.get('ESQUERDA', 'Live com sorteio|pra fechar o ano|com chave de ouro!').split('|')
DATA = os.environ.get('DATA', '21/12')
DEST = os.environ.get('DESTAQUE', 'PEÇAS|DE R$5|A R$10').split('|')
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INTER_XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
LIB_B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
LIB_R = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'

im = Image.open(SRC).convert('RGB')
a = np.asarray(im).astype(np.float64)
H, W = a.shape[:2]
orig = a.copy()
rng = np.random.default_rng(1412)


def blur1(z, sig):
    r = int(3 * sig) + 1; k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * sig * sig)); k /= k.sum()
    zp = np.pad(z, r, mode='edge')
    zp = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 0, zp)
    return np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 1, zp)


def blur3(arr, s):
    return np.stack([blur1(arr[..., c], s) for c in range(3)], 2)


def dilate(m, r):
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1))) > 0


def rect(x0, y0, x1, y1):
    m = np.zeros((H, W), bool); m[y0:y1, x0:x1] = True; return m


# areas to erase (old texts)
R_TIT = rect(212, 538, 1185, 664)
R_LEFT = rect(206, 752, 724, 966) | rect(206, 966, 372, 1042)
R_DATE = rect(752, 700, 1250, 898)
R_HORA = rect(752, 948, 1075, 1088)
HORA = os.environ.get('HORA', '19h30')
R_DEST = rect(748, 1122, 1168, 1486)
R_MEGA = rect(181, 975, 742, 1405) | rect(222, 1300, 460, H)
R_SIDE = rect(127, 1168, 179, 1368)
HEADER = os.environ.get('HEADER')
R_HDR = rect(195, 366, 1196, 502) if HEADER else np.zeros((H, W), bool)
ERASE = R_HDR | R_TIT | R_LEFT | R_DATE | R_HORA | R_DEST | R_MEGA | R_SIDE
VALID = ~dilate(ERASE, 3)
num = blur3(a * VALID[..., None], 6); den = blur1(VALID.astype(float), 6)
smooth = np.where(den[..., None] > 0.05, num / np.maximum(den, 1e-9)[..., None], a)
noise = (a - smooth).mean(2)


def harmonic(img, unknown, valid, iters=300):
    h, w = unknown.shape
    if min(h, w) <= 12:
        u = img.copy(); k = valid & ~unknown
        u[unknown] = img[k].mean(0) if k.any() else 128
    else:
        h2, w2 = h // 2 * 2, w // 2 * 2
        down = lambda m, f: f(m[:h2:2, :w2:2], m[1:h2:2, :w2:2], m[:h2:2, 1:w2:2], m[1:h2:2, 1:w2:2])
        kv = (valid & ~unknown).astype(float)
        n_ = down(img * kv[..., None], lambda p, q, r, s: p + q + r + s)
        d_ = down(kv, lambda p, q, r, s: p + q + r + s)
        sol = harmonic(n_ / np.maximum(d_, 1e-9)[..., None], d_ < 0.5, down(valid | unknown, lambda p, q, r, s: p | q | r | s), iters)
        up = np.repeat(np.repeat(sol, 2, 0), 2, 1)
        upf = np.zeros_like(img); upf[:h2, :w2] = up; upf[h2:, :w2] = up[-1:, :]; upf[:, w2:] = upf[:, w2 - 1:w2]
        u = img.copy(); u[unknown] = upf[unknown]
    wp = np.pad((valid | unknown).astype(float), 1, mode='edge')
    wn = [wp[:-2, 1:-1], wp[2:, 1:-1], wp[1:-1, :-2], wp[1:-1, 2:]]
    ws = np.maximum(sum(wn), 1e-9)
    for _ in range(iters):
        up_ = np.pad(u, ((1, 1), (1, 1), (0, 0)), mode='edge')
        nb = [up_[:-2, 1:-1], up_[2:, 1:-1], up_[1:-1, :-2], up_[1:-1, 2:]]
        u[unknown] = (sum(n * w_[..., None] for n, w_ in zip(nb, wn)) / ws[..., None])[unknown]
    return u


def mad(v):
    return 1.4826 * np.median(np.abs(v - np.median(v))) if v.size > 20 else 0.0


grain = np.zeros((H, W))
mn_, mx_ = orig.min(2), orig.max(2)
MEGA = dilate((mn_ > 200) | ((orig[..., 0] > 160) & (orig[..., 1] < 100) & (orig[..., 2] < 100)) | (mx_ < 60), 8)
filled = np.zeros((H, W), bool)
XX = np.arange(W)[None, :] * np.ones((H, 1))
for M in ((R_HDR,) if HEADER else ()) + (R_TIT, R_LEFT | R_MEGA, R_DATE, R_HORA, R_DEST, R_SIDE):
    U = dilate(M, 4)
    if M is R_SIDE:
        U &= XX <= 176
    elif M is R_HDR:
        U &= XX >= 191
    else:
        U &= XX >= 182
    ys, xs = np.where(U)
    x0, x1, y0, y1 = max(xs.min() - 12, 0), min(xs.max() + 13, W), max(ys.min() - 12, 0), min(ys.max() + 13, H)
    sub = smooth[y0:y1, x0:x1].copy()
    dom = (XX <= 176) if M is R_SIDE else (XX >= (191 if M is R_HDR else 182))
    if M is R_SIDE:
        dom = dom & ~((orig.min(2) > 200))      # keep the white sidebar text out of the boundary
    sol = harmonic(sub, U[y0:y1, x0:x1], (dom | U)[y0:y1, x0:x1])
    a[y0:y1, x0:x1][U[y0:y1, x0:x1]] = sol[U[y0:y1, x0:x1]]
    filled |= U
    # grain varies with height: per row, from clean pixels beside the region
    ring = dilate(U, 40) & ~dilate(U, 8) & ~dilate(ERASE, 12) & ~MEGA
    for y in range(ys.min(), ys.max() + 1):
        blk = ring[max(0, y - 25):y + 26]
        v = noise[max(0, y - 25):y + 26][blk]
        g = min(mad(v), 1.0)   # this template is almost grain-free
        row = U[y]
        grain[y, row] = g

# sidebar/card edge (x 177-181) where the megaphone crossed it: blend the two filled sides
rows = np.where(dilate(R_SIDE | R_MEGA, 6)[:, 177:182].any(1))[0]
for y in rows:
    l, r = a[y, 176].copy(), a[y, 182].copy()
    for i, x in enumerate(range(177, 182)):
        f = (i + 1) / 6
        a[y, x] = l * (1 - f) + r * f

def gblur2d(z, sig):
    return blur1(z, sig)
gn = gblur2d(rng.standard_normal((H, W)), 1.2); gn /= gn.std()
a = a + (gn * grain * filled)[..., None]
base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
GIFT = os.environ.get('GIFT')
if GIFT:
    g_ = Image.open(GIFT).convert('RGBA')
    gw = int(os.environ.get('GIFT_W', 520)); gh = int(g_.size[1] * gw / g_.size[0])
    g_ = g_.resize((gw, gh), Image.LANCZOS)
    gx = int(os.environ.get('GIFT_X', 196)); gy = H - gh - int(os.environ.get('GIFT_BOTTOM', 6))
    base.alpha_composite(g_, (gx, gy))


def layer_text(img, items, shadow_off, shadow_blur, shadow_alpha, stroke=0, xscale=1.0):
    """items: ((x, y), text, font, color, spacing). xscale<1 condenses the text horizontally around x."""
    S = 1 / xscale
    big = (int(img.size[0] * S) + 10, img.size[1])
    sh = Image.new('L', big, 0); ds = ImageDraw.Draw(sh)
    tx = Image.new('RGBA', big, (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    for (x, y), txt, font, color, spacing in items:
        x = x * S
        for ch in txt:
            ds.text((x + shadow_off[0] * S, y + shadow_off[1]), ch, font=font, fill=255, stroke_width=stroke)
            dt.text((x, y), ch, font=font, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += font.getlength(ch) + spacing
    if xscale != 1.0:
        sh = sh.resize((int(big[0] * xscale), big[1]), Image.LANCZOS).crop((0, 0) + img.size)
        tx = tx.resize((int(big[0] * xscale), big[1]), Image.LANCZOS).crop((0, 0) + img.size)
    else:
        sh = sh.crop((0, 0) + img.size); tx = tx.crop((0, 0) + img.size)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow_blur)).point(lambda v: int(v * shadow_alpha))
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    return Image.alpha_composite(Image.alpha_composite(img, shadow), tx)


def tw(t, f, sp=0):
    return sum(f.getlength(c) for c in t) + sp * (len(t) - 1)


# title (same size/position as "PEÇAS PREMIUM")
ts = 112
while tw(TITULO, ImageFont.truetype(INTER_B, ts)) > 1010: ts -= 1
ft = ImageFont.truetype(INTER_B, ts)
cap = ft.getbbox('P')
base = layer_text(base, [((226 - ft.getbbox(TITULO[0])[0], 550 + (86 - (cap[3] - cap[1])) // 2 - cap[1]), TITULO, ft, (255, 255, 255, 255), 0)], (2, 3), 3, 0.35)

# left block (4 lines, same style as the model)
fl = ImageFont.truetype(LIB_B, 54)
c0 = fl.getbbox('C')[1]
tops = [766, 844, 921, 998][:len(ESQ)]
base = layer_text(base, [((218, t - c0), L, fl, (255, 255, 255, 255), 0) for t, L in zip(tops, ESQ)], (2, 3), 2.5, 0.35)

# date (keeps the model's "20h" below)
fd = ImageFont.truetype(INTER_XB, 156)
b0 = fd.getbbox('0')
hs = 156
while tw(HORA, ImageFont.truetype(INTER_XB, hs), 3) > 470: hs -= 2
fh_ = ImageFont.truetype(INTER_XB, hs); bh = fh_.getbbox('0')
hy = 962 + (b0[3] - b0[1] - (bh[3] - bh[1])) // 2
base = layer_text(base, [((766 - fd.getbbox(DATA[0])[0], 742 - b0[1]), DATA, fd, (0, 0, 0, 255), 3),
                         ((766 - fh_.getbbox(HORA[0])[0], hy - bh[1]), HORA, fh_, (0, 0, 0, 255), 3)], (4, 5), 3.5, 0.45)
if HEADER:
    hz = 150
    while tw(HEADER, ImageFont.truetype(INTER_XB, hz), 2) > 990: hz -= 2
    fz = ImageFont.truetype(INTER_XB, hz); bz = fz.getbbox('H')
    base = layer_text(base, [((200 - fz.getbbox(HEADER[0])[0], 380 + (106 - (bz[3] - bz[1])) // 2 - bz[1]), HEADER, fz, (0, 0, 0, 255), 2)], (3, 4), 3, 0.3)

# highlight block in the outlined style (condensed like the model)
fh = ImageFont.truetype(LIB_R, 110)
ce = fh.getbbox('E')[1]
XS = float(os.environ.get('CONDENSA', 0.76))
htops = [1146, 1266, 1390]
fh = ImageFont.truetype(LIB_R, int(os.environ.get('DEST_SIZE', 110))); ce = fh.getbbox('E')[1]
base = layer_text(base, [((766, t - ce), L, fh, (255, 255, 255, 255), 0) for t, L in zip(htops, DEST)], (3, 4), 2.5, 0.5, stroke=6, xscale=XS)

out = base.convert('RGB').crop((0, 4, W, H))
out.save(OUT, quality=95)
print('ok', out.size, 'widths', [round(tw(L, fh) * XS) for L in DEST], [round(tw(L, fl)) for L in ESQ], round(tw(TITULO, ft)))
