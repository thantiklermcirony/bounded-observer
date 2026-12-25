# Reproducing R179

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all seven transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [ReturnLaw.lean](ReturnLaw.lean) with warnings treated as errors. It matches the [17 dependency reports](ReturnLaw-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Formal statements | Meaning |
|---|---|
| invertSamples | An arbitrary finite exponential sum with distinct nodes is fixed by the initial samples. The statement uses zero difference weights as the conclusion. |
| earlier, periods | A finite signed list of periods with zero counts at every candidate's first positive occurrence is zero. This includes overlapping harmonics. |
| positiveSlope, recoverCoupling, shapeFactor, collisionExample | Recovering a coupling, the Gaussian return factor after elementary trigonometric substitution and the explicit harmonic example. |
| curvature, foldBound, twoVelocities | Rational inverse-inertia bound, a global slope inequality and the factorization exhibiting equal-energy branches. |
| matchedProducts, differentJointMoment | Arbitrary sums over the products agree in the two assignments, while an explicit mixed moment differs. |
| slowResult, exchangeStatic, exchangeFeedback, antiChance, gateDecision | Numerical separation margins given the analytical hypotheses of the visible tests. |

The formal file does not include the Hamiltonian domain arguments, Gaussian evolution, complex continuation, experiment preparation or the gravity equation. Those are written arguments. The scripts verify selected estimates, and the probability claims depend on the stated model.

## Replays

| Paper | Code | Transcript |
|---|---|---|
| [Legendre](Legendre.md) | [legendre.py](legendre.py) | [Folds, bounds and dispersion](legendre.txt) |
| [Spectrum](Spectrum.md) | [spectrum.py](spectrum.py) | [Rational reconstructions and finite pulse](spectrum.txt) |
| [Exchange](Exchange.md) | [exchange.py](exchange.py) | [Packet, phase and expansion bounds](exchange.txt) |
| [Purity](Purity.md) | [purity.py](purity.py) | [Two independent copies](purity.txt) |
| [Resonance](Resonance.md) | [resonance.py](resonance.py) | [Operator column bounds](resonance.txt) |
| [Pairing](Pairing.md) | [pairing.py](pairing.py) | [Reassigned modes and position gate](pairing.txt) |
| [Gravity](Gravity.md) | [gravity.py](gravity.py) | [Expanding trajectories and feedback](gravity.txt) |

The spectrum reconstruction replay uses rational cosine nodes, integer wave numbers, polynomial interpolation and a known finite factor dictionary. This is an exact check on examples. It does not implement a stable inversion of arbitrary noisy continuous data. The final one-mode rows in the same script use a finite Hermite basis and numerical quadrature. The analytical one-pulse lower bound is independent of that truncation.

Browser replay requires Python Playwright and a compatible Chromium executable. It compares assignment lines, displayed curves against separate formulas, plotted positions, timing boundaries, links, buttons and keyboard controls at 320, 390, 768 and 1200 pixels. There are 352 plotted settings at each width.

All results concern mathematical models. No new observations were collected.
