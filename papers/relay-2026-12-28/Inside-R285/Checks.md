# Reproduce R285

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R285. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal) with dependencies present for the Lean replay. Keep the sibling one-law formal project in its original relative position in the repository. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R285/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs twelve calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Source | Output | What was checked |
|---|---|---|
| [width.py](width.py) | [Results](width.txt) | Cut restriction, stationary floor and band reader. Six small streaming checks and larger estimates |
| [frontier.py](frontier.py) | [Results](frontier.txt) | Exact width-zero frontier over 87,380 enumerated words and integer thresholds. Positive-width lower estimates use floating point |
| [counted.py](counted.py) | [Results](counted.txt) | Rational quantile couplings, conditional path ratios and the two bit updates |
| [schedule.py](schedule.py) | [Results](schedule.txt) | Integer width and length examples, finite cover and clearing certificates |
| [rotate.py](rotate.py) | [Results](rotate.txt) | Conserving rotations, 256-column small instrument and nine sampled 608-release ideal records |
| [band.py](band.py) | [Results](band.txt) | Exact collective and centered deadlines with placement and direct path enumeration |
| [exact.py](exact.py) | [Results](exact.txt) | Full binary measurement, commutant and compression matrices at small sizes |
| [hardware.py](hardware.py) | [Results](hardware.txt) | Programmed fermion merge and transient clock operations |
| [strong.py](strong.py) | [Results](strong.txt) | Separate one-unit design with a running average and final balancing |
| [clever.py](clever.py) | [Results](clever.txt) | Earlier general design with rank selection, lagged average and repeated windows |
| [router.py](router.py) | [Results](router.txt) | Earlier sine-weighted transport in the opposite direction, testing couplings and transcripts |
| [erase.py](erase.py) | [Results](erase.txt) | Earlier terminal chunk tests and conditional repetition arithmetic |

The last four scripts preserve alternative routes. The counted construction supersedes their larger schedules in the worked example. The sine and chunk scripts are component tests. Their repetition calculation assumes a per-window guarantee and is not evidence for the main guarantee. The main proof uses neither script.

[chart.py](chart.py) regenerates the page values from the underlying count programs. Width-one lower estimates on the page combine the exact unrestricted threshold with rounded-up analytic estimates using floating point. The browser pass checks the embedded data and all displayed settings including responsive layout. The page is a static local HTML file and needs no network.

## Formal coverage

[Record.lean](Record.lean) gives 35 selected statements. The [dependency report](Record-log.txt) is checked against the source. It covers cut arithmetic and a row identity, the order-two sum and quantile steps, a covering argument, weighted transport, the Pascal identities, scalar clearing bounds, the complex comparison inequality, the missed-mass calculation, width-zero cost identities, error inequalities and the five exact integer comparisons for the 608-contact schedule. The last certificate uses the kernel on the reduced recurrence. To inspect it search for example608. The recurrence-to-walk interpretation is on paper.

The complete quantum instruments, support argument, spectral asymptotics, path induction and resource optimality are written proofs. Neither compilation nor numerical replay verifies those proofs in full. No independent physical data enter this archive. The companion R284 archive has SHA-256 9af7f8eaf1f67572f1f95e5ecbffaafa267d6f3316aa028b80bfc68ef45c0848. This study re-establishes the counts it needs and runs independently.
