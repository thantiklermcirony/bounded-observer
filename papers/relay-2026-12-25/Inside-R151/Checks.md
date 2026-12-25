# Replaying R151

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Mirror-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Mirror.lean](Mirror.lean) has 25 statements. **Mirror.fromImpacts** takes the actual momentum and energy equalities at four reflections for each tested extra state, a cross product of impulse magnitudes and independence of three anchors. It derives one translated square law over that set. Other results cover individual collision feasibility, rectangular factorization, interpolation, the second speed contradiction, positive branch on ordered anchors, single-state inversion, phase factors and a residual bound. The formal result does not infer the empirical cross product or check a scattering experiment.

**Written proofs still require independent review.** These include the physical identification and coverage of the states, the two multidimensional arguments, clock interpretation, scattering theory, finite support approximation and the general error extremum. Numerical and symbolic checks do not promote those arguments to formal theorems.

| Investigation | Calculation | Transcript |
|---|---|---|
| [Measured gain comparison](README.md) and [four directions](Four.md) | [Two example shells, competing laws, translated lines](check.py) | [Output](check.txt) |
| [Many directions](Many.md) and the four-direction proof | [Selected symbolic identities, triangular counts](geometry.py) | [Output](geometry.txt) |
| [Moving cavity](Balance.md) | [Exact collisions](balance.py) | [Output](balance.txt) |
| [Single contact](Quantum.md) | [Jacobian, matrix and integral checks](quantum.py) | [Output](quantum.txt) |
| [Band reflection](Band.md) | [Analytical channel matrix and finite window quadrature](band.py) | [Output](band.txt) |
| [Timing errors](Margin.md) | [Polynomial coefficients and adversarial schedules](margin.py) | [Output](margin.txt) |
| [Energy accounting](Spectra.md) | [Published measurement transcription and interval calculation](spectra.py) | [Output](spectra.txt) |

The [interactive page](index.html) uses the shell and the three-axis counterexample, then displays rounded energy tolerances from the last calculation. It contains no experimental control software. The timing example is a follow-up to R150 with its input values restated. No earlier working tree is required.

The numerical replay uses NumPy, SciPy and SymPy. The portable check needs only the Python standard library. Do not run with Python optimizations that remove assertions. The browser check additionally needs Playwright and a Chromium executable. No scripts need a network connection once dependencies are available.
