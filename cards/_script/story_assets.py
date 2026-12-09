"""Extrai do modelo 'Peças Premium' as peças para montar a arte em formato story:
fundo limpo (área principal e faixa lateral), cabeçalho, LIVE SHOP, aba do logo,
megafone recortado e o texto vertical @santoachadobzn (um período).
Uso: python3 story_assets.py modelo.jpg pasta_saida
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC, OUTD = sys.argv[1], sys.argv[2]
os.makedirs(OUTD, exist_ok=True)
im = Image.open(SRC).convert('RGB')
orig = np.asarray(im).astype(np.float64)
H, W = orig.shape[:2]
a = orig.copy()
EDGE = 178                     # sidebar | card boundary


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


# ---- everything that is not background ----
R_TOPBAR = rect(0, 0, W, 5)                      # screenshot bar
R_HEAD = rect(222, 160, 840, 334)
R_LS = rect(188, 362, 1196, 508)
R_TAB = rect(812, 0, W, 380)
R_TIT = rect(212, 538, 1185, 664)
R_LEFT = rect(206, 752, 724, 1042)
R_DATE = rect(752, 700, 1250, 1090)
R_DEST = rect(748, 1122, 1168, 1486)
R_MEGA = rect(181, 975, 742, 1405) | rect(222, 1300, 460, H)
CARD_ERASE = (R_TOPBAR | R_HEAD | R_LS | R_TAB | R_TIT | R_LEFT | R_DATE | R_DEST | R_MEGA)
XX = np.arange(W)[None, :] * np.ones((H, 1))
card_dom = XX >= EDGE + 4
side_dom = XX <= EDGE - 2
side_text = (orig.min(2) > 150) & side_dom
R_SIDE = (rect(127, 1168, EDGE, 1405) | dilate(side_text, 3) | R_TOPBAR) & side_dom

valid_all = ~dilate(CARD_ERASE | R_SIDE, 3)
def msmooth(v):
    num = blur3(a * v[..., None], 5); den = blur1(v.astype(float), 5)
    return np.where(den[..., None] > 0.05, num / np.maximum(den, 1e-9)[..., None], a)
sm_card = msmooth(valid_all & card_dom)
sm_side = msmooth(valid_all & side_dom & ~dilate(side_text, 2))

U = dilate(CARD_ERASE, 4) & card_dom
a[U] = harmonic(sm_card, U, card_dom | U)[U]
U2 = dilate(R_SIDE, 2) & side_dom
a[U2] = harmonic(sm_side, U2, (side_dom & ~side_text) | U2)[U2]
# edge strip where the megaphone crossed it: blend the two sides
for y in range(1150, 1420):
    l, r = a[y, EDGE - 3].copy(), a[y, EDGE + 4].copy()
    for i, x in enumerate(range(EDGE - 2, EDGE + 4)):
        f = (i + 1) / 7
        a[y, x] = l * (1 - f) + r * f
a[0:5] = a[5]
clean = np.clip(a, 0, 255)
Image.fromarray(clean.astype(np.uint8)).save(os.path.join(OUTD, 'bg_clean.png'))


def extract(box, fg_color=None, mask=None, name=None, alpha_gain=1.0):
    """RGBA of foreground pixels in box, using the clean background to estimate alpha."""
    x0, y0, x1, y1 = box
    o = orig[y0:y1, x0:x1]; b = clean[y0:y1, x0:x1]
    if fg_color is not None:
        fc = np.array(fg_color, float)
        al = ((o - b) * (fc - b)).sum(2) / np.maximum(((fc - b) ** 2).sum(2), 1)
        al = np.clip(al * alpha_gain, 0, 1)
        rgb = np.broadcast_to(fc, o.shape)
    else:
        diff = np.abs(o - b).max(2)
        al = np.clip((diff - 6) / 40, 0, 1)
        rgb = (o - (1 - al[..., None]) * b) / np.maximum(al[..., None], 1e-3)
    if mask is not None:
        al = al * mask[y0:y1, x0:x1]
    rgba = np.dstack([np.clip(rgb, 0, 255), al * 255]).astype(np.uint8)
    img = Image.fromarray(rgba, 'RGBA')
    if name:
        img.save(os.path.join(OUTD, name))
    return img


# header (white text) and LIVE SHOP (black text + shadow); the red dot is opaque
extract((222, 160, 840, 334), fg_color=(255, 255, 255), name='header.png')
ls_black = extract((300, 362, 1196, 508), fg_color=(0, 0, 0))
dot = extract((188, 362, 312, 508))
ls = Image.new('RGBA', (1196 - 188, 508 - 362), (0, 0, 0, 0))
ls.alpha_composite(dot, (0, 0)); ls.alpha_composite(ls_black, (300 - 188, 0))
ls.save(os.path.join(OUTD, 'liveshop.png'))

# logo tab: white shape (holes = logo) taken straight from the model
tb = orig[0:380, 812:W]
from scipy import ndimage
white = tb.min(2) > 200
white[:5] = white[5]                            # top rows were the screenshot bar
lab, n = ndimage.label(white)
big = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)
tabm = ndimage.binary_fill_holes(big)
alpha = blur1(tabm.astype(float), 0.7)
rgb = tb.copy(); rgb[:5] = rgb[5]
Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), 'RGBA').save(os.path.join(OUTD, 'tab.png'))

# megaphone + hand (difference against the clean background), including the part over the sidebar
from scipy import ndimage
reddish = (orig[..., 0] > 120) & (orig[..., 1] < 110) & (orig[..., 2] < 110)
bo = blur3(orig, 0.8)
grad = np.zeros((H, W))
for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
    sh_ = np.roll(np.roll(bo, dy, 0), dx, 1)
    grad = np.maximum(grad, np.abs(bo - sh_).max(2))
box = rect(110, 975, 745, H)
low = (grad < 4.5) & box
low[:, :EDGE + 4] |= ~dilate(reddish, 2)[:, :EDGE + 4] & box[:, :EDGE + 4]   # sidebar: only the red rim is megaphone
lab, n = ndimage.label(low)
seeds = [(1500, 700), (1000, 300), (1550, 150), (1200, 735)]
bgm = np.zeros((H, W), bool)
for (yy, xx) in seeds:
    if lab[yy, xx]:
        bgm |= lab == lab[yy, xx]
mm = box & ~bgm & ~rect(200, 980, 385, 1048)
mm = ndimage.binary_opening(mm, iterations=2)
lab, n = ndimage.label(mm)
mm = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)
mm = ndimage.binary_fill_holes(mm)
al = blur1(mm.astype(float), 0.7)
x0, y0 = 110, 975
mega = Image.fromarray(np.dstack([orig[y0:, x0:745], al[y0:, x0:745] * 255]).astype(np.uint8), 'RGBA')
mega.save(os.path.join(OUTD, 'megafone.png'))

# one period of the vertical sidebar text (white on black, period 595px)
P = 595
y0 = 380
strip = orig[y0:y0 + P, 40:150].mean(2)
bgs = clean[y0:y0 + P, 40:150].mean(2)
al = np.clip((strip - bgs) / np.maximum(255 - bgs, 1), 0, 1)
Image.fromarray(np.dstack([np.full(al.shape + (3,), 240), al * 255]).astype(np.uint8), 'RGBA').save(os.path.join(OUTD, 'sidetext.png'))
print('ok')
