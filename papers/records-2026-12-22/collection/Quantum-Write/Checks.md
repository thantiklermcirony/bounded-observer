# Reproduce chapter 27

[Guide](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt) · [Earlier requirements](../Local-Record/Checks.md)

Keep the 27 folders together when extracting the archive. Start in Quantum-Write with Python assertions enabled. The test environment uses Python 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

Use Lean 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path to recompile the [formal file](QuantumWrite.lean).

    python -B verify.py --lean

Optional recursive replay needs several gigabytes for older simulations.

    python -B verify.py --lean --previous

The default verifier checks the manifest, local link targets, Lean dependency entries, eight calculation outputs and all 16,520 numbers embedded in the [interactive comparison](index.html). Printed floating point results are compared exactly. Platform differences may require checking the last digits. Packaging also compares the earlier 865 files byte for byte against Bounded-Observer-Local-Record.zip with SHA-256 d6698e56bb935db36689c461cfe302558b5c3fa5d9ffaac2e5eed1429e62408a. The earlier chapters are checked by content unless the recursive option is used.

| Program and output | Scope |
|---|---|
| [selection.py](selection.py) · [results](selection.txt) | Rational margins, monotone numerical integration of crossing time and an independent integration of the coupled geodesic equations. The printed half gap describes quadrature error before roundoff. |
| [marks.py](marks.py) · [results](marks.txt) | Six-interval rational lower bound, timing tolerance, 1,200 comparisons of final and intermediate times, displacements and the inverse profile formula. |
| [witness.py](witness.py) · [results](witness.txt) | Fifteen calibrated detector trials using the coupled equations and an off-calibration comparison with a nonzero clock reaction. |
| [bit.py](bit.py) · [results](bit.txt) | Clock and sign inequalities, Pauli rotations, a numerical check on the sign of the connection and resource exponents. |
| [escape.py](escape.py) · [results](escape.txt) | Energy conversions, oscillator shell sizes and the integrated tail weight. |
| [uniform.py](uniform.py) · [results](uniform.txt) | Rational error and energy budgets, pulse interference and the incoherent preparation. |
| [jacobi.py](jacobi.py) · [results](jacobi.txt) | Bounds for the adjoint and Gaussian tails. Numerical oscillator and field cutoff comparisons. |
| [geometry.py](geometry.py) · [results](geometry.txt) | Curvatures and independently computed derivatives of Cauchy data for two interaction regions. |

Page controls were exercised separately across 101 coupling values, 12 harmonics, 251 delays, 401 scaling exponents and 11 buttons. The chart integrates the first profile numerically and uses the exact alternating reflection relation to draw the others. Its time coordinate is log area.

## Formal versus analytic work

The [dependency log](QuantumWrite-log.txt) has 50 entries, in addition to 713 in the previous chapters. These are counts of printed theorem dependencies. They do not measure the completeness of the theory. The new Lean proofs cover scalar modulated-energy inequalities, support and timing bounds, cumulative error under repeated contractions, the speed identity given energy conservation, monotonicity, decision tolerances, inversion algebra and the three internal detector bands. No placeholders are accepted by the chapter verifier.

The differential equations, operator domain and propagation arguments, linearized field estimates, projection dynamics, curvature derivations, endpoint identities and physical interpretation are written arguments. The numerical checks do not solve the full interacting spatial quantum theory or test nature. Independent review is still needed.
