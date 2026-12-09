"""Figure system for the profile and repo READMEs: one look, light + dark, real data only.

Every figure is drawn from data in the repositories and re-checked here before it is drawn.
Output: out/<name>-light.svg and out/<name>-dark.svg (1280 x 800 unless stated).
"""
import base64, io, os, re
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
REPOS = Path(os.environ.get("FIG_REPOS", ROOT / "repos"))   # clones of the repositories drawn from
OUT = Path(os.environ.get("FIG_OUT", ROOT / "out"))
OUT.mkdir(exist_ok=True)
FONTS = REPOS / "PersonalWebsite" / "fonts"   # Newsreader, Plex Mono, Noto Serif Greek (OFL)

THEMES = {
    "light": dict(paper="#F4F6F8", ink="#121A2B", navy="#1D4E89", ochre="#B7791F",
                  slate="#5A6477", hair="#D6DCE4", cellbg="#E7EBF0", sq_light="#EEF1F5", sq_dark="#D9DFE7", bl="#E9EDF2", bd="#B4C0CF"),
    "dark": dict(paper="#0E1420", ink="#E4E8EE", navy="#8AB4F0", ochre="#E0A647",
                 slate="#9AA4B5", hair="#253047", cellbg="#18202F", sq_light="#1A2335", sq_dark="#243049", bl="#CDD5E0", bd="#8D9BB0"),
}
FONT_FILES = {
    ("Newsreader", "normal"): FONTS / "newsreader-latin-standard-normal.woff2",
    ("Newsreader", "italic"): FONTS / "newsreader-latin-standard-italic.woff2",
    ("Plex Mono", "normal"): FONTS / "plexmono-400.woff2",
    ("Noto Serif Greek", "normal"): FONTS / "noto-serif-greek-400-normal.woff2",
    ("Noto Serif Greek Ext", "normal"): FONTS / "noto-serif-greek-ext-400-normal.woff2",
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def font_face(family, style, text):
    """@font-face with a WOFF2 subset holding only the glyphs this figure uses."""
    src = FONT_FILES[(family, style)]
    font = TTFont(src)
    if "fvar" in font:
        from fontTools.varLib import instancer
        font = instancer.instantiateVariableFont(font, {"wght": (400, 500)})
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "lnum", "tnum", "ccmp", "mark", "mkmk"]
    opts.notdef_outline = True
    opts.name_IDs = []
    sub = subset.Subsetter(opts)
    sub.populate(text=text + " ")
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.recalcTimestamp = False          # keep the bytes the same from run to run
    font["head"].modified = font["head"].created
    font.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    weight = "400 500" if family == "Newsreader" else "400"
    fam = "Noto Serif Greek" if family.startswith("Noto") else family
    return (f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};'
            f'src:url(data:font/woff2;base64,{b64}) format("woff2");}}')


class Fig:
    """Collects SVG elements and the text each font has to carry."""

    def __init__(self, w=1280, h=800):
        self.w, self.h = w, h
        self.parts = []   # (svg, part of the visual?)
        self.text = {k: "" for k in FONT_FILES}
        self.css = []
        self.vbox = (0, 0, w, h)   # region holding the visual, for the text-free card

    def t(self, x, y, s, size, fam="serif", fill="ink", weight=400, anchor="start", italic=False,
          extra="", raw=None, vis=False):
        key = {"serif": ("Newsreader", "italic" if italic else "normal"),
               "mono": ("Plex Mono", "normal"), "greek": ("Noto Serif Greek", "normal")}[fam]
        plain = re.sub(r"<[^>]+>", "", raw) if raw is not None else s
        self.text[key] += plain
        if fam == "greek":
            self.text[("Noto Serif Greek Ext", "normal")] += plain
        family = {"serif": '"Newsreader",Georgia,serif', "mono": '"Plex Mono",Consolas,monospace',
                  "greek": '"Noto Serif Greek","Newsreader",serif'}[fam]
        body = raw if raw is not None else esc(s)
        style = ' font-style="italic"' if italic else ""
        self.parts.append((
            f'<text x="{x:.1f}" y="{y:.1f}" font-family=\'{family}\' font-size="{size}" '
            f'font-weight="{weight}" fill="{{{fill}}}" text-anchor="{anchor}"{style} {extra}>{body}</text>', vis))

    def add(self, s, vis=True):
        self.parts.append((s, vis))

    def render(self, theme, title, desc, frame=True, card=False):
        c = THEMES[theme]
        if card:
            x0, y0, x1, y1 = self.vbox
            m = 56
            k = min((self.w - 2 * m) / (x1 - x0), (self.h - 2 * m) / (y1 - y0))
            tx = (self.w - k * (x1 - x0)) / 2 - k * x0
            ty = (self.h - k * (y1 - y0)) / 2 - k * y0
            keep = [p for p, v in self.parts if v]
            body = f'<g transform="translate({tx:.1f},{ty:.1f}) scale({k:.4f})">' + "\n".join(keep) + "</g>"
        else:
            keep = [p for p, v in self.parts]
            body = "\n".join(keep)
        used = "".join(re.sub(r"<[^>]+>", "", p) for p in keep if p.startswith("<text"))
        need = {}
        for key, txt in self.text.items():
            chars = "".join(sorted(set(txt) & set(used)))
            if chars.strip():
                need[key] = chars
        faces = [font_face(fam, st, txt) for (fam, st), txt in need.items()]
        for k, v in c.items():
            body = body.replace("{" + k + "}", v)
        css = "\n".join(faces + self.css)
        for k, v in c.items():
            css = css.replace("[[" + k + "]]", v)
        bg = (f'<rect x="0.75" y="0.75" width="{self.w-1.5}" height="{self.h-1.5}" rx="18" '
              f'fill="{c["paper"]}" stroke="{c["hair"]}" stroke-width="1.5"/>') if frame else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" aria-labelledby="t d">'
                f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
                f'<style>{css}</style>{bg}{body}</svg>')

    def save(self, name, title, desc, frame=True, card=True):
        for theme in THEMES:
            p = OUT / f"{name}-{theme}.svg"
            p.write_bytes(self.render(theme, title, desc, frame).encode("utf-8"))
            if card:
                p = OUT / f"{name}-card-{theme}.svg"
                p.write_bytes(self.render(theme, title, desc, frame, card=True).encode("utf-8"))
        print(f"{name}: {(OUT / f'{name}-light.svg').stat().st_size // 1024} KB")


# ---------------------------------------------------------------- checks
def has_ap(positions, k):
    """True if the set of 1-based positions contains a k-term arithmetic progression."""
    s = set(positions)
    if k <= 1:
        return bool(s)
    for a in s:
        for b in s:
            if b > a:
                d = b - a
                if all(a + i * d in s for i in range(k)):
                    return True
    return False


def check_vdw(word, j, k1, k2):
    """word over {1,2,.}: '1' avoids k1-APs, '2' avoids k2-APs, '.' are <= j singleton colours."""
    ones = [i + 1 for i, ch in enumerate(word) if ch == "1"]
    twos = [i + 1 for i, ch in enumerate(word) if ch == "2"]
    dots = word.count(".")
    assert set(word) <= set("12."), word
    assert dots <= j, (dots, j)
    assert not has_ap(ones, k1), "class 1 has a progression"
    assert not has_ap(twos, k2), "class 2 has a progression"


