# Replaying R142

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Walk reports](Trace/RouteTest-log.txt) · [Scalar reports](Probe/ReadingCost-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the seven calculations and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope of the formal work

* [RouteTest](Trace/RouteTest.lean) proves five statements about composing paths, reversing them and deducing equality along arbitrary walks from agreement on bounded loops for reversible state maps. The representatives and distance bounds are supplied.
* [ReadingCost](Probe/ReadingCost.lean) proves eight statements covering scalar quadratic minimizations, the chord and tangent bounds, a numerical aliasing inequality, Boolean order, the final sampling inequality given its estimates, and the algebraic trade-off given a disk constraint.
* [RayRead](Probe/RayRead.lean) proves four supporting steps for the [phase test](Probe/Rays.md), covering the weighted minimum identity, two bounds on radii and a projection identity. [Reports](Probe/RayRead-log.txt)
* The construction of the Hamiltonians, the return-moment and series estimates, the spectral reduction, the Fourier argument and the interpretation are written mathematics. The three Lean files do not formalize the entire physical argument.

## What gets replayed

1. [Relay](Relay/check.txt) compares 336 states generated from the transition rules against the serial reduction. [Readers](Readers/check.txt) covers 1,120 settings with independent motions and the marked square.
2. [Walks](Trace/check.txt) compares integer moments on all 646 connected labelled cases of the specified sizes, nine odd cycles and a complex triangle. [Sampling](Trace/sample.txt) shows the size of the sufficient guarantee. It can be much smaller than floating point resolution relative to a unit return probability.
3. [Probe](Probe/check.txt) checks the energy method on 180 single cycles and another 180 graphs with a further link, with 320 additional phase scans. [Rays](Probe/rays.txt) adds 800 tests with unknown phases and a collision of two perpendicular readings. The [optics calculation](Evidence/check.txt) replays arithmetic on graph coordinates stored in the script. An optional original-PDF comparison is documented in [Evidence](Evidence/README.md).
4. Browser checks use four widths, compare all four square markers, vary time, test normalization, and check the separate phase controls against threshold and error targets. The second panel uses equal spectral weights at angles $b\pm a$, where $a$ is the separation control and $b$ the phase. Thus $\mu=e^{ib}\cos a$. On this square $Y=1.5F$ in the [scan formula](Probe/README.md). The first panel uses the [two frequencies](Readers/README.md) directly.

The browser experiment runs locally without a network connection. The optional PDF comparison needs a separately obtained file. The optical measurements concern path markers. No physical run of the proposed receiver is included.
