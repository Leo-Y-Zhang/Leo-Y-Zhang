"""The figures themselves. Each one re-checks its data before drawing it."""
import json, re, subprocess, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from figs import Fig, REPOS, check_vdw

M = 72
CAP = 22  # caption size in the full (README) figure


def head(f, kicker, title, size=46):
    f.t(M, 92, kicker, 21, "mono", "slate")
    f.t(M, 152, title, size, weight=500)


# ---------------------------------------------------------------- MathRecords
def site_a217058():
    html = (REPOS / "PersonalWebsite" / "index.html").read_text(encoding="utf-8")
    cells = re.findall(r'<i class="(c1|c2|w)" style="--i:\d+"', html)
    return "".join({"c1": "1", "c2": "2", "w": "."}[c] for c in cells)


def mathrecords():
    vdw = REPOS / "MathRecords" / "vdw"
    rows = [
        ("A217058", 12, 3, 4, 57, site_a217058()),
        ("A217005", 19, 3, 3, 52, (vdw / "cert_A217005_n51_witness.txt").read_text().strip()),
        ("A217007", 7, 4, 4, 68, (vdw / "cert_A217007_a7_n67_witness.txt").read_text().strip()),
        ("A217059", 9, 3, 5, 74, (vdw / "cert_A217059_a9_n73.txt").read_text().strip()),
        ("A217236", 4, 4, 5, 84, (vdw / "cert_A217236_a4_n83.txt").read_text().strip()),
    ]
    for a, j, k1, k2, v, w in rows:
        assert len(w) == v - 1, (a, len(w), v)
        check_vdw(w, j, k1, k2)
    f = Fig()
    head(f, "MathRecords", "Five van der Waerden numbers, each with its certificate")
    x0, right = 400, 1280 - M
    pitch = (right - x0) / 83
    y = 206
    for a, j, k1, k2, v, w in rows:
        f.t(M, y + 22, a, 19, "mono", "slate", vis=True)
        f.t(M, y + 54, "", 27, vis=True,
            raw=f'w({j + 2}; 2<tspan baseline-shift="super" font-size="17">{j}</tspan>, {k1}, {k2}) = {v}')
        for i, ch in enumerate(w):
            x = x0 + i * pitch
            if ch == ".":
                f.add(f'<rect x="{x + 1.1:.2f}" y="{y + 6.6}" width="{pitch - 3.4:.2f}" height="46.8" rx="1.6" '
                      f'fill="none" stroke="{{slate}}" stroke-width="1.3"/>')
            else:
                col = "navy" if ch == "1" else "ochre"
                f.add(f'<rect x="{x + 0.5:.2f}" y="{y + 6}" width="{pitch - 2.2:.2f}" height="48" rx="2" fill="{{{col}}}"/>')
        y += 90
    f.vbox = (M - 4, 206, 1280 - M + 4, y - 26)
    ly = y + 22
    f.add(f'<rect x="{M}" y="{ly - 16}" width="15" height="19" rx="2" fill="{{navy}}"/>', vis=False)
    f.t(M + 25, ly, "no progression of the first length", CAP, fill="slate")
    f.add(f'<rect x="{M + 372}" y="{ly - 16}" width="15" height="19" rx="2" fill="{{ochre}}"/>', vis=False)
    f.t(M + 397, ly, "none of the second", CAP, fill="slate")
    f.add(f'<rect x="{M + 598}" y="{ly - 15.4}" width="13.6" height="17.8" rx="1.6" fill="none" '
          f'stroke="{{slate}}" stroke-width="1.3"/>', vis=False)
    f.t(M + 622, ly, "a colour used once", CAP, fill="slate")
    f.t(M, ly + 46, "Each row colours 1 to n−1 with no forbidden progression: a lower bound you can check by hand.",
        CAP, italic=True, fill="slate")
    f.save("mathrecords", "Five certificates for mixed van der Waerden numbers",
           "Five rows of coloured cells, one lower-bound certificate each for OEIS A217058, A217005, "
           "A217007, A217059 and A217236.")


# ---------------------------------------------------------------- GraphRecords
def graphrecords():
    f = Fig()
    head(f, "GraphRecords", "Turn the board 45°, and a bishop moves like a rook")
    n, s = 8, 40
    br, bc = 4, 2
    reach = set()
    for dr, dc in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        r, c = br + dr, bc + dc
        while 0 <= r < n and 0 <= c < n:
            reach.add((r, c)); r += dr; c += dc

    def board(cx, cy, angle):
        g = [f'<g transform="translate({cx},{cy}) rotate({angle})">']
        o = -n * s / 2
        for r in range(n):
            for c in range(n):
                same = (r + c) % 2 == (br + bc) % 2
                g.append(f'<rect x="{o + c * s}" y="{o + r * s}" width="{s}" height="{s}" '
                         f'fill="{{{"sq_dark" if same else "sq_light"}}}"/>')
        g.append(f'<rect x="{o}" y="{o}" width="{n * s}" height="{n * s}" fill="none" stroke="{{hair}}" stroke-width="1.5"/>')

        def ctr(r, c):
            return o + c * s + s / 2, o + r * s + s / 2
        for dr, dc in ((1, 1), (1, -1)):
            r, c = br, bc
            while 0 <= r - dr < n and 0 <= c - dc < n:
                r -= dr; c -= dc
            a = ctr(r, c)
            r, c = br, bc
            while 0 <= r + dr < n and 0 <= c + dc < n:
                r += dr; c += dc
            b = ctr(r, c)
            g.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{{ochre}}" '
                     f'stroke-width="3" stroke-linecap="round"/>')
        for r, c in reach:
            x, y = ctr(r, c)
            g.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{{ochre}}"/>')
        x, y = ctr(br, bc)
        g.append(f'<circle cx="{x}" cy="{y}" r="14" fill="{{navy}}"/><circle cx="{x}" cy="{y}" r="5" fill="{{paper}}"/>')
        g.append("</g>")
        return "".join(g)

    cy = 438
    f.add(board(300, cy, 0))
    f.add(board(965, cy, 45))
    f.add(f'<path d="M 540 {cy} C 590 {cy - 44}, 650 {cy - 44}, 700 {cy}" fill="none" stroke="{{slate}}" '
          f'stroke-width="2.2"/><path d="M 691 {cy - 10} L 701 {cy + 1} L 688 {cy + 5}" fill="none" '
          f'stroke="{{slate}}" stroke-width="2.2" stroke-linejoin="round"/>')
    f.t(620, cy - 52, "45°", 22, "mono", "slate", anchor="middle", vis=True)
    f.t(300, 650, "two diagonals", 21, "mono", "slate", anchor="middle", vis=True)
    f.t(965, 694, "a row and a column", 21, "mono", "slate", anchor="middle", vis=True)
    f.vbox = (100, 200, 1200, 700)
    f.t(M, 746, "Non-attacking bishops become rooks on a diamond-shaped board, counted row by row. "
                "14 new terms, 7 sequences.", CAP, italic=True, fill="slate")
    f.save("graphrecords", "Bishops become rooks when the board is turned 45 degrees",
           "An 8 by 8 board with a bishop and its diagonals, and the same board rotated 45 degrees, "
           "where the diagonals become a row and a column.")


# ---------------------------------------------------------------- OEISHeadroom
def oeisheadroom():
    readme = (REPOS / "OEISHeadroom" / "README.md").read_text(encoding="utf-8")
    rows = re.findall(r"\| \[(A\d+)\]\([^)]*\) \| (\d+) \| \*\*\+(\d+)\*\* \| (\d+) \|", readme)
    pub = json.loads((REPOS / "OEISHeadroom" / "published.json").read_text())["sequences"]
    rows = [(a, int(p), int(nw), int(t)) for a, p, nw, t in rows]
    assert len(rows) == 7 and sum(r[2] for r in rows) == 123 and sum(r[1] for r in rows) == 153
    for a, p, nw, t in rows:
        assert pub[a]["n_terms"] == p and p + nw == t, a
    f = Fig()
    head(f, "OEISHeadroom", "123 new terms for seven sequences that had stalled")
    x0, right = 250, 1280 - M - 92
    pitch = (right - x0) / 50
    y = 200
    for a, p, nw, t in rows:
        f.t(M, y + 32, a, 21, "mono", "ink", vis=True)
        for i in range(t):
            x = x0 + i * pitch
            if i < p:
                f.add(f'<rect x="{x + 1:.2f}" y="{y + 12}" width="{pitch - 4.4:.2f}" height="{pitch - 4.4:.2f}" rx="2.5" '
                      f'fill="none" stroke="{{slate}}" stroke-width="1.4"/>')
            else:
                f.add(f'<rect x="{x + .4:.2f}" y="{y + 11.4}" width="{pitch - 3.2:.2f}" height="{pitch - 3.2:.2f}" '
                      f'rx="2.5" fill="{{ochre}}"/>')
        f.t(1280 - M, y + 32, f"+{nw}", 24, "mono", "ochre", anchor="end", vis=True)
        y += 64
    f.vbox = (M - 4, 200, 1280 - M + 4, y - 14)
    ly = y + 30
    f.add(f'<rect x="{M}" y="{ly - 16}" width="17" height="17" rx="2.5" fill="none" stroke="{{slate}}" stroke-width="1.4"/>', vis=False)
    f.t(M + 28, ly, "published: all 153 recomputed from scratch first", CAP, fill="slate")
    f.add(f'<rect x="{M + 580}" y="{ly - 16}" width="17" height="17" rx="2.5" fill="{{ochre}}"/>', vis=False)
    f.t(M + 608, ly, "new: all 123 now in the OEIS", CAP, fill="slate")
    f.save("oeisheadroom", "Seven OEIS sequences extended by 123 terms",
           "One row per sequence: hollow squares for the terms published before, filled squares for the new terms.")


# ---------------------------------------------------------------- RadoRecords
def rado_ok(col, n):
    """No monochromatic solution of x_1^2 + ... + x_n^2 = z^2 inside 1..N (repetition allowed)."""
    N = len(col)
    for c in set(col):
        S = [i + 1 for i in range(N) if col[i] == c]
        squares = {v * v for v in S}
        lim = N * N
        reach = {0}
        for _ in range(n):
            reach = {r + v * v for r in reach for v in S if r + v * v <= lim}
        if reach & squares:
            return False
    return True


def rado():
    ev = REPOS / "RadoRecords" / "rado" / "evidence"
    best = {}
    for p in ev.glob("*.json"):
        d = json.loads(p.read_text())
        if str(d.get("seq")) != "A250026" or str(d.get("sat")) != "True":
            continue
        n, N = int(d["n"]), int(d["N"])
        if 31 <= n <= 60 and N > best.get(n, (0, ""))[0]:
            best[n] = (N, d["coloring"])
    assert sorted(best) == list(range(31, 61))
    readme = (REPOS / "RadoRecords" / "README.md").read_text(encoding="utf-8")
    for n, (N, col) in best.items():
        assert len(col) == N and rado_ok(col, n), n
        m = re.search(rf"a\({n}\) = (\d+)", readme)
        assert m and int(m.group(1)) == N + 1, (n, N, m and m.group(1))
    f = Fig()
    head(f, "RadoRecords", "Thirty new Rado numbers, and the shape of their witnesses")
    x0 = 190
    maxN = max(N for N, _ in best.values())
    pitch = (1280 - M - 110 - x0) / maxN
    y0, rh = 192, 15.6
    for k, n in enumerate(range(31, 61)):
        N, col = best[n]
        y = y0 + k * rh
        if n % 5 == 1 or n == 60:
            f.t(x0 - 18, y + 12, f"n = {n}", 16, "mono", "slate", anchor="end", vis=True)
        f.add(f'<rect x="{x0:.2f}" y="{y + 1.5:.2f}" width="{N * pitch:.2f}" height="{rh - 4:.2f}" rx="1.5" fill="{{navy}}"/>')
        i = 0
        while i < N:
            if col[i] == col[0]:
                j = i
                while j < N and col[j] == col[0]:
                    j += 1
                f.add(f'<rect x="{x0 + i * pitch:.2f}" y="{y + 1.5:.2f}" width="{(j - i) * pitch - 1.2:.2f}" '
                      f'height="{rh - 4:.2f}" rx="1.5" fill="{{ochre}}"/>')
                i = j
            else:
                i += 1
        f.t(x0 + N * pitch + 14, y + 12, f"{N + 1}", 15, "mono", "slate", vis=True)
    y = y0 + 30 * rh
    f.vbox = (M, y0 - 6, 1280 - M, y + 4)
    f.t(M, y + 42, "", CAP, fill="slate",
        raw='Each row 2-colours 1, …, N with no one-colour solution of x<tspan baseline-shift="sub" font-size="15">1</tspan>'
            '<tspan baseline-shift="super" font-size="15">2</tspan> + … + x<tspan baseline-shift="sub" font-size="15">n</tspan>'
            '<tspan baseline-shift="super" font-size="15">2</tspan> = z<tspan baseline-shift="super" font-size="15">2</tspan>, '
            'so a(n) &gt; N. The number at the end is a(n).')
    f.t(M, y + 78, "27 of the 30 witnesses found are a short run, a long run, and the last number back in the first colour.",
        CAP, italic=True, fill="slate")
    f.save("radorecords", "Witness colourings for A250026 a(31) to a(60)",
           "Thirty horizontal bars, one per term, each a two-colouring of 1 to a(n)-1.")
    shapes = {re.sub(r"(.)\1+", r"\1", col) for _, col in best.values()}
    print("rado run shapes:", shapes)


# ---------------------------------------------------------------- GreekScansion
def greek():
    sys.path.insert(0, str(REPOS / "GreekScansion" / "src"))
    from greekscan.metre import scan
    line = "ἄνδρα μοι ἔννεπε, μοῦσα, πολύτροπον, ὃς μάλα πολλὰ"
    r = scan(line)
    assert r.unique, r.verdict
    rd = r.readings[0]
    sylls = [s.text.strip() for s in rd.syllables]
    # the program normalises to lower case without accents; the one syllable ending a word in sigma is ὃς
    assert [x for x in sylls if x.endswith("σ")] == ["νοσ"], sylls
    sylls = [x[:-1] + "ς" if x.endswith("σ") else x for x in sylls]
    obs = r.plain_weights
    res = [w for foot in rd.pattern for w in foot]
    assert len(sylls) == len(obs) == len(res) and rd.feet == "DDDDD|"
    for o, w in zip(obs, res):
        assert o == "E" or o == w, (o, w)
    f = Fig()
    head(f, "GreekScansion", "Odyssey 1.1, scanned from the sounds alone")
    f.t(640, 258, line, 40, "greek", "ink", anchor="middle", vis=True)
    n = len(sylls)
    x0, x1 = M + 4, 1280 - M - 4
    cw = (x1 - x0) / n
    ytxt, yobs, yres = 350, 440, 534
    f.t(M, yobs - 44, "fixed by the spelling", 18, "mono", "slate", vis=True)
    f.t(M, yres - 44, "forced by the metre", 18, "mono", "slate", vis=True)

    def mark(cx, cy, w, col, width=3.2):
        if w == "H":
            f.add(f'<line x1="{cx - 13}" y1="{cy}" x2="{cx + 13}" y2="{cy}" stroke="{{{col}}}" stroke-width="{width}" stroke-linecap="round"/>')
        elif w == "L":
            f.add(f'<path d="M {cx - 10} {cy - 9} Q {cx - 10} {cy + 7} {cx} {cy + 7} Q {cx + 10} {cy + 7} {cx + 10} {cy - 9}" '
                  f'fill="none" stroke="{{{col}}}" stroke-width="{width}" stroke-linecap="round"/>')
        elif w == "X":  # anceps
            f.add(f'<path d="M {cx - 9} {cy - 9} L {cx + 9} {cy + 9} M {cx + 9} {cy - 9} L {cx - 9} {cy + 9}" '
                  f'stroke="{{{col}}}" stroke-width="{width}" stroke-linecap="round"/>')
        else:
            f.add(f'<rect x="{cx - 17}" y="{cy - 19}" width="34" height="38" rx="6" fill="none" '
                  f'stroke="{{slate}}" stroke-width="1.4" stroke-dasharray="3 3"/>')

    for i, sy in enumerate(sylls):
        cx = x0 + (i + .5) * cw
        f.t(cx, ytxt, sy, 27, "greek", "ink", anchor="middle", vis=True)
        mark(cx, yobs, obs[i], "slate", 2.6)
        w = res[i]
        if i == n - 1 and w == "E":
            w = "X"
        mark(cx, yres, w, "ochre" if obs[i] == "E" else "navy")
    pos = 0
    for foot in rd.pattern[:-1]:
        pos += len(foot)
        x = x0 + pos * cw
        f.add(f'<line x1="{x:.1f}" y1="{yres - 26}" x2="{x:.1f}" y2="{yres + 22}" stroke="{{hair}}" stroke-width="2"/>')
    f.t(640, 612, "dactyl · dactyl · dactyl · dactyl · dactyl · final foot", 20, "mono", "slate", anchor="middle", vis=True)
    f.vbox = (M - 6, 214, 1280 - M + 6, 630)
    f.t(M, 704, "Dashed boxes: syllables the spelling leaves open. Only one hexameter fits the line, so the metre",
        CAP, italic=True, fill="slate")
    f.t(M, 734, "decides them (ochre). When two readings fit, the program says ambiguous instead of guessing.",
        CAP, italic=True, fill="slate")
    f.save("greekscansion", "GreekScansion on Odyssey 1.1",
           "The opening line of the Odyssey split into syllables, with the long and short marks the spelling fixes "
           "and the ones only the metre can decide.")


# ---------------------------------------------------------------- ChessPuzzleForge
DEJAVU = Path(sys.prefix) / "Lib/site-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans.ttf"
GLYPH = {"K": "♔", "Q": "♕", "R": "♖", "B": "♗", "N": "♘", "P": "♙",
         "k": "♚", "q": "♛", "r": "♜", "b": "♝", "n": "♞", "p": "♟"}


def glyph_path(font, ch, x, y, size):
    gs = font.getGlyphSet()
    name = font.getBestCmap()[ord(ch)]
    upm = font["head"].unitsPerEm
    k = size / upm
    pen = SVGPathPen(gs)
    adv = gs[name].width
    tp = TransformPen(pen, (k, 0, 0, -k, x - adv * k / 2, y))
    gs[name].draw(tp)
    return pen.getCommands()


def chess():
    repo = REPOS / "ChessPuzzleForge"
    pgn = repo / "tests" / "data" / "opera_game.pgn"
    out = subprocess.run([sys.executable, "-m", "chesspuzzleforge", "--mine", str(pgn)], cwd=repo,
                         capture_output=True, text=True, check=True).stdout
    puzzles = [json.loads(l) for l in out.splitlines() if l.strip().startswith("{")]
    m2 = [p for p in puzzles if p["goal"] == "mate_in_2"]
    assert len(m2) == 1 and m2[0]["solution"] == ["b3b8"], m2
    fen = m2[0]["fen"]
    assert fen.startswith("4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4 w"), fen
    font = TTFont(str(DEJAVU))
    f = Fig()
    head(f, "ChessPuzzleForge", "Morphy, 1858: the engine proves the queen sacrifice")
    s = 56
    bx, by = 140, 196
    rows = fen.split()[0].split("/")
    for r in range(8):
        for c in range(8):
            light = (r + c) % 2 == 0
            f.add(f'<rect x="{bx + c * s}" y="{by + r * s}" width="{s}" height="{s}" fill="{{{"bl" if light else "bd"}}}"/>')
    f.add(f'<rect x="{bx}" y="{by}" width="{8 * s}" height="{8 * s}" fill="none" stroke="{{hair}}" stroke-width="1.5"/>')
    for i in range(8):
        f.t(bx - 16, by + i * s + s / 2 + 6, str(8 - i), 16, "mono", "slate", anchor="middle", vis=True)
        f.t(bx + i * s + s / 2, by + 8 * s + 24, "abcdefgh"[i], 16, "mono", "slate", anchor="middle", vis=True)

    def sq(name):
        c, r = "abcdefgh".index(name[0]), 8 - int(name[1])
        return bx + c * s + s / 2, by + r * s + s / 2

    def arrow(a, b, col, dash=False):
        (x1, y1), (x2, y2) = sq(a), sq(b)
        import math
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        ex, ey = x2 - ux * 14, y2 - uy * 14
        d = ' stroke-dasharray="7 6"' if dash else ""
        f.add(f'<line x1="{x1 + ux * 12:.1f}" y1="{y1 + uy * 12:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{{{col}}}" '
              f'stroke-width="7" stroke-linecap="round" opacity=".78"{d}/>')
        px, py = -uy, ux
        f.add(f'<path d="M {x2:.1f} {y2:.1f} L {ex - ux * 8 + px * 13:.1f} {ey - uy * 8 + py * 13:.1f} '
              f'L {ex - ux * 8 - px * 13:.1f} {ey - uy * 8 - py * 13:.1f} Z" fill="{{{col}}}" opacity=".9"/>')

    # pieces (paths from DejaVu Sans glyphs): body filled, then outline on top
    for r, row in enumerate(rows):
        c = 0
        for ch in row:
            if ch.isdigit():
                c += int(ch); continue
            x, y = bx + c * s + s / 2, by + r * s + s * 0.80
            solid = glyph_path(font, GLYPH[ch.lower()], x, y, s * 0.86)
            if ch.isupper():
                f.add(f'<path d="{solid}" fill="#FBFBF8"/>')
                f.add(f'<path d="{glyph_path(font, GLYPH[ch], x, y, s * 0.86)}" fill="#141A26"/>')
            else:
                f.add(f'<path d="{solid}" fill="#141A26"/>')
            c += 1
    arrow("b3", "b8", "ochre")
    arrow("d7", "b8", "slate", dash=True)
    arrow("d1", "d8", "navy")
    tx = 700
    f.t(tx, 250, "Mined from the game itself", 20, "mono", "slate", vis=True)
    moves = [("16.", "Qb8+!", "ochre", "the queen is given away"),
             ("16…", "Nxb8", "slate", "forced: the only legal reply"),
             ("17.", "Rd8#", "navy", "checkmate")]
    yy = 320
    for num, mv, col, note in moves:
        f.t(tx, yy, num, 26, "mono", "slate", vis=True)
        f.t(tx + 74, yy, mv, 34, "serif", col, weight=500, vis=True)
        f.t(tx + 74, yy + 32, note, 20, italic=True, fill="slate", vis=True)
        yy += 92
    f.t(tx, 600, "verified mate in two", 20, "mono", "ochre", vis=True)
    f.vbox = (110, 190, 1210, by + 8 * s + 34)
    f.t(M, 744, "ChessPuzzleForge replays real games and keeps a puzzle only when its own engine proves the solution.",
        CAP, italic=True, fill="slate")
    f.save("chesspuzzleforge", "Morphy's Opera Game queen sacrifice, mined and proved as mate in two",
           "A chess diagram after 15...Nxd7: arrows for Qb8+, Nxb8 and Rd8 mate.")




# ---------------------------------------------------------------- profile header
def hero():
    w = site_a217058()
    check_vdw(w, 12, 3, 4)
    assert len(w) == 56
    f = Fig(1280, 400)
    f.css.append("@keyframes gl{0%,100%{opacity:0}4%{opacity:.42}9%{opacity:0}}"
                 ".g{opacity:0;animation:gl 10s ease-in-out infinite}"
                 "@media (prefers-reduced-motion:reduce){.g{animation:none}}")
    f.t(72, 142, "Leo Y. Zhang", 88, weight=500)
    f.t(74, 196, "Combinatorics, game engines and software that checks its own answers.", 30, italic=True, fill="slate")
    x0, x1, y = 74, 1206, 246
    pitch = (x1 - x0) / 56
    for i, ch in enumerate(w):
        x = x0 + i * pitch
        if ch == ".":
            f.add(f'<rect x="{x + 1.6:.2f}" y="{y + 1.1}" width="{pitch - 6.2:.2f}" height="49.8" rx="2.4" fill="none" '
                  f'stroke="{{slate}}" stroke-width="1.6"/>')
        else:
            f.add(f'<rect x="{x + .8:.2f}" y="{y}" width="{pitch - 4.6:.2f}" height="52" rx="3" '
                  f'fill="{{{"navy" if ch == "1" else "ochre"}}}"/>')
        f.add(f'<rect class="g" style="animation-delay:{1.2 + i * 0.045:.3f}s" x="{x + .8:.2f}" y="{y}" '
              f'width="{pitch - 4.6:.2f}" height="52" rx="3" fill="{{paper}}"/>')
    f.t(74, 340, "", 18, "mono", "slate",
        raw='w(14; 2<tspan baseline-shift="super" font-size="12">12</tspan>, 3, 4) &gt; 56 · '
            'the lower-bound certificate for OEIS A217058, checkable by hand')
    f.save("hero", "Leo Y. Zhang", "Combinatorics, game engines and software that checks its own answers. "
           "Below the name, a strip of 56 coloured cells: the certificate for OEIS A217058.", card=False)


if __name__ == "__main__":
    which = sys.argv[1:] or ["mathrecords", "graphrecords", "oeisheadroom", "rado", "greek", "chess", "hero"]
    for w in which:
        globals()[w]()
