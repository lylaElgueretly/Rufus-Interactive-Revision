"""Turn Meshy images into the small cut-out pictures the page uses.

Removes the plain background, crops every expression to the same frame and
saves a compressed WebP (about 40 KB each) in assets/rufus/.

Usage:
    python tools/make_web_assets.py

Edit the SOURCES table to point each expression at its file. Every expression
must come from an edit of the master image, so they all line up.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "art-source" / "meshy"
OUT = ROOT / "assets" / "rufus"

SOURCES = {
    "open": "02_base_v2_MASTER.png",
    "groove": "A_dancing.png",
    "closed": "B_blink.png",
    "look": "C_look_eyes_fixed.png",
    "happy": "D_happy.png",
    "squint": "F_sassy_squint.png",
    "think": "H_thinking_eyes_fixed.png",
}
CROP = (110, 10, 915, 1012)   # same frame for every expression
SIZE = (483, 601)


def cut_out(path):
    """Return the image with its plain background made transparent."""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    bg = im.getpixel((5, 5))
    diff = ImageChops.difference(im, Image.new("RGB", im.size, bg)).convert("L")
    mask = diff.point(lambda v: 255 if v > 28 else 0)
    for corner in [(1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2)]:
        ImageDraw.floodfill(mask, corner, 128)
    alpha = mask.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.convert("RGBA")
    rgba.putalpha(alpha)
    return rgba


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, file in SOURCES.items():
        img = cut_out(ART / file).crop(CROP).resize(SIZE, Image.LANCZOS)
        img.save(OUT / f"{name}.webp", quality=82, method=6)
        print("saved", name)
    leg = cut_out(ART / "03_front_leg.png")
    leg = leg.crop(leg.getbbox())
    scale = 370 / leg.height
    leg.resize((int(leg.width * scale), 370), Image.LANCZOS).save(OUT / "leg.webp", quality=82, method=6)
    print("saved leg")


if __name__ == "__main__":
    main()
