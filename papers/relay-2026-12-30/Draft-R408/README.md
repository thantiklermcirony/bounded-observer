# When can a finite test settle every shorter comparison?

**Daniel John Murray · Bounded Observer R408 · 30 December 2026 · AI-assisted research draft for review**

[Move the clock](index.html) · [Programme overview](../Where-we-stand-R408.md) · [R407 paper](../Draft-R407/Snapshots.pdf) · [Prior work](../Draft-R407/Context.md) · [Replay record](../R408-replay.txt)

Two devices produce identical qubit channels at four chosen times. Both require more than a classical record to explain all four, and both admit classical explanations for each triple chosen from those four. One admits such explanations for every triple **throughout the interval**. The other hides a pair that already requires quantum memory. In [the interactive demonstration](index.html) select the reset and return times between 57 and 58. The curves are synthetic. Each time represents a separate launch.

## Read in order

1. [The robust four-time theorem](Reserve.md) gives the actual open region of qubit channels. A deliberately mixed component supplies a classical simulation of all sufficiently small perturbations. Orthogonal readouts keep a strict four-time exclusion. [Hamiltonian and measurement checks](device.py) · [Transcript](device.txt).
2. [Finite-sample test](Sampling.md) tests both sides on the four chosen times. The **13,104,000** launches are a sufficient conservative design, conditional on independent sampling and trusted calibration. R407's cheaper 80,000-launch plan tests just one side for a different model. It cannot be substituted here.
3. [The whole interval](Interval.md) proves that unrestricted finite closed systems can interpolate arbitrary physically allowed channel samples. It then gives a sufficient 16-time plan when an independent bound on energy width holds. The cost is **288,000,000** launches. No apparatus or archived dataset has been shown to meet these requirements. [Counterexample calculation](alias.py) · [Output](alias.txt).
4. [Statistical decision functions](statistics_check.py) · [Confidence bounds and synthetic controls](statistics_check.txt). The function `score` takes positive counts with the exact equal trial numbers of the selected design. It returns an upper bound on the largest residual norm and a lower bound on the four-time violation. Certify only with the first at most 0.049 and the second strictly positive, under the respective conditions. The 16-node design uses the script's exact node formula, latest first. The four-time design uses the four knots in chronological order. Each row uses inputs +X, -X, +Y, -Y, +Z, -Z and outputs X, Y, Z in that order. Changing the order silently changes the test.

## Scope and replay

The [previous paper](../Draft-R407/Snapshots.pdf) establishes a model construction at every finite order. Here the robust numerical thresholds are specific to a **different four-time device**. Comparisons are for unconditional channels with no interventions. The classical simulator carries the visible qubit plus any amount of classical memory. Exact identification of a hidden Hamiltonian is unnecessary for four specified times. An interval guarantee requires further physical information.

[Reserve.lean](Reserve.lean) and [the axiom report](Reserve-log.txt) check seven algebraic steps including frame reconstruction, the error allowance, the orthogonal-axis inequality, its aggregation and the positive residual margin. The operator, interpolation and statistical arguments remain written proofs. [The interactive calculation](comparison.py) checks all 1,444 displayed values against independent evolution of the two specified joint Hamiltonians. [Transcript](comparison.txt).

Run `python -B verify.py --numeric` in this directory with assertions enabled. Add `--lean PATH` for the existing pinned formal project. The [verifier](verify.py) checks file digests, relative links, Lean declarations and transcripts. Replay used Python 3.11.9, NumPy 2.3.3, one BLAS thread, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating-point logs can differ on other libraries. All examples are synthetic. No experimental confirmation, independent review or full physical closure is claimed.
