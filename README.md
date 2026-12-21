<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Leo Y. Zhang. Combinatorics, game engines and software that checks its own answers. Below the name, the 56-cell certificate for OEIS A217058." src="assets/hero-light.svg" width="100%">
</picture>

Most of what is here started from combinatorics, chess, Scrabble or Classical Greek. The thread
through all of it is software that shows its working: a new value ships with a certificate you
can check by hand, a proof ships with a checker that does not take the solver's word for it, and
a puzzle is kept only when an engine has proved its answer.

**174** terms accepted into the [OEIS](https://oeis.org) across **21** sequences ·
**3** pull requests merged into [hflow](https://github.com/Hebbian-Robotics/hflow/pulls?q=is%3Apr+author%3ALeo-Y-Zhang+is%3Amerged) (Hebbian Robotics, YC S26) ·
a Lean 4 soundness proof, [preprint aiXiv:2610.03288](https://aixiv.online/abs/2610.03288)

## Mathematics and proof

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/MathRecords"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/mathrecords-dark.svg"><img alt="Five certificate colourings for mixed van der Waerden numbers" src="assets/mathrecords-light.svg" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/MathRecords">MathRecords</a></b><br>
Five mixed van der Waerden numbers, derived independently and now in the OEIS: a hand-checkable colouring for each lower bound, DRAT proofs for each upper bound.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/Refute"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/refute-dark.webp"><img alt="Refute in the browser, showing VERIFIED for a published proof" src="assets/refute-light.webp" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/Refute">Refute</a></b> · <a href="https://leo-y-zhang.github.io/Refute/">try it</a><br>
A DRAT and LRAT proof checker in Rust with no dependencies, also built as a 73 KB WebAssembly page that checks proofs without uploading them.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/GraphRecords"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/graphrecords-dark.svg"><img alt="A bishop's diagonals become a row and a column when the board turns 45 degrees" src="assets/graphrecords-light.svg" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/GraphRecords">GraphRecords</a></b><br>
Turn the board 45 degrees and bishops become rooks, so counting becomes a dynamic programme: fourteen new terms in seven OEIS sequences.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/OEISHeadroom"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/oeisheadroom-dark.svg"><img alt="Seven sequences, published terms hollow, new terms filled" src="assets/oeisheadroom-light.svg" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/OEISHeadroom">OEISHeadroom</a></b><br>
Finds OEIS sequences that stopped because a brute force got slow, and extends them: 123 new terms, after reproducing all 153 published ones.
</td>
</tr>
</table>

Also: [RadoRecords](https://github.com/Leo-Y-Zhang/RadoRecords), thirty new terms of A250026 ·
[Ratified](https://github.com/Leo-Y-Zhang/Ratified), the RUP and RAT rules proved sound in Lean 4 ·
[DiscrepancyRecords](https://github.com/Leo-Y-Zhang/DiscrepancyRecords), Erdős problem #176 (A398541) ·
[PalindromicVDW](https://github.com/Leo-Y-Zhang/PalindromicVDW) ·
[CycleRamsey](https://github.com/Leo-Y-Zhang/CycleRamsey)

## Games and language

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/TilefishDev/TileFish"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tilefish-dark.webp"><img alt="Tilefish in the browser: a board, a rack and the move list" src="assets/tilefish-light.webp" width="100%"></picture></a>
<br><b><a href="https://github.com/TilefishDev/TileFish">Tilefish</a></b> · <a href="https://tilefishdev.github.io/TileFish/">play it</a><br>
A Scrabble engine in one C++ file that runs in the browser: Monte Carlo simulation, exact endgames, tournament lexicons and a daily puzzle.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/ChessPuzzleForge"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/chesspuzzleforge-dark.svg"><img alt="Morphy's Opera Game: Qb8+, Nxb8, Rd8 mate" src="assets/chesspuzzleforge-light.svg" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/ChessPuzzleForge">ChessPuzzleForge</a></b><br>
Generates chess puzzles and mines them from real games, keeping one only when its own engine proves the answer.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/GreekScansion"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/greekscansion-dark.svg"><img alt="Odyssey 1.1 scanned syllable by syllable" src="assets/greekscansion-light.svg" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/GreekScansion">GreekScansion</a></b><br>
Scans Greek hexameter from the sounds alone, and says "ambiguous" instead of guessing when the metre does not decide.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/GuessTheElo"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/guesstheelo-dark.webp"><img alt="Guess the Elo start screen" src="assets/guesstheelo-light.webp" width="100%"></picture></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/GuessTheElo">Guess the Elo</a></b> · <a href="https://leo-y-zhang.github.io/GuessTheElo/">play it</a><br>
Replays a real rated Lichess game with the players' real clocks; guess their rating and try to beat the model.
</td>
</tr>
</table>

## Systems

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/Osmium"><img alt="The Osmium shell after a crashed user program" src="assets/osmium.webp" width="100%"></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/Osmium">Osmium</a></b><br>
A small x86-64 operating system in Rust: preemptive multitasking, and user programs in ring 3 with their own address spaces.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/PathTracer"><img alt="Metal and glass spheres on a checkerboard, rendered by PathTracer" src="assets/pathtracer.webp" width="100%"></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/PathTracer">PathTracer</a></b><br>
A Monte Carlo path tracer in TypeScript with no runtime dependencies, whose tests check the physics. The image is its own render.
</td>
</tr>
</table>

Also: [Splitbrain](https://github.com/Leo-Y-Zhang/Splitbrain), partitions a real cluster and checks the history for linearizability ·
[HartBeat](https://github.com/Leo-Y-Zhang/HartBeat), a RISC-V interpreter in Rust ·
[DeterministicRaft](https://github.com/Leo-Y-Zhang/DeterministicRaft) ·
[QuantumCompiler](https://github.com/Leo-Y-Zhang/QuantumCompiler) ·
[MeltSim](https://github.com/Leo-Y-Zhang/MeltSim)

## Testing and measurement

- **[SuiteAudit](https://github.com/Leo-Y-Zhang/SuiteAudit)** finds tests that cannot fail. On [PyPI](https://pypi.org/project/suiteaudit/) and the [GitHub Marketplace](https://github.com/marketplace/actions/suiteaudit).
- **[PromptInjectionLab](https://github.com/Leo-Y-Zhang/PromptInjectionLab)** is a registered study of four free prompt-injection detectors: hiding an attack in a short document cut one detector's rate from 91% to 39%.
- **[EvalAssay](https://github.com/Leo-Y-Zhang/EvalAssay)** splits a benchmark score into ability and known artefacts. On MMLU, always picking the longest option scores 3.3 points above chance.

## Teams and competitions

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/ClimateMesh"><img alt="ClimateMesh live risk map of London during a flood scenario" src="assets/climatemesh.webp" width="100%"></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/ClimateMesh">ClimateMesh</a></b> · PA Raspberry Pi Competition 2026–27<br>
Led the software for a team of two: twenty nodes across London scoring flood and heat risk in real time on one Raspberry Pi, tested on recorded storms, with 807 automated tests.
</td>
<td width="50%" valign="top">
<a href="https://github.com/Leo-Y-Zhang/EndeavourRacing"><img alt="The Endeavour Racing website" src="assets/endeavour.webp" width="100%"></a>
<br><b><a href="https://github.com/Leo-Y-Zhang/EndeavourRacing">Endeavour Racing</a></b> · STEM Racing 2025–26<br>
Project Manager: 1st place and Best Engineered Car at the regional finals, then Best Portfolios at the UK National Finals (Development Class). Built the team's website, a lap-time game and a project dashboard.
</td>
</tr>
</table>

- **British Algorithmic Olympiad**: Gold (2026).
- **FIRST Tech Challenge 2024–25**: coder and engineer on Team Euclid's competition robot, which qualified for the UK Nationals.
- **Wharton Global High School Investment Competition 2026–27**: Portfolio Manager and quantitative lead; final report submitted in December 2026.
- **National Cipher Challenge 2026**: built [CipherTool](https://github.com/Leo-Y-Zhang/CipherTool), a classical-cipher toolkit with an English language model.
- **UK Mathematics Trust**: Intermediate Mathematical Challenge Gold (2023, qualified for the Grey Kangaroo); Senior Mathematical Challenge Silver (2025).
- **British Physics Olympiad**: Intermediate Physics Challenge Silver (2026).
- **National Latin Exam**: Maxima Cum Laude and Silver Medal (2026).

## How this was made

Most of the code in these repositories was written with AI coding tools
(Claude and Codex). The OEIS terms were reviewed by the OEIS editors before
they were accepted. My part was choosing the projects, directing the work
and deciding what was published.

[Website](https://leo-y-zhang.github.io/PersonalWebsite/) · [ORCID](https://orcid.org/0009-0008-1145-7969)
