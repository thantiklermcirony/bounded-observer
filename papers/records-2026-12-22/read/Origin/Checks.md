[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 33

[Guide](README.md) · [Verifier](../../collection/Origin/verify.py) · [Manifest](../../collection/Origin/SHA256SUMS.txt) · [Prior edition](../Selection/Checks.md)

Extract all 33 folders together. Work inside Origin with Python assertions enabled. The calculations were tested with Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The calculations and viewer work offline. Numerical results are compared to printed precision on the tested installation. Floating point differences are possible elsewhere.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To recompile the new Lean statements use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

Add --previous for recursive verification of earlier chapters. The default checks the cumulative manifest, local links in this chapter, saved Lean reports, seven calculations and 200 numbers on the interactive page. The archive builder compares the previous edition byte for byte. Each manifest excludes itself.

| Replay | Scope |
|---|---|
| [basin.py](../../collection/Origin/basin.py) · [results](../../collection/Origin/basin.txt) | Series and interval margins for the skipped phase and remaining turns. |
| [ceiling.py](../../collection/Origin/ceiling.py) · [results](../../collection/Origin/ceiling.txt) | Rational estimates for the force, amplification, conversion and occupation bounds. |
| [start.py](../../collection/Origin/start.py) · [results](../../collection/Origin/start.txt) | Oscillating-era energy, transfer, initial covariance and shape checks. |
| [kinetic.py](../../collection/Origin/kinetic.py) · [results](../../collection/Origin/kinetic.txt) | Interval margins for the optimum covariance and examples in the force-free limit. |
| [hill.py](../../collection/Origin/hill.py) · [results](../../collection/Origin/hill.txt) | Numerical trial of the tuned branch, including convergence checks. |
| [power.py](../../collection/Origin/power.py) · [results](../../collection/Origin/power.txt) | Slope comparisons, covariance bounds and tracer assumptions using [earlier data and source instructions](../Selection/Multipoles.md). |
| [stream.py](../../collection/Origin/stream.py) · [results](../../collection/Origin/stream.txt) | Direct test of [30 saved weight vectors](../../collection/Origin/stream_duals.txt) against the same sky data. The optional refit overwrites those vectors. |

The [interactive page](../../collection/Origin/index.html) was inspected at desktop and phone width. All 16 combinations of fit tolerance and start, 14 wavelength settings and two quantum comparisons were exercised.

The [24 new Lean reports](../../collection/Origin/Origin-log.txt) bring the cumulative count of recorded dependency statements to 997. The file checks the force identity and gain inequalities, phase and barrier algebra, endpoint optimality, convexity margin, covariance witness, impulse inequality and occupation conversion. It does not formalize the continuous evolution, survey reduction, interval code or physical assumptions. The numerical witnesses are checked in floating point. None of these internal tests constitutes independent observational confirmation.
