"""Group of realistic photos (polaroid style) + small illustration, transparent PNG.
python3 grp.py out.png illus.png photoA[:fx,fy] [photoB[:fx,fy]]"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
out, illus, *photos = sys.argv[1:]
import os
TALL = os.environ.get('TALL')
W, H = (1000, 1640) if TALL else (1000, 1000)
can = Image.new('RGBA', (W, H), (0, 0, 0, 0))

def pol(spec, pw, ph):
    p, *c = spec.split(':'); fx, fy = map(float, c[0].split(',')) if c else (.5, .5)
    im = ImageOps.fit(Image.open(p).convert('RGB'), (pw, ph), Image.LANCZOS, centering=(fx, fy))
    b, bb = 22, 22
    fr = Image.new('RGBA', (pw + 2 * b, ph + b + bb), (255, 253, 250, 255)); fr.paste(im, (b, b))
    # tape
    t = Image.new('RGBA', (170, 52), (250, 209, 226, 200))
    fr2 = Image.new('RGBA', (fr.width, fr.height + 30), (0, 0, 0, 0)); fr2.paste(fr, (0, 30))
    fr2.alpha_composite(t.rotate(-4, expand=True, resample=Image.BICUBIC), (fr.width // 2 - 90, 4))
    return fr2

def place(img, ang, xy):
    r = img.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', r.size, (40, 0, 20, 0)); a = r.split()[3].point(lambda v: int(v * .45))
    sh.putalpha(a); sh = sh.filter(ImageFilter.GaussianBlur(14))
    can.alpha_composite(sh, (xy[0] + 10, xy[1] + 18)); can.alpha_composite(r, xy)

if TALL:
    place(pol(photos[1], 540, 660), -6, (400, 0))
    place(pol(photos[0], 660, 760), 5, (0, 610))
    iw = 0
else:
    place(pol(photos[1], 500, 420), -8, (450, 0))
    place(pol(photos[0], 640, 540), 6, (0, 190))
    iw = 400
if iw:
    il = Image.open(illus).convert('RGBA'); il = il.resize((iw, round(il.height * iw / il.width)), Image.LANCZOS)
    can.alpha_composite(il, (W - iw - 4, H - il.height - 4))
can.save(out)
print(out, can.size)
