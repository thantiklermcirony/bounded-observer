# Checking the single-reference experiment

[Argument](README.md) · [Lean file](SharedTrace.lean) · [Dependency report](SharedTrace-log.txt) · [Simulation](trace_test.py) · [Results](trace_test.txt) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

From an unmodified extraction, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
```

The portable check uses standard Python and checks file hashes, relative links and saved theorem reports. The second command adds a numerical replay. The last also compiles the Lean file. The reference run used Python 3.12.14, NumPy 2.3.5, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on the import path.

Nine Lean steps cover the derivation bracket, two elementary ring identities, recovery of a tagged coefficient, transport of relative signs, cancellation, subtraction and a common sign for equal squares and products. The measurement reduction, identification theorem and experimental interpretation are written arguments.

The script checks 1,074 Pauli entries from all target strings on up to four sites. It tests the analytic calibration rule on 59,049 five-site signed graphs and a transport path through an odd term. These are checks of products after they have been isolated. The calculation also tests local matrix units, simulates 90 direct trace comparisons including independent group flips, reproduces the two-spin probabilities to floating-point tolerance and checks the binomial limits by exact rational arithmetic. It does not estimate high derivatives in noise or simulate every path used in the general proof. The data are synthetic.
