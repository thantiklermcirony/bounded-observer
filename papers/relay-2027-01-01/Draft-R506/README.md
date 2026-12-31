# How much motion can observers recover when every record moves?

**Daniel John Murray · Bounded Observer · R506 · 31 December 2026 · Ongoing research**

[Overview](../Where-we-stand-R506.md) · [Interactive model](../R506-moving.html) · [Proof scope](Kernels.md) · [Replay](../R506-replay.txt)

Suppose an observer can repeat a measurement on more systems and keep richer records. Whenever an extra system is introduced, the laws for the old records must remain consistent. What does this force about the dynamics? R506 addresses that question for real matrix models.

## Reading order

1. **[The measurable prediction](Trial.md).** Two exposed systems give three rates. They set a sharp range for a fourth reading beside a protected system. Section 2 gives a finite-sample check. Section 3 constructs every endpoint, even for laws that agree on all internal experiments. Section 4 solves the static moment problem. [Test program](test.py) · [Results](test.txt).
2. **[The central theorem](Records.md).** Starting with positive visible laws on all finite sizes, derive a consistent real channel extension for two-level systems. A condition on simultaneous failures gives existence and uniqueness for every finite dimension. The proof uses exchangeability, the full real matrix state spaces and continuous time.
3. **[The inference without a clock](Order.md).** Replace elapsed time by an ordered list of checkpoints. A sum of double-failure probabilities controls the ambiguity, including for nonstationary operations. [Calculation](order.py) · [Output](order.txt).
4. **[The remaining freedom](Jumps.md).** In a continuous completion, only one specified kind of common jump can carry the ambiguity. We give its exact criterion and a reduction of the higher-dimensional existence question. [Three counterexamples and limits](Stress.md) · [Code](stress.py) · [Checks](stress.txt).
5. **[When every observer is limited to finitely many systems](Majority.md).** Sharp majority bounds and an exact range from retained counts, starting with a real channel model. [Program](majority.py) · [Checks](majority.txt).
6. **[What it costs to call a memory protected](Memory.md).** A separate finite result begins with positivity on the joint state space. Perfect survival of a finite set of preparations forces the joint product law. Imperfect survival gives a quantitative bound for the active marginal. [Program](memory.py) · [Checks](memory.txt).

These questions follow R503–505. This archive stands alone. Earlier [public programme](https://github.com/thantiklermcirony/bounded-observer) results have their own assumptions. Prepared with AI assistance. No priority or experimental confirmation is claimed.

## Reproduction

Keep the extracted directories together. Run in Draft-R506 in a trusted working copy with Python assertions enabled.

- `python -B verify.py` checks hashes, local links and recorded axiom reports.
- `python -B verify.py --numeric` also repeats five calculation transcripts. Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 were used with one BLAS thread.
- `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare` also recompiles the proof and compares both kernel exports, including the altered target. Use a prepared checkout of the [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md) with InsideKernel.Tensor built, Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. The additional integration imports can take several minutes to check.
