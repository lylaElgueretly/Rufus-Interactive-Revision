"""Rebuild index.html with the current music and artwork from assets/.

index.html carries its pictures and music inside it, so it works as a single
file and offline. After replacing a file in assets/, run:

    python tools/build_page.py

The script swaps the new files into index.html and changes nothing else.
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
RUFUS = ROOT / "assets" / "rufus"
MUSIC = ROOT / "assets" / "music" / "rufus-music-loop.mp3"
EXPRESSIONS = ["open", "groove", "closed", "look", "happy", "squint", "think"]


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def swap(pattern, replacement, text, label):
    new, count = re.subn(pattern, lambda m: replacement(m), text, count=1, flags=re.S)
    if count != 1:
        raise SystemExit(f"Could not find the {label} in index.html")
    return new


def main():
    html = PAGE.read_text(encoding="utf-8")
    img = {k: data_uri(RUFUS / f"{k}.webp", "image/webp") for k in EXPRESSIONS}
    obj = "const IMG={" + ",".join(f'{k}:"{v}"' for k, v in img.items()) + "};"
    html = swap(r"const IMG=\{.*?\};", lambda m: obj, html, "expression pictures")
    html = swap(r'const MUSIC_SRC="data:audio/mpeg;base64,[^"]*";',
                lambda m: f'const MUSIC_SRC="{data_uri(MUSIC, "audio/mpeg")}";', html, "music")
    for el_id, alt, file in [("leg", "", "leg"), ("fox", "Rufus the fox", "groove"), ("talkImg", "", "talk")]:
        uri = data_uri(RUFUS / f"{file}.webp", "image/webp")
        html = swap(rf'id="{el_id}" alt="{alt}" src="data:image/webp;base64,[^"]*"',
                    lambda m, u=uri, i=el_id, a=alt: f'id="{i}" alt="{a}" src="{u}"', html, f"{el_id} picture")
    PAGE.write_text(html, encoding="utf-8")
    print(f"Rebuilt index.html ({len(html) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
