# R528 proof inventory and replay

[Reader guide](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt)

**Scope.** Four modules with 30 statements, comprising 28 additions and two optimization statements carried over from R527. All are parts of the arguments. None is a machine certification of a physical system.

| Module | Count | Coverage |
|---|---:|---|
| [Triangle](Triangle.lean) | 10 | Noncommutative sum identity in any ring given three involutions. Residual algebra, reverse-triangle consequences, substitution, weighted optimization and finite-ensemble bound. R527 factor and optimum are repeated. Includes the signal-splitting algebra. |
| [Read](Read.lean) | 7 | Spectral scalar bounds, trace comparison in an eigenbasis, error algebra, finite Cauchy–Schwarz estimate, quadratic certificate and zero-deficit implication. |
| [Hidden](Hidden.lean) | 7 | Hidden-pair example given its alignments and masses, quadratic relation, failure of a linear bound, role sharing and correlation arithmetic. |
| [Archive](Archive.lean) | 6 | Exact finite count from a classical decoder, entropy identities and redundancy aggregation given the information inequalities, reference energy arithmetic and two exact identities for the asymptotic example. |

**Still on paper.** The operational reduction, dilation, operator inequalities from spectral calculus, ensemble and discrimination arguments, sharp asymptotic proof, memory decomposition, statistical model and quantum information and thermodynamic inputs are not verified end to end in Lean. In particular the classical count in Archive.seats requires a decoder on a finite alphabet. The orthogonal-support reduction to that count is on paper. The analytic estimates with rational certificates in Pure use independent Python arithmetic.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. The source modules import Mathlib. They do not assume a founding physical law.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control changes Hidden.loss by replacing the factor 2 by 3. The comparator must reject the mismatched statement.

## Calculations

| Code | Transcript | Coverage |
|---|---|---|
| [operator_check](operator_check.py) | [results](operator_check.txt) | 1,800 complex finite laboratories, operator identities and trace estimates |
| [examples](examples.py) | [results](examples.txt) | 12 local assignments matching nine correlations, 796 blind constructions plus fair checks, 201 examples with changing pairs |
| [entangled](entangled.py) | [results](entangled.txt) | 240 extra laboratory comparisons and an explicit blind strategy |
| [pure](pure.py) | [results](pure.txt) | Rational bounds, 3,000 pure cases, 1,000 mixed cases and 500 operator tests |
| [coupling](coupling.py) | [results](coupling.txt) | 960 rectangular contraction completions |
| [sharp](sharp.py) | [results](sharp.txt) | 12 approach-to-limit measurements calculated from matrices |
| [trial](trial.py) | [results](trial.txt) | Prospective binomial tails, trace and square-root bounds and storage counts |

The random checks use deterministic seeds and finite precision. The operator script treats zero eigenvalues as positive signs when completing a reflection and checks roundoff before clamping tiny negative deficits. A zero outcome from a generic sign function would break the squared identity. No laboratory experiment was performed.
