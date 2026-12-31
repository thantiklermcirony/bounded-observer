# When does one record determine the motion of two?

**Daniel John Murray · Bounded Observer · R505 · 31 December 2026 · Local research edition**

[Plain language](../Where-we-stand-R505.md) · [Main theorem](Edge.md) · [Three moving systems](Three.md) · [Scope](Kernels.md) · [Receipt](../R505-replay.txt)

Knowing every result obtainable with one real two-level system can leave its response beside a second one undetermined. We classify exactly when this ambiguity occurs for continuous, time-homogeneous real quantum channels. A pair of repeated sign readings reveals the missing coefficient. A separate bound addresses correlated motion when every reference can move.

1. [Two indistinguishable laws](Edge.md#1-a-matched-pair-of-laws) give an ideal sign change probability of zero or three eighths.
2. [The exact interval](Edge.md#3-which-hidden-rates-are-possible) and [its collapse to one rate](Edge.md#4-the-exact-point-where-the-ambiguity-disappears) follow from a positive matrix and the smallest instantaneous purity loss.
3. [A comparison using three systems](Three.md) turns simultaneous local flips into an error bound. The final example works against arbitrary internal measurements on any fixed number of real slots.
4. [Lean source](Edge.lean) · [Axiom reports](Edge-log.txt) · [Two-system calculation](check.py) · [Output](check.txt) · [Three-system calculation](three.py) · [Output](three.txt).

## Reproduce

Keep the extracted archive together. From Draft-R505 in a trusted working copy, with Python assertions enabled, run the following.

- `python -B verify.py` checks file digests, local document links and formal reports.
- `python -B verify.py --numeric` also repeats the two synthetic checks. The stored run used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2.
- `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare` also recompiles with warnings treated as errors and runs both proof export checks with a negative control. Use the prepared [project pin](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R452/README.md) with InsideKernel.Tensor built, Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron.

R505 builds on the comparison problem in R504 and can be reproduced without that archive. Prepared with AI assistance. No physical data are used in R505. The earlier [public programme](https://github.com/thantiklermcirony/bounded-observer) is ongoing.
