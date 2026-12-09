"""Versão para stories (1080x1920) de um card: card centralizado sobre fundo desfocado dele mesmo.
Uso: python3 story.py card.jpg saida.jpg ["TEXTO EMBAIXO"]
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SW, SH = 1080, 1920
card = Image.open(sys.argv[1]).convert('RGB')
legenda = sys.argv[3] if len(sys.argv) > 3 else 'ATIVE O LEMBRETE!'

# background: card scaled to cover, heavily blurred and slightly darkened
s = max(SW / card.width, SH / card.height)
bg = card.resize((round(card.width * s), round(card.height * s)), Image.LANCZOS)
l, t = (bg.width - SW) // 2, (bg.height - SH) // 2
bg = bg.crop((l, t, l + SW, t + SH)).filter(ImageFilter.GaussianBlur(45))
bg = Image.blend(bg, Image.new('RGB', bg.size, (20, 0, 20)), 0.25).convert('RGBA')

# card: 1000px wide, rounded corners, soft shadow, centred a bit above the middle
cw = 1000
ch = round(card.height * cw / card.width)
c = card.resize((cw, ch), Image.LANCZOS).convert('RGBA')
mask = Image.new('L', (cw, ch), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=34, fill=255)
c.putalpha(mask)
x, y = (SW - cw) // 2, (SH - ch) // 2 - 30
sh = Image.new('L', (SW, SH), 0)
ImageDraw.Draw(sh).rounded_rectangle((x + 8, y + 18, x + cw + 8, y + ch + 18), radius=34, fill=150)
sh = sh.filter(ImageFilter.GaussianBlur(22))
shadow = Image.new('RGBA', (SW, SH), (0, 0, 0, 0)); shadow.putalpha(sh)
bg = Image.alpha_composite(bg, shadow)
bg.alpha_composite(c, (x, y))

# small call-to-action under the card
f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 50)
d = ImageDraw.Draw(bg)
w = d.textlength(legenda, font=f)
ty = y + ch + 60
d.text(((SW - w) / 2 + 3, ty + 4), legenda, font=f, fill=(0, 0, 0, 110))
d.text(((SW - w) / 2, ty), legenda, font=f, fill=(255, 255, 255, 255))
bg.convert('RGB').save(sys.argv[2], quality=95)
print('ok', sys.argv[2])
