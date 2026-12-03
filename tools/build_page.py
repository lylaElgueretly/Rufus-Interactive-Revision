"""Make rufus-offline.html, a single-file copy of the game.

index.html loads Rufus's pictures and the music from the assets/ folder, which
keeps it small and quick online (GitHub Pages). rufus-offline.html has the same
game with every picture and the music built into the one file, so it can be
emailed, put on a shared drive or copied to a tablet and used without internet.

After changing index.html or anything in assets/, run:

    python tools/build_page.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "index.html"
OFFLINE = ROOT / "rufus-offline.html"
MIME = {".webp": "image/webp", ".mp3": "audio/mpeg"}


def data_uri(rel_path):
    path = ROOT / rel_path
    return f"data:{MIME[path.suffix]};base64," + base64.b64encode(path.read_bytes()).decode()


def main():
    html = SOURCE.read_text(encoding="utf-8")
    paths = sorted(set(re.findall(r'"(assets/(?:rufus|music)/[^"]+\.(?:webp|mp3))"', html)))
    if not paths:
        raise SystemExit("No asset paths found in index.html")
    for rel in paths:
        html = html.replace(f'"{rel}"', f'"{data_uri(rel)}"')
    OFFLINE.write_text(html, encoding="utf-8")
    print(f"Built {OFFLINE.name} with {len(paths)} files built in ({len(html) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
