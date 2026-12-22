# Verification scope

[Read the argument](README.md)

**The formal subresults.** The six results in [Twice](Twice.lean) compute the weights and the exact score fractions for two spectra. The four in [FixedSupport](FixedSupport.lean) verify compression to intertwining under the stated assumptions, effect commutation and equality on overlapping rank-one blocks. The latter uses abstract ring identities with the isometry and its adjoint placed in a common matrix space by zero extension. The written proof supplies the positivity argument, restriction to the joint span, physical realization, cyclotomic zero test, conditional ensemble argument and reduction to deterministic encoders. These ten statements do not amount to a formal proof of the complete optimization.

**Three replays.**

- [collect.py](collect.py) checks all 625 original sector pairs and the 729 comparison pairs using complex amplitudes. Exact counting then checks k = 1 through 5. [Results](collect.txt).
- [message.py](message.py) enumerates the allowable sender codes using integer scores and rational arithmetic. Codes number the binary decisions in h = 2,4,8 order, each with ascending residues, least significant bit first. The h = 1 response is zero. [Results](message.txt).
- [physical.py](physical.py) constructs the projectors on the attainable component spans and tests restoration on each offset. The printed trace-distance bound sums the triangle bounds over received symbols and receiver sectors. In the exact cases numerical thresholds apply. [Results](physical.txt).

## Reproduction

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

Start inside a fresh copy of the study. Portable mode checks the manifest, local references and stored reports. Normal mode repeats all three calculations. The third command also compiles the two modules into a new temporary directory, promotes warnings to errors, and checks the 10 printed reports. The allowed dependencies are propext, Classical.choice and Quot.sound. No project library is needed for the replay.

The recorded run used Python 3.12, NumPy 2.3.5, SciPy 1.17.0, leanprover/lean4:v4.37.0-rc2 and [Mathlib 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) with its compiled dependencies on LEAN_PATH. The verifier compares numerical transcripts exactly. Differences in floating-point math across machines can change a final digit. Keep assertions enabled.

## Theorem index

### FixedSupport · 4

[inter](FixedSupport.lean#L10) · [effect](FixedSupport.lean#L20) · [scalar](FixedSupport.lean#L28) · [overlap](FixedSupport.lean#L34) · [Report](FixedSupport-log.txt)

### Twice · 6

[counts](Twice.lean#L30) · [uniform](Twice.lean#L31) · [ordinary](Twice.lean#L32) · [separate](Twice.lean#L34) · [combined](Twice.lean#L36) · [lifted](Twice.lean#L38) · [Report](Twice-log.txt)
