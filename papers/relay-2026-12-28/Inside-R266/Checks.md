# Reproduce R266

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R266. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R266/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs nine calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Script | What is checked | Log |
|---|---|---|
| [stay.py](stay.py) | Free spectra, parity and coherent packets | [stay.txt](stay.txt) |
| [beat.py](beat.py) | First contact for a split scattering angle | [beat.txt](beat.txt) |
| [contact.py](contact.py) | Single active clock, two choices of detector | [contact.txt](contact.txt) |
| [twin.py](twin.py) | All four joint clock outcomes and scaled moments | [twin.txt](twin.txt) |
| [implementation.py](implementation.py) | Equal spectra and opposite first-tick X readings | [implementation.txt](implementation.txt) |
| [scale.py](scale.py) | Rest and mirror tolerances, longer-range example | [scale.txt](scale.txt) |
| [three.py](three.py) | A common generator transferred between three carriers | [three.txt](three.txt) |
| [meet.py](meet.py) | Earlier reference kernel | [meet.txt](meet.txt) |
| [archive.py](archive.py) | Earlier finite storage example | [archive.txt](archive.txt) |

The direct site evolutions and limiting integrals are separate calculations. The small direct complex simulations check the parity shortcuts. The browser check compares joint masses with the saved run, the three readings with a separate expression and the filtering controls with the predicted coincidence fraction. Finite agreement is no proof of an asymptotic result.

## Formal scope

[Record.lean](Record.lean) contains 29 statements with a [dependency listing](Record-log.txt). They include the rest sign classification, mirror cancellation, comparison of distinct speed scales, derivative identities after clearing denominators, lift addition formulas, conditional mass arithmetic, rate versus encounter coefficient, the interval identity, the strict secant gap at every integral power from two onwards, the resulting three-carrier coefficient cancellation and the two-carrier counterexample identity.

The existence of analytic charts and power series, derivation of the spectral measures and projectors, recurrence, limiting integrals, detector dynamics and identification of a physical apparatus remain outside this Lean file. The finite-sample count in Lean is arithmetic only. The finite interpolation and stability arguments include paper steps.

## Provenance

[Meet](Meet.md) and [Archive](Archive.md) reproduce the R263 baseline with local navigation. The latter detector handles the unperturbed coincidence experiment. The R266 widened measurement is defined by projection with fresh orthogonal storage. [Contact](Contact.md) cites the operator renewal framework. [Beat](Beat.md) distinguishes the comparison from earlier work on Dirac quantum walks. No priority claim or independent experimental validation is made.
