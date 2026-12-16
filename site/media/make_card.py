"""Draw site/card-one-law.png, the picture that a link to the site shows (1200 x 630).

    python site/media/make_card.py

Needs Pillow and nothing else, and the typeface Palatino Linotype, which comes with Windows. It is run by hand,
and only when the picture or its words change. No workflow runs it.

It takes the banner of the repository, takes the words off it, cuts out the valley and the face, darkens the left
side and sets the new words there.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
BANNER = ROOT / ".github" / "banner" / "banner.png"
CARD = ROOT / "site" / "card-one-law.png"
SIZE = (1200, 630)

CUT_LEFT = 560                     # where the cut begins in the banner, which is 2400 x 780
WORDS = [(140, 215, 1535, 362),    # where the banner carries words: left, top, right, bottom
         (140, 396, 352, 420),
         (140, 452, 1002, 606),
         (140, 622, 932, 684)]
NIGHT, PAPER, SAND, COPPER = (10, 15, 23), (244, 239, 229), (222, 211, 193), (217, 130, 86)


def without_words(banner):
    """The banner with its words filled in from what is round them."""
    grey = banner.convert("L")
    around = grey.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(24))
    bright = ImageChops.subtract(grey, around).point(lambda v: 255 if v > 26 else 0)
    words = Image.new("L", banner.size, 0)
    for box in WORDS:
        words.paste(bright.crop(box), box)
    words = words.filter(ImageFilter.MaxFilter(5))

    known = banner.convert("RGBA")
    known.putalpha(ImageChops.invert(words))
    known = known.convert("RGBa")  # each colour weighted by whether it is known
    filled = None
    for radius in (48, 24, 12, 6, 3):  # from far to near
        layer = known.filter(ImageFilter.GaussianBlur(radius)).convert("RGBA")
        trust = layer.getchannel("A").point(lambda a: min(255, a * 2))
        layer = layer.convert("RGB")
        filled = layer if filled is None else Image.composite(layer, filled, trust)
    return Image.composite(filled, banner, words.filter(ImageFilter.GaussianBlur(1.5)))


def shade(x):
    """How dark the night lies over the picture, for x from 0 (left) to 1 (right)."""
    return 178 * min(1, max(0, 1 - (x - 0.30) / 0.36)) ** 1.3


def main():
    banner = without_words(Image.open(BANNER).convert("RGB"))
    width = round(banner.height * SIZE[0] / SIZE[1])
    card = banner.crop((CUT_LEFT, 0, CUT_LEFT + width, banner.height)).resize(SIZE, Image.LANCZOS)
    ramp = Image.new("L", (SIZE[0], 1))
    ramp.putdata([round(shade(x / (SIZE[0] - 1))) for x in range(SIZE[0])])
    card = Image.composite(Image.new("RGB", SIZE, NIGHT), card, ramp.resize(SIZE))

    draw, left = ImageDraw.Draw(card), 66

    def write(x, y, words, face, size, colour):
        draw.text((x, y), words, font=ImageFont.truetype(face, size), fill=colour, anchor="ls")

    write(left - 4, 168, "The One Law", "pala.ttf", 98, PAPER)
    draw.rectangle((left, 208, left + 118, 212), fill=COPPER)
    for n, line in enumerate(("Nothing is ever", "less than nothing,", "however many alike", "travellers go.")):
        write(left, 280 + 57 * n, line, "palai.ttf", 48, PAPER)
    write(left, 560, "The Bounded Observer", "pala.ttf", 38, SAND)

    colours = card.quantize(256, method=Image.Quantize.FASTOCTREE)
    card.quantize(palette=colours, dither=Image.Dither.FLOYDSTEINBERG).save(CARD, optimize=True)
    print(f"{CARD.name}: {CARD.stat().st_size // 1000} kB")


if __name__ == "__main__":
    main()
