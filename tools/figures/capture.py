"""Screenshots of the live apps, light and dark, in the state worth showing.

Writes shots/<name>-<light|dark>.png. Needs Playwright with Microsoft Edge.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SHOTS = ROOT / "shots"
SITE = "https://leo-y-zhang.github.io"


def tilefish(pg):
    pg.goto(f"{SITE}/TileFish/", wait_until="networkidle"); pg.wait_for_timeout(1500)
    pg.get_by_text("Daily puzzle").first.click(); pg.wait_for_timeout(2500)


def plain(path):
    def go(pg):
        pg.goto(f"{SITE}/{path}", wait_until="networkidle"); pg.wait_for_timeout(2500)
    return go


def refute(pg, out):
    """The bundled A217058 example checked, cropped from the examples heading to the result."""
    pg.goto(f"{SITE}/Refute/", wait_until="networkidle")
    pg.get_by_role("button", name="A published result").click(); pg.wait_for_timeout(600)
    pg.get_by_role("button", name="Check", exact=True).click()
    pg.wait_for_function("document.body.innerText.includes('VERIFIED')", timeout=60000)
    pg.wait_for_timeout(1200)
    top = pg.get_by_text("Start with an example").first.evaluate(
        "e => e.getBoundingClientRect().y + scrollY")
    box = pg.get_by_text("Every step was checked").first.evaluate(
        "e => { let n = e; while (n && n.getBoundingClientRect().height < 150) n = n.parentElement;"
        " const r = n.getBoundingClientRect(); return {y: r.y + scrollY, h: r.height, x: r.x, w: r.width}; }")
    x0, x1 = box["x"] - 28, box["x"] + box["w"] + 28
    y0, y1 = top - 28, box["y"] + box["h"] + 28
    pg.screenshot(path=str(out), full_page=True, clip={"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0})


PAGES = {  # name: (viewport width, device scale, action)
    "tilefish": (1440, 1, tilefish),
    "guesstheelo": (1440, 1, plain("GuessTheElo/")),
    "endeavour-website": (1440, 1, plain("EndeavourRacing/website/")),
    "endeavour-mission": (1440, 1, plain("EndeavourRacing/mission-control/")),
    "endeavour-lap": (1440, 1, plain("EndeavourRacing/precision-lap/")),
    "refute-crop": (760, 2, None),
}

if __name__ == "__main__":
    SHOTS.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        for name, (w, dpr, act) in PAGES.items():
            for scheme in ("light", "dark"):
                ctx = b.new_context(viewport={"width": w, "height": 900}, device_scale_factor=dpr, color_scheme=scheme)
                pg = ctx.new_page()
                out = SHOTS / f"{name}-{scheme}.png"
                if name == "refute-crop":
                    refute(pg, out)
                else:
                    act(pg)
                    pg.screenshot(path=str(out))
                print(name, scheme)
                ctx.close()
        b.close()
