"""Lay out the final files: each repository's docs/media and the profile's 16:10 tiles.

Inputs: out/ (from figures.py), shots/ (from capture.py), shots/pathtracer-1280.png
(PathTracer: `node dist/cli.js render scenes/showcase.json --width 1280 --height 800`),
and the clones in FIG_REPOS (Osmium, ClimateMesh, PersonalWebsite).
"""
import os
import shutil
from pathlib import Path
from PIL import Image

R = Path(__file__).resolve().parent
OUT, SH = R / "out", R / "shots"
FIN = Path(os.environ.get("FIG_FINAL", R / "final"))
REPOS = Path(os.environ.get("FIG_REPOS", R / "repos"))
P = FIN / "profile" / "assets"
TILE = (1280, 800)
FIGURES = [("mathrecords", "MathRecords", True), ("graphrecords", "GraphRecords", True),
           ("oeisheadroom", "OEISHeadroom", True), ("radorecords", "RadoRecords", False),
           ("greekscansion", "GreekScansion", True), ("chesspuzzleforge", "ChessPuzzleForge", True)]


def webp(im, path, q=86):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(path, "WEBP", quality=q, method=6)


def tile(im):
    """Centre-crop to 16:10 (keeping the top when too tall) and scale to 1280x800."""
    w, h = im.size
    if w / h > 1.6:
        nw = int(h * 1.6)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        im = im.crop((0, 0, w, int(w / 1.6)))
    return im.resize(TILE, Image.LANCZOS)


def pad_tile(im):
    """Centre a tall capture on its own background colour at 16:10."""
    w, h = im.size
    t = Image.new("RGB", (int(h * 1.6), h), im.getpixel((4, 4)))
    t.paste(im, ((t.size[0] - w) // 2, 0))
    return t.resize(TILE, Image.LANCZOS)


if __name__ == "__main__":
    P.mkdir(parents=True, exist_ok=True)
    for name, repo, on_profile in FIGURES:
        dst = FIN / repo / "docs" / "media"
        dst.mkdir(parents=True, exist_ok=True)
        for th in ("light", "dark"):
            shutil.copy(OUT / f"{name}-{th}.svg", dst / f"{name}-{th}.svg")
            if on_profile:
                shutil.copy(OUT / f"{name}-card-{th}.svg", P / f"{name}-{th}.svg")
    for th in ("light", "dark"):
        shutil.copy(OUT / f"hero-{th}.svg", P / f"hero-{th}.svg")
        for name, repo in (("tilefish", "TileFish"), ("guesstheelo", "GuessTheElo")):
            im = Image.open(SH / f"{name}-{th}.png")
            webp(im, FIN / repo / "docs" / "media" / f"{name}-{th}.webp")
            webp(tile(im), P / f"{name}-{th}.webp")
        im = Image.open(SH / f"refute-crop-{th}.png")
        webp(im, FIN / "Refute" / "docs" / "media" / f"refute-{th}.webp")
        webp(pad_tile(im), P / f"refute-{th}.webp")
    for name in ("endeavour-website", "endeavour-mission", "endeavour-lap"):
        webp(Image.open(SH / f"{name}-light.png"), FIN / "EndeavourRacing" / "docs" / "media" / f"{name}.webp")
    webp(tile(Image.open(SH / "endeavour-website-light.png")), P / "endeavour.webp")
    # Osmium: the crash demo from its own screenshot, on the terminal's background
    osm = Image.open(REPOS / "Osmium" / "docs" / "screenshot.png").convert("RGB")
    t = Image.new("RGB", (560, 350), osm.getpixel((1000, 200)))
    crop = osm.crop((0, 341, 500, 668))
    t.paste(crop, (30, (350 - crop.size[1]) // 2))
    t.save(P / "osmium.webp", "WEBP", quality=92, method=6)
    # ClimateMesh: the live risk map from its committed dashboard screenshot
    cm = Image.open(REPOS / "ClimateMesh" / "docs" / "screenshots" / "live-map-flood-demo.png")
    webp(cm.crop((476, 1010, 1525, 1666)).resize(TILE, Image.LANCZOS), P / "climatemesh.webp")
    webp(Image.open(SH / "pathtracer-1280.png").resize(TILE, Image.LANCZOS), P / "pathtracer.webp", q=90)
    plt = FIN / "PitLaneTycoon" / "docs" / "media"
    plt.mkdir(parents=True, exist_ok=True)
    shutil.copy(REPOS / "PersonalWebsite" / "assets" / "img" / "pitlanetycoon.webp", plt / "pitlanetycoon.webp")
    for p in sorted(FIN.rglob("*")):
        if p.is_file():
            print(f"{p.relative_to(FIN)}  {p.stat().st_size // 1024} KB")
