# R60 verification and scope

[Overview](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Previous edition](../R59/Checks.md)

In the extracted Inside-Work directory run the following commands with assertions enabled.

```text
python -B verify.py
python -B verify.py --lean --display
python -B Baseline/verify.py --lean --display
```

The first command checks all hashes and internal links and compares four new Python runs against their transcripts. The second includes Node and the four new Lean files. The third repeats the R59 calculations, which are separately pinned inside this archive. Use unmodified line endings. Numerical transcript comparison can be sensitive to platform and library version.

The recorded environment uses Python 3.12.14, NumPy 2.3.5, SymPy 1.14.0, mpmath 1.3.0, python-flint 0.9.0 for earlier calculations, Node 24.22.1, Lean 4.37.0-rc2 and Mathlib at `6ab08a033f29692d52a38863426c26b85ddbd89e`. Put the compiler on PATH and compiled libraries on LEAN_PATH. Dependencies are external. The checks themselves use no network.

| Subject | Evidence |
|---|---|
| Energy | [Numerical comparisons](Switch/results.txt) · [21 Lean statements](Switch/Switch.lean) |
| Collection | [Quadrature and bounds](Collect/results.txt) · [3 Lean statements](Collect/Collect.lean) |
| Gravity | [Inequalities](Constraint/results.txt) · [5 Lean statements](Constraint/Constraint.lean) |
| Matter reserve | [Matrix and polynomial checks](Reserve/results.txt) · [7 Lean statements](Reserve/Reserve.lean) |
| Display | [Open](Demo/index.html) · [Scope](Demo/README.md) · [Node tests](Demo/test.js) · [Output](Demo/results.txt) |

The 36 new Lean statements check named algebraic, analytic and finite-dimensional steps. Warnings are errors. The verifier compares printed names and axiom dependencies with the original logs. Only propext, Classical.choice and Quot.sound appear. The PDE estimates, regularity arguments, model interpretation, continuum collection, geometric existence and the full moment construction also rely on written proofs. The numerical energy comparison has no rigorous discretization bound. The exhibit shows a local pulse calculation and asymptotic laws. It does not simulate the quantum state or solve the Einstein equations.
