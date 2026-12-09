import sys, numpy as np
# Uso: python3 card.py "14/12 - 20h" "Linha 1|Linha 2" saida.jpg [tamanho_fonte_itens=43] [espacamento_data=3]
from PIL import Image, ImageDraw, ImageFont, ImageFilter
DATE = sys.argv[1]; LINES = sys.argv[2].split('|'); OUT = sys.argv[3]
im = Image.open(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', '_modelo', 'modelo-live.jpg')).convert('RGB')
a = np.asarray(im).astype(np.float64)

# --- 1. erase region with harmonic (Laplace) fill + grain ---
X0, X1, Y0, Y1 = 205, 1215, 545, 916
def blur(arr, r):
    return np.asarray(Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float64)
smooth = blur(a, 6)
def laplace_fill(base, x0, x1, y0, y1):
    reg = base[y0-1:y1+1, x0-1:x1+1].copy()
    # init with vertical linear interpolation
    top, bot = reg[0], reg[-1]
    h = reg.shape[0]
    t = np.linspace(0, 1, h)[:, None, None]
    reg[1:-1] = (top*(1-t) + bot*t)[1:-1]
    # multiscale: coarse solve
    for scale in (8, 4, 2, 1):
        if scale > 1:
            hh, ww = reg.shape[0]//scale, reg.shape[1]//scale
            small = np.asarray(Image.fromarray(np.clip(reg,0,255).astype(np.uint8)).resize((ww, hh), Image.BILINEAR)).astype(np.float64)
            # fix boundary from downscaled original boundary
            for _ in range(1500 // scale + 200):
                inner = (small[:-2,1:-1]+small[2:,1:-1]+small[1:-1,:-2]+small[1:-1,2:])/4
                small[1:-1,1:-1] = inner
            up = np.asarray(Image.fromarray(np.clip(small,0,255).astype(np.uint8)).resize((reg.shape[1], reg.shape[0]), Image.BILINEAR)).astype(np.float64)
            reg[1:-1,1:-1] = up[1:-1,1:-1]
        else:
            for _ in range(400):
                reg[1:-1,1:-1] = (reg[:-2,1:-1]+reg[2:,1:-1]+reg[1:-1,:-2]+reg[1:-1,2:])/4
    return reg[1:-1,1:-1]
fill = laplace_fill(smooth, X0, X1, Y0, Y1)
# grain: synthesize noise matching the model's grain (lum std ~7.4, ~1.2px correlation)
rng = np.random.default_rng(14)
H, W = Y1-Y0, X1-X0
def gblur2d(z, sig):
    r = int(3*sig)+1; k = np.exp(-np.arange(-r, r+1)**2/(2*sig*sig)); k/=k.sum()
    z = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 0, z)
    return np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), 1, z)
lum = gblur2d(rng.standard_normal((H, W)), 1.2); lum *= 7.4/lum.std()
tile = np.repeat(lum[..., None], 3, axis=2)
for c, sd in enumerate((2.6, 2.0, 0.9)):
    ch = gblur2d(rng.standard_normal((H, W)), 1.2); tile[..., c] += ch*sd/ch.std()
new = fill + tile
# feather edges of the patch into original
mask = np.ones((H, W))
f = 6
for k in range(f):
    w = (k+1)/(f+1)
    mask[k,:] = np.minimum(mask[k,:], w); mask[-1-k,:] = np.minimum(mask[-1-k,:], w)
    mask[:,k] = np.minimum(mask[:,k], w); mask[:,-1-k] = np.minimum(mask[:,-1-k], w)
a[Y0:Y1, X0:X1] = a[Y0:Y1, X0:X1]*(1-mask[...,None]) + new*mask[...,None]
base = Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')

# --- 2. text with drop shadows ---
def draw_text(img, items, shadow_off, shadow_blur, shadow_alpha):
    sh = Image.new('L', img.size, 0); ds = ImageDraw.Draw(sh)
    tx = Image.new('RGBA', img.size, (0,0,0,0)); dt = ImageDraw.Draw(tx)
    for (xy, txt, font, color, spacing) in items:
        x, y = xy
        for ch in txt:
            ds.text((x+shadow_off[0], y+shadow_off[1]), ch, font=font, fill=255)
            dt.text((x, y), ch, font=font, fill=color)
            x += font.getlength(ch) + spacing
    sh = sh.filter(ImageFilter.GaussianBlur(shadow_blur)).point(lambda v: int(v*shadow_alpha))
    shadow = Image.new('RGBA', img.size, (0,0,0,0)); shadow.putalpha(sh)
    img = Image.alpha_composite(img, shadow)
    return Image.alpha_composite(img, tx)

def width(txt, font, sp): return sum(font.getlength(c) for c in txt) + sp*(len(txt)-1)

# items (Liberation Sans Bold ~ Arial/Helvetica Bold like the model)
fi = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', int(sys.argv[4]) if len(sys.argv)>4 else 43)
capt = fi.getbbox('C')[1]
n = len(LINES)
block_top, block_bot = 560, 686
cap_h = fi.getbbox('C')[3]-capt
if n == 1: tops=[(block_top+block_bot)//2-cap_h//2]
else:
    step = (block_bot - cap_h - block_top - 4) / (n-1)
    tops=[round(block_top + i*step) for i in range(n)]
items=[((224, t-capt), L, fi, (255,255,255,255), 0) for t,L in zip(tops, LINES)]
base = draw_text(base, items, (2,3), 2.5, 0.45)

# date (Inter ExtraBold, tracked to span the same width as the model 229..1165)
fd = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 153)
b0 = fd.getbbox('0'); natural = width(DATE, fd, 0)
first = fd.getbbox(DATE[0]); last = fd.getbbox(DATE[-1])
ink = natural - first[0] - (fd.getlength(DATE[-1]) - last[2])
sp = (1165-229 - ink) / (len(DATE)-1)
sp = float(sys.argv[5]) if len(sys.argv)>5 else 3
base = draw_text(base, [((229-first[0], 761-b0[1]), DATE, fd, (0,0,0,255), sp)], (4,5), 3.5, 0.5)
base.convert('RGB').save(OUT, quality=95)
print('spacing', sp)
