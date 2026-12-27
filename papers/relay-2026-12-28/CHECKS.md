# Checking R252–R308

[Reading order](README.md) · [File manifest](COLLECTION-SHA256SUMS.txt) · [Verifier](verify.py) · [Individual archive ledger](R252-R308-checks.txt)

Download the [collection ZIP](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R252-R308.zip) and its [digest](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/Bounded-Observer-R252-R308.zip.sha256). Compare the SHA-256 hash, extract into a fresh directory and run this command from the extracted relay-2026-12-28 folder with Python 3.12 and assertions enabled.

~~~console
python -B -X utf8 verify.py
~~~

The offline verifier checks the collection inventory, local links in the outer pages, the original single-study ZIPs, all 1,651 extracted files and their saved replay records. It runs all 57 study verifiers in portable mode. This uses only the Python standard library. It does not repeat the numerical calculations, compile Lean or launch a browser.

Each study has an interactive page. The saved replays cover four browser widths per study and 435 numerical log comparisons. The 467 supporting Python files include chart builders, modules used by other scripts and repeated sources. Some calculations have both standard and extended logs.

The 57 primary Record.lean files have **1,629 saved declaration reports**. R267 and R268 also carry earlier Lean sources, bringing the count including copies to 1,715. The first count excludes those extra copies. Neither count represents independent physical confirmations or a complete formalization of the papers.

## Repeat a calculation

Choose a study from the [collection guide](README.md), extract its numbered archive separately and follow its Checks.md. From that individual Inside-R directory run the portable inventory and then the numerical replay.

~~~console
python -B -X utf8 verify.py --portable
python -B -X utf8 verify.py
~~~

The second command requires the dependencies listed in the study. Compiler, extended calculation and browser instructions vary. See [R254](Inside-R254/Checks.md), [R267](Inside-R267/Checks.md), [R307](Inside-R307/Checks.md) and [R308](Inside-R308/Checks.md) for examples.

## Edition boundary

The original archives, study folders, digests and replay logs preserve their checked bytes, including local-edition labels. Collection pages outside those folders add navigation and update links. Only the numbered studies are included. Separate supplements are outside this edition. The [R275 summary](Inside-R275/Optical.md) reports a comparison whose underlying separate calculation is outside this download. The research date is 27 December UTC and the directory uses the local publication date of 28 December 2026.
