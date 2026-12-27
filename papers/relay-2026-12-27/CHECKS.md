# Checking the R237–R251 collection

[Reading order](README.md) · [Collection manifest](COLLECTION-SHA256SUMS.txt) · [Verifier](verify.py) · [Lean index](https://github.com/thantiklermcirony/bounded-observer/blob/main/proofs/relay237.md)

## Verify the complete download

Download the [collection ZIP](https://github.com/thantiklermcirony/bounded-observer/raw/main/papers/Bounded-Observer-R237-R251.zip) and [SHA-256 digest](https://github.com/thantiklermcirony/bounded-observer/raw/main/papers/Bounded-Observer-R237-R251.zip.sha256). Compare the digest before extracting into a fresh folder. From the extracted `relay-2026-12-27` directory run this command with Python 3.12 and assertions enabled.

~~~console
python -B -X utf8 verify.py
~~~

The collection check runs offline with the standard library. It validates the collection manifest, relative links in these outer guides, checksums and ZIP integrity. It compares the original study archives against all **401 files** in the fifteen study directories. It checks each archive hash against the saved replay header and runs all fifteen study verifiers in portable mode. Unexpected files outside Python caches fail the inventory.

Each study includes one interactive page and one Lean source. The saved logs cover **343 Lean declaration reports** and **98 calculation scripts** in total. These counts describe the checked artifacts. Related studies may repeat mathematical steps. The logs record four browser widths per study. Portable mode inspects saved evidence without running a browser, rebuilding Lean or recalculating the numerical results.

## Recompute a study

Choose a numbered guide from the [reading order](README.md). Extract its individual ZIP into a fresh folder, then read the study’s `Checks.md`. For example, from `Inside-R251` the commands below run the portable check followed by the numerical replay.

~~~console
python -B -X utf8 verify.py --portable
python -B -X utf8 verify.py
~~~

The numerical, Lean and browser runs use additional dependencies. See [R245](Inside-R245/Checks.md) for the detector paper, [R250](Inside-R250/Checks.md) for the hidden-space certificate and [R251](Inside-R251/Checks.md) for the final ring calculations. The study guides explain which steps Lean covers. Physical premises and complete analytical arguments require separate review.

## What changed in the collection

The original single-study ZIPs, their digests, all extracted study files and replay logs retain their checked bytes. The introductory pages outside those folders have collection navigation, public edition labels and links to the preceding release. References to AI review identify the kind of review available.

Two earlier review packages are preserved for comparison. Their original introductory pages may use older links. The collection verifier also compares their enclosed study files, individual ZIPs, digests and replay logs against this edition.

- [R237–R244](Bounded-Observer-R237-R244.zip) · [Digest](Bounded-Observer-R237-R244.zip.sha256) · [Current guide](R237-R244.md)
- [R245–R246](Bounded-Observer-R245-R246.zip) · [Digest](Bounded-Observer-R245-R246.zip.sha256) · [Current guide](R245-R246.md)
