# Figures

The images on the profile and in each repository's README are built here from the
repositories' own data. Each figure re-checks what it draws before drawing it: the van der
Waerden and Rado certificates against their definitions, the scansion against the program's
output, the chess puzzle against the engine that mined it. If a check fails, nothing is drawn.

1. Clone the repositories into `repos/`, or point `FIG_REPOS` at a folder of clones:
   MathRecords, RadoRecords, GraphRecords, OEISHeadroom, GreekScansion, ChessPuzzleForge,
   Osmium, ClimateMesh and PersonalWebsite (its fonts and the A217058 strip).
2. `python figures.py` writes `out/<name>-light.svg` and `-dark.svg`, plus the text-free
   `-card-` versions used as profile tiles.
3. `python capture.py` takes the screenshots of the live apps (Playwright with Microsoft Edge).
4. The PathTracer tile is that repository's own render:
   `node dist/cli.js render scenes/showcase.json --out shots/pathtracer-1280.png --width 1280 --height 800`.
5. `python assets.py` lays everything out in `final/`.

Each SVG carries subsets of Newsreader, IBM Plex Mono and Noto Serif Greek (SIL Open Font
License); the chess pieces are outlines from DejaVu Sans. Two runs give byte-identical files.
