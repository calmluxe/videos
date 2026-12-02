# usage: python3 cover.py still.png "Line1" "Line2" "SUB" out.jpg
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, t1, t2, sub, out = sys.argv[1:6]
F = sys.argv[6] if len(sys.argv) > 6 else "."
W, H = 1280, 720
im = Image.open(src).convert("RGB")
r = max(W / im.width, H / im.height)
im = im.resize((int(im.width * r + 0.5), int(im.height * r + 0.5)), Image.LANCZOS)
x0 = (im.width - W) // 2; y0 = (im.height - H) // 2
im = im.crop((x0, y0, x0 + W, y0 + H))
# soft dark panel on the left for the title
shade = Image.new("L", (W, H), 0); d = ImageDraw.Draw(shade)
d.rounded_rectangle((40, 150, 600, 570), radius=28, fill=150)
shade = shade.filter(ImageFilter.GaussianBlur(40))
dark = Image.new("RGB", (W, H), (8, 14, 24))
im = Image.composite(dark, im, shade)
d = ImageDraw.Draw(im)
bod = lambda s: ImageFont.truetype(f"{F}/BodoniModa-Regular.ttf", s)
jost = lambda s: ImageFont.truetype(f"{F}/Jost-Regular.ttf", s)
GOLD = (232, 205, 150); WHITE = (246, 242, 234)
def tracked(xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        d.text((x + 2, y + 2), ch, font=font, fill=(0, 0, 0))
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track
tracked((96, 205), "CALM LUXE", bod(26), GOLD, 8)
d.line((96, 250, 170, 250), fill=GOLD, width=2)
for i, t in enumerate([t1, t2]):
    d.text((92 + 3, 275 + i * 108 + 3), t, font=bod(96), fill=(0, 0, 0))
    d.text((92, 275 + i * 108), t, font=bod(96), fill=WHITE)
tracked((98, 505), sub, jost(26), GOLD, 5)
im.save(out, quality=92)
