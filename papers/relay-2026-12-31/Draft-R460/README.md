# What can an observer learn from exchanging two systems?

**Daniel John Murray · The Bounded Observer · R460 · 30 December 2026 · Local research draft**

[Plain-language summary](../Where-we-stand-R460.md) · [Nine-study guide](../R452-R460.md) · [Existing kernel](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean)

The [previous investigation](../Draft-R459/README.md) found different hidden systems answering every question available to a particular probe in exactly the same way. One remedy required changing the temperature. Here the observer can compare **whole interchangeable carriers** at one fixed preparation. This is a different physical resource. Permuting already visible records alone cannot do it.

The practical result is an experiment with an internal reference pointer. The mathematical result is a route from biased exchange observations to the unbiased trace in the programme's starting law, together with a density for the original source.

![How an exchange test can distinguish two identical probe histograms](Pointer.svg)

## Read in this order

| Question | Finding |
|---|---|
| [Can the observer recover the starting law?](Main.md) | Under stated rules of composition, positivity and independent copies, a positive common floor on comparisons of like preparations is equivalent to a finite matrix realization. Its optimal value is exactly the reciprocal of the reachable dimension. |
| [Can finite data suffice?](Certificate.md) | For a finite alphabet, a Gram plateau and one signed zero on a spanning mixture certify the cutoff with exact data. Lossless continuous additive waits give a Hermitian generator. Its spectrum remains free. |
| [Can an internal apparatus see extra states?](Clock.md) | A fixed exchange interaction, 38 carriers and a readiness pointer distinguish the specified rank-eight alternative from all launches of rank at most four. The last affine detector needs at least 42 levels to remain dark for every forbidden input at all times. |
| [What could be done with passive interference?](Multiport.md) | A Fourier multiport recovers ordered moments. For a separate 16-level problem a randomized comparison of three labels gives a finite pair test under explicit promises. |
| [What fails?](Failures.md) | Shared history, invisible degrees of freedom, a missing exchange floor and an arbitrarily rare extra level. A small conditional leakage is useful locally. |
| [Which steps compile?](Formal.md) | Twenty-five selected Lean statements, including the passage from the conditioned comparison equations to the kernel, the source positivity test and an affine pointer bound. |
| [What was already known?](Context.md) | Prior results on exchange, invariant states, rank tests, interference and transfer. |

## Calculation index

| Script | Saved output | Scope |
|---|---|---|
| [blocks.py](blocks.py) | [Transcript](blocks.txt) | Explicit permutation matrices, compression, complex orientations and source insertions |
| [certificate.py](certificate.py) | [Transcript](certificate.txt) | Exact local ranks, mixture weights, a spectral counterexample and loss |
| [limits.py](limits.py) | [Transcript](limits.txt) | Rare hidden modes, dependence and leakage |
| [rank.py](rank.py) | [Transcript](rank.txt) | Exact copy thresholds and an independent tableau calculation through size 15 |
| [clock.py](clock.py) | [Transcript](clock.txt) | Pointer barriers, spectrum of five-carrier exchange, tail probabilities and resource bounds |
| [multiport.py](multiport.py) | [Transcript](multiport.txt) | Bosonic occupation simulation, exhaustive 16-level design and exact binomial tails |

All six scripts use synthetic systems. The [proof source](Exchange.lean) and [axiom report](Exchange-log.txt) do not certify the written bridges described in [Formal](Formal.md). No physical validation or independent peer review is claimed.

### Replay

Keep all nine study directories and the adjacent guides together. Tested with Python 3.11.9 and NumPy 2.3.3 using one BLAS thread. For Lean, use the prepared formal directory in [R452](../Draft-R452/README.md) with the two imported modules built. From that directory the build command is `lake build InsideKernel.Law InsideKernel.OneLoop`. The pinned kernel has existing linter and deprecation warnings. The new file is checked with warnings as errors. From this study directory run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

The [verifier](verify.py) checks the [manifest](SHA256SUMS.txt), local links and declaration reports. The options rerun all six calculations and compile the proof. Earlier studies have their own verifiers. Numerical output can depend on the library version.
