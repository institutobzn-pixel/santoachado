"""Gera o card da live do Santo Achado a partir do modelo (print do story).

Remove: textos do meio, data, preços, bolinhas de repost do Instagram e as
faixas pretas do print. Escreve: itens, data e a frase grande no lugar dos preços.

Uso: python3 card2.py "14/12 - 20h" saida.jpg
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
MODELO = os.environ.get('MODELO', os.path.join(HERE, '..', '_modelo', 'modelo-live.jpg'))
DATE = sys.argv[1]
OUT = sys.argv[2]
ITEMS = os.environ.get('ITENS', 'Vestidos, bermudas, saias, blazers|e muito mais!').split('|')
BIG = os.environ.get('FRASE', 'LIVE DE|PREÇOS|MISTOS|COM SORTEIO|DE BRINDE!').split('|')
BOLD = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
BLACK = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'

im = Image.open(MODELO).convert('RGB')
a = np.asarray(im).astype(np.float64)
H, W = a.shape[:2]
orig = a.copy()
rng = np.random.default_rng(1412)
filled = np.zeros((H, W), bool)          # pixels reconstructed (get grain later)
grain_std = np.zeros((H, W))


def gblur(arr, r):
    return np.asarray(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float64)


def circle(cx, cy, r):
    yy, xx = np.mgrid[0:H, 0:W]
    return (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r

M_MID = np.zeros((H, W), bool); M_MID[545:916, 205:1215] = True
M_PRICE = np.zeros((H, W), bool); M_PRICE[932:1510, 730:1078] = True
M_AV23 = circle(320, 1441, 71) | circle(366, 1479, 38) | circle(476, 1487, 71) | circle(520.5, 1525.5, 38)
M_AV1 = circle(101, 1486, 71) | circle(147.5, 1525, 38)
ERASE = M_MID | M_PRICE | M_AV23 | M_AV1
def dilate(m, r):
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * r + 1))) > 0
VALID = ~dilate(ERASE, 3)
U_MID, U_PRICE, U_AV23, U_AV1 = (dilate(m, 4) for m in (M_MID, M_PRICE, M_AV23, M_AV1))

def gblur_f(arr, r):
    return np.stack([_blur1(arr[..., c], r) for c in range(arr.shape[2])], axis=2)
def _blur1(z, sig):
    r = int(3 * sig) + 1; k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * sig * sig)); k /= k.sum()
    zp = np.pad(z, r, mode='edge')
    zp = np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 0, zp)
    return np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), 1, zp)
num = gblur_f(a * VALID[..., None], 6)
den = _blur1(VALID.astype(float), 6)
smooth = np.where(den[..., None] > 0.05, num / np.maximum(den, 1e-9)[..., None], a)
noise = (a - smooth).mean(2)


def harmonic(img, unknown, valid, iters=300):
    """Fill `unknown` pixels by harmonic interpolation from `valid` neighbours (masked pyramid + Jacobi)."""
    h, w = unknown.shape
    if min(h, w) <= 12:
        u = img.copy()
        u[unknown] = img[valid & ~unknown].mean(0) if (valid & ~unknown).any() else 128
    else:
        h2, w2 = h // 2 * 2, w // 2 * 2
        def down(m, f):
            return f(m[:h2:2, :w2:2], m[1:h2:2, :w2:2], m[:h2:2, 1:w2:2], m[1:h2:2, 1:w2:2])
        kv = (valid & ~unknown).astype(float)
        num = down(img * kv[..., None], lambda p, q, r, s: p + q + r + s)
        den = down(kv, lambda p, q, r, s: p + q + r + s)
        small = num / np.maximum(den, 1e-9)[..., None]
        uk_s = den < 0.5
        va_s = down(valid | unknown, lambda p, q, r, s: p | q | r | s)
        sol = harmonic(small, uk_s, va_s, iters)
        up = np.repeat(np.repeat(sol, 2, 0), 2, 1)
        u = img.copy()
        upf = np.zeros_like(img); upf[:h2, :w2] = up
        upf[h2:, :w2] = up[-1:, :]; upf[:, w2:] = upf[:, w2 - 1:w2]
        u[unknown] = upf[unknown]
    wgt = (valid | unknown).astype(float)
    pad = lambda z: np.pad(z, ((1, 1), (1, 1)) + ((0, 0),) * (z.ndim - 2), mode='edge')
    wp = pad(wgt)
    wn = [wp[:-2, 1:-1], wp[2:, 1:-1], wp[1:-1, :-2], wp[1:-1, 2:]]
    ws = sum(wn); ws = np.maximum(ws, 1e-9)
    for _ in range(iters):
        up_ = pad(u)
        nb = [up_[:-2, 1:-1], up_[2:, 1:-1], up_[1:-1, :-2], up_[1:-1, 2:]]
        avg = sum(n_ * w_[..., None] for n_, w_ in zip(nb, wn)) / ws[..., None]
        u[unknown] = avg[unknown]
    return u


def local_grain(mask, extra=None):
    """Grain level from a ring of clean original pixels around the mask."""
    r = dilate(mask, 24) & ~dilate(mask, 6) & VALID
    if extra is not None: r &= extra
    v = noise[r]
    return 1.4826 * np.median(np.abs(v - np.median(v)))


def mad(v):
    return 1.4826 * np.median(np.abs(v - np.median(v))) if v.size > 20 else 0.0


def row_grain(y0, y1, strips):
    """Grain std per row, measured in clean strips beside the region (grain varies with height)."""
    out = np.zeros(H)
    for y in range(y0, y1):
        vals = []
        for (sx0, sx1) in strips:
            blk = noise[max(0, y - 20):y + 21, sx0:sx1]; ok = VALID[max(0, y - 20):y + 21, sx0:sx1]
            vals.append(blk[ok])
        out[y] = mad(np.concatenate(vals))
    return out


def local_smooth(box, valid_local, sig=4):
    x0, y0, x1, y1 = box
    v = valid_local
    num = gblur_f(orig[y0:y1, x0:x1] * v[..., None], sig)
    den = _blur1(v.astype(float), sig)
    return np.where(den[..., None] > 1e-3, num / np.maximum(den, 1e-9)[..., None], orig[y0:y1, x0:x1])


def fill_region(box, unknown_local, valid_local=None, grain=None, grain_extra=None):
    x0, y0, x1, y1 = box
    if valid_local is None:
        valid_local = np.ones_like(unknown_local)
        sub = smooth[y0:y1, x0:x1].copy()
    else:
        sub = local_smooth(box, valid_local & ~unknown_local)
    sol = harmonic(sub, unknown_local, valid_local)
    a[y0:y1, x0:x1][unknown_local] = sol[unknown_local]
    full = np.zeros((H, W), bool); full[y0:y1, x0:x1] = unknown_local
    filled[full] = True
    if grain is None:
        grain_std[full] = local_grain(full, grain_extra)
    else:
        grain_std[full] = np.broadcast_to(grain[:, None], (H, W))[full]


# ---------- 1. middle text + date ----------
fill_region((195, 535, 1225, 926), U_MID[535:926, 195:1225], grain=row_grain(545, 916, [(180, 203), (1220, 1252)]))

# ---------- 2. prices ----------
fill_region((720, 922, 1088, 1520), U_PRICE[922:1520, 720:1088], grain=row_grain(932, 1510, [(645, 726), (1084, 1252)]))

# ---------- 3. repost avatars 2 and 3 (over background / hand edge) ----------
box = (230, 1350, 620, 1584)
x0, y0, x1, y1 = box
loc = orig[y0:y1, x0:x1]
mx, mn = loc.max(2), loc.min(2)
bg_like = ((mx - mn) / np.maximum(mx, 1) > 0.40) & (loc[..., 1] < 185) & (mx > 210)   # saturated orange/pink, not skin/handle
unk = U_AV23[y0:y1, x0:x1]
yy_, xx_ = np.mgrid[y0:y1, x0:x1]
bg_like &= ~(((xx_ < 342) & (yy_ < 1428)) | (xx_ < 272))   # keep the hand/arm out of the boundary
bgfull = np.zeros((H, W), bool); bgfull[y0:y1, x0:x1] = bg_like
fill_region(box, unk, (bg_like & VALID[y0:y1, x0:x1]) | unk, grain_extra=bgfull)

# ---------- 3b. rebuild the part of the hand that avatar 2 covered ----------
# fingers repeat every ~34px downwards: ring finger = middle finger shifted, pinky = ring finger shifted
def handness(img):
    mx_, mn_ = img.max(-1), img.min(-1)
    bg_ = ((mx_ - mn_) / np.maximum(mx_, 1) > 0.40) & (img[..., 1] < 185) & (mx_ > 210)
    return (~bg_).astype(float)
TC = circle(320.5, 1440, 67) | circle(366, 1478, 36)
HX0, HY0, HX1, HY1 = 236, 1340, 352, 1516
CL = orig.copy()
AL = np.zeros((H, W)); AL[HY0:HY1, HX0:HX1] = handness(orig[HY0:HY1, HX0:HX1])
AL[HY0:HY1, HX0:HX1] = _blur1(AL[HY0:HY1, HX0:HX1], 0.7)
inC = TC.copy(); inC[:, HX1:] = False; inC[:HY0] = False; inC[HY1:] = False
AL[inC] = 0
for y in range(HY0, HY1):
    xs_ = np.where(inC[y])[0]
    if xs_.size == 0 or y >= 1420:
        continue
    dx, dy = -6, -34
    CL[y, xs_] = CL[y + dy, xs_ + dx]
    AL[y, xs_] = AL[y + dy, xs_ + dx]
# palm edge below the pinky: smooth skin inside a hand contour, filled from the surrounding skin
pm = Image.new('L', (W * 4, H * 4), 0)
pts = [(335, 1416), (339, 1427), (335, 1440), (324, 1452), (309, 1463), (292, 1472), (278, 1478), (269, 1484), (266, 1494), (266, 1516), (236, 1516), (236, 1416)]
ImageDraw.Draw(pm).polygon([(x * 4, y * 4) for x, y in pts], fill=255)
pm = np.asarray(pm.resize((W, H), Image.LANCZOS)).astype(float) / 255
P = inC & (np.arange(H)[:, None] >= 1420)
# texture: real skin cloned from the wrist/heel of the hand (below and left of the palm)
yy_p, xx_p = np.where(P)
sy = np.clip(yy_p + 68, 0, 1584); sx = xx_p - 72
CL[yy_p, xx_p] = orig[sy, sx] * 0.93
edge_shade = 0.86 + 0.14 * np.clip((_blur1(pm, 4) - 0.5) * 2.2, 0, 1)
yy2 = np.arange(H)[:, None] * np.ones((1, W))
edge_shade *= 1 - 0.10 * np.clip(1 - (yy2 - 1420) / 6, 0, 1)   # soft crease under the pinky
CL[P] *= edge_shade[P][:, None]
AL[P] = pm[P]
# continue the white handle (and its red tip) a few pixels into the old avatar area
for y in range(1424, 1424):  # handle extension disabled (palm covers it)
    row_in = np.where(inC[y])[0]
    if row_in.size == 0:
        continue
    cl = row_in.min()
    seg = CL[y, cl - 6:cl]
    hl = ((seg[:, 2] > 160) & (seg.max(-1) - seg.min(-1) < 50)) | ((seg[:, 0] > 140) & (seg[:, 1] < 100))
    if hl[-3:].all():
        xh = int(round(263 + (y - 1424) * 0.08))
        if xh > cl:
            c = seg[-3:].mean(0)
            CL[y, cl:xh] = c
            AL[y, cl:xh] = 1.0
# soften the cloned silhouette edges a little (no jaggies on the knuckles)
sa = _blur1(AL[HY0:HY1, HX0:HX1], 0.6)
AL[HY0:HY1, HX0:HX1] = np.where(inC[HY0:HY1, HX0:HX1], sa, AL[HY0:HY1, HX0:HX1])
# skin grain + composite over the background fill (only in the area that was covered)
tgt = np.zeros((H, W), bool); tgt[HY0:HY1, HX0:HX1] = U_AV23[HY0:HY1, HX0:HX1]
a[tgt] = a[tgt] * (1 - AL[tgt][:, None]) + CL[tgt] * AL[tgt][:, None]
handpx = tgt & (AL > 0.5)
filled[handpx] = False

# ---------- 4. avatar 1 (over the gold sidebar + left edge of the arm) ----------
a1 = U_AV1
ys, xs = np.where(a1)
X0, X1, Y0, Y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
bx0, by0, bx1, by1 = 0, 1380, 215, 1584
loc = orig[by0:by1, bx0:bx1]
textpx = dilate((orig[..., 2] > 205) & ((orig[..., 0] - orig[..., 2]) < 35), 2)[by0:by1, bx0:bx1]
gold = ~textpx & (np.arange(bx0, bx1)[None, :] < 140)
unk = a1[by0:by1, bx0:bx1]
gv = gold & VALID[by0:by1, bx0:bx1]
gsol = harmonic(local_smooth((bx0, by0, bx1, by1), gv & ~unk), unk, gv | unk)
recon = np.zeros_like(a); recon[by0:by1, bx0:bx1] = gsol
# arm: skin = low r-b. find its left edge just above and just below the mask, interpolate the edge in y
skin = ((orig[..., 0] - orig[..., 2]) < 85) & (orig.mean(2) > 140) & (orig[..., 2] < 200)
def edge_at(y):
    row = skin[y, 140:240]
    idx = np.where(row)[0]
    return 140 + idx.min() if idx.size else None
yt = Y0 - 3
while edge_at(yt) is None or edge_at(yt) > 175: yt -= 1
yb = Y1 + 2
et, eb = edge_at(yt), edge_at(yb)
def edge(y):
    f = (y - yt) / (yb - yt)
    return et * (1 - f) + eb * f
skin_s = np.zeros_like(a)
skin_s[by0:by1, bx0:bx1] = local_smooth((bx0, by0, bx1, by1), skin[by0:by1, bx0:bx1] & VALID[by0:by1, bx0:bx1], 2)
for x in range(X0, X1):
    yy = np.where(a1[:, x])[0]
    if yy.size == 0:
        continue
    t, b = yy.min() - 2, yy.max() + 2
    xt = int(max(x, edge(t) + 3)); xb = int(max(x, edge(b) + 3))
    top = skin_s[t - 1:t + 2, xt].mean(0); bot = skin_s[b:b + 3, xb].mean(0)
    for y in yy:
        e = edge(y)
        if x < e - 1.5:
            continue
        f = (y - t) / (b - t)
        sc = top * (1 - f) + bot * f
        w = np.clip(x - e + 1.5, 0, 1)        # 1-2px antialiased edge
        recon[y, x] = recon[y, x] * (1 - w) + sc * w
a[a1] = recon[a1]
filled[a1] = True
grain_std[a1] = mad(noise[1300:1583, 3:30][VALID[1300:1583, 3:30]])

# restore the "@s" of the vertical @santoachadobzn text, copied from the repetition above (period 595px)
P = 595
Bc = orig[..., 2]
src = np.clip((Bc[Y0 - P:Y1 - P, X0:X1] - 25) / 215, 0, 1)        # white text on black -> alpha
src[:, 135 - X0:] = 0                                              # text column only
alpha = np.zeros((H, W)); alpha[Y0:Y1, X0:X1] = src
alpha *= a1
textcol = np.array([238, 236, 232.])
a = a * (1 - alpha[..., None]) + textcol * alpha[..., None]

# ---------- 5. grain on all reconstructed pixels ----------
def gblur2d(z, sig):
    r = int(3 * sig) + 1; k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * sig * sig)); k /= k.sum()
    z = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, z)
    return np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 1, z)
g = gblur2d(rng.standard_normal((H, W)), 1.2); g /= g.std()
a = a + (g * grain_std * filled)[..., None] * (1 - alpha[..., None])
base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
print('arm edge', (yt, et), (yb, eb))


# ---------- 6. text ----------
def layer_text(img, items, shadow_off, shadow_blur, shadow_alpha, stroke=0):
    sh = Image.new('L', img.size, 0); ds = ImageDraw.Draw(sh)
    tx = Image.new('RGBA', img.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(tx)
    for (x, y), txt, font, color, spacing in items:
        for ch in txt:
            ds.text((x + shadow_off[0], y + shadow_off[1]), ch, font=font, fill=255, stroke_width=stroke)
            dt.text((x, y), ch, font=font, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += font.getlength(ch) + spacing
    sh = sh.filter(ImageFilter.GaussianBlur(shadow_blur)).point(lambda v: int(v * shadow_alpha))
    shadow = Image.new('RGBA', img.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    return Image.alpha_composite(Image.alpha_composite(img, shadow), tx)


def tw(txt, font, sp):
    return sum(font.getlength(c) for c in txt) + sp * (len(txt) - 1)


# items, same style as the model (white, bold, soft shadow), 2 lines in the model's block
fi = ImageFont.truetype(BOLD, 54)
capt = fi.getbbox('C')[1]
tops = [560, 636][:len(ITEMS)]
base = layer_text(base, [((224, t - capt), L, fi, (255, 255, 255, 255), 0) for t, L in zip(tops, ITEMS)], (2, 3), 2.5, 0.45)

# date
fd = ImageFont.truetype(BLACK, 153)
b0 = fd.getbbox('0'); first = fd.getbbox(DATE[0])
base = layer_text(base, [((229 - first[0], 761 - b0[1]), DATE, fd, (0, 0, 0, 255), 3)], (4, 5), 3.5, 0.5)

# big phrase in the price style (white, thick black outline), right-aligned where the prices were
RIGHT = 1222
size = int(os.environ.get('FRASE_TAM', 100))
fb = ImageFont.truetype(BOLD, size)
sp = -2
cap = fb.getbbox('E')
step = int(os.environ.get('FRASE_PASSO', 124))
top0 = int(os.environ.get('FRASE_TOPO', 958))
big_items = []
for i, L in enumerate(BIG):
    w = tw(L, fb, sp)
    big_items.append(((RIGHT - w, top0 + i * step - cap[1]), L, fb, (255, 255, 255, 255), sp))
base = layer_text(base, big_items, (4, 5), 3, 0.55, stroke=6)

# ---------- 7. crop the screenshot bars (keeps 4:5) ----------
base = base.convert('RGB').crop((0, 19, W, 1585))
base.save(OUT, quality=95)
print('ok', base.size, 'grain', np.unique(grain_std.round(2)), [round(tw(L, fb, sp)) for L in BIG])
