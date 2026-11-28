"""Launch images from the site's own published pictures; the words come from
launch-kit.md (## img_* sections), so the wording is edited there, not here.

    python3 launch/make_images.py

Writes launch/before-after-square.jpg (1080x1080, feed), launch/before-after-wide.jpg
(1200x628, link ads) and launch/gift-card-square.jpg (1080x1080).
"""
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
PAPER, CREAM, FOREST, INK, TERRA = "#fbf7ef", "#f3ead8", "#2f4a3c", "#1f2a24", "#bf5b3f"   # tailwind.config.js


def text(key):
    md = (HERE / "launch-kit.md").read_text()
    m = re.search(rf"^## {key}\s*$.*?^```text\n(.*?)^```", md, re.M | re.S)
    if not m:
        raise KeyError(key)
    return m.group(1).strip()


def font(px):
    return ImageFont.truetype(str(SITE / "fonts" / "fraunces.woff2"), px)


def centred(d, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text(((d.im.size[0] - w) / 2, y), s, font=f, fill=fill)


def fit(im, w, h):
    im = im.copy()
    im.thumbnail((w, h), Image.LANCZOS)
    return im


def before_after_square():
    before, after = Image.open(SITE / "images/example-original.jpg"), Image.open(SITE / "images/example-corrected.jpg")
    c = Image.new("RGB", (1080, 1080), PAPER)
    d = ImageDraw.Draw(c)
    a, b = fit(before, 500, 760), fit(after, 500, 760)
    block = 64 + 34 + a.height + 60 + 40 + 44                  # headline, gap, photos, labels, sub line
    top = (990 - block) // 2
    centred(d, top, text("img_headline"), font(50), FOREST)
    y = top + 98
    for x, im, label in ((32, a, text("img_before")), (548, b, text("img_after"))):
        c.paste(im, (x, y))
        d.rectangle([x - 1, y - 1, x + im.width, y + im.height], outline="#d9ccb3")
        lw = d.textlength(label, font=font(30))
        d.text((x + (im.width - lw) / 2, y + im.height + 16), label, font=font(30), fill=TERRA)
    centred(d, y + a.height + 84, text("img_sub"), font(30), INK)
    d.rectangle([0, 990, 1080, 1080], fill=FOREST)
    centred(d, 1014, text("img_footer"), font(32), CREAM)
    c.save(HERE / "before-after-square.jpg", quality=92)


def before_after_wide():
    before, after = Image.open(SITE / "images/example-original.jpg"), Image.open(SITE / "images/example-corrected.jpg")
    c = Image.new("RGB", (1200, 628), PAPER)
    d = ImageDraw.Draw(c)
    a, b = fit(before, 470, 490), fit(after, 470, 490)
    c.paste(a, (600 - 16 - a.width, 20))
    c.paste(b, (616, 20))
    for x, im, label in ((600 - 16 - a.width, a, text("img_before")), (616, b, text("img_after"))):
        lw = d.textlength(label, font=font(26))
        d.text((x + (im.width - lw) / 2, 20 + im.height + 10), label, font=font(26), fill=TERRA)
    d.rectangle([0, 576, 1200, 628], fill=FOREST)
    centred(d, 586, text("img_footer"), font(26), CREAM)
    c.save(HERE / "before-after-wide.jpg", quality=92)


def gift_square():
    card = Image.open(SITE / "images/gift-card.jpg")
    c = Image.new("RGB", (1080, 1080), PAPER)
    d = ImageDraw.Draw(c)
    centred(d, 110, text("img_gift_headline"), font(52), FOREST)
    g = fit(card, 900, 560)
    c.paste(g, ((1080 - g.width) // 2, 240))
    centred(d, 240 + g.height + 50, text("img_gift_sub"), font(34), INK)
    d.rectangle([0, 990, 1080, 1080], fill=FOREST)
    centred(d, 1014, text("img_footer"), font(32), CREAM)
    c.save(HERE / "gift-card-square.jpg", quality=92)


if __name__ == "__main__":
    before_after_square()
    before_after_wide()
    gift_square()
    print("wrote", ", ".join(p.name for p in sorted(HERE.glob("*.jpg"))))
