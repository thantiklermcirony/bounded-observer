# Which differences can an observer ever detect?

**Daniel John Murray · Bounded Observer R437 · 30 December 2026 · Local research draft**

[Try the timing experiment](index.html) · [Plain-language overview](../Where-we-stand-R437.md) · [Previous result](../Draft-R436/One.md) · [Replay](../R437-replay.txt)

The answer depends on which operations can reach the difference. The first theorem starts with the programme's finite return law. The physical application adds an identified subsystem, Hamiltonian dynamics, a reference and a common clock. A later section asks what an observer can conclude from a small number of recorded probabilities.

## Reading order

| Question | Result | Reproduce |
|---|---|---|
| [What can repetition reveal?](Main.md) | A largest invariant sector of exact agreement, with an optimal limiting miss probability for specified commands | [Calculation](sectors.py) · [Log](sectors.txt) |
| [Can the clock conceal a wrong law?](Bell.md) | Two suitably chosen delays characterize precisely where a proposed active Hamiltonian holds despite a continuing hidden state | [Examples](times.py) · [Log](times.txt) |
| [What if elapsed time is unknown?](Clock.md) | A delay distribution with a finite accumulation point in its support identifies the same kernel from the first red effect. The two-delay depth bound is sharp | [Integration](clock.py) · [Log](clock.txt) |
| [How large can a missed error be?](Peak.md) | A bound for each hidden state and examples requiring a factor linear in the number of frequencies | [Timing test](peak.py) · [Log](peak.txt) |
| [How much can a short record prove?](Envelope.md) | Sharp continuation bounds even when all short binary word probabilities are given | [Enumeration](extremes.py) · [Log](extremes.txt) |
| [What can exact returns certify?](Read.md) | Finite word lengths for rank and a rate, with a one-sided noisy alternative | [Newton check](sectors.py) |
| [What if we can reverse a comparison?](Residual.md) | A late miss bound using normalized probabilities and a limiting certificate without fitting a dimension | [Checks](witness.py) · [Log](witness.txt) |
| [Can a coherent circuit read the sector?](Filter.md) | An exact finite comparison when supplied the positive spectrum and reversible controls | [Circuit](filter.py) · [Log](filter.txt) |

**Established ingredients and scope** · [Stationary processes](Context.md) · [Noiseless subsystems and timing](Times-context.md) · [Detection and coherent filtering](Filter-context.md). The notes make no priority claim for these ingredients.

## Exactly what Lean checks

* [Sector.lean](Sector.lean) · [Report](Sector-log.txt) · 11 statements. Imports the existing one law, obtains a trace representation and proves finite stabilization and maximality for the linear agreement recursion.
* [Dense.lean](Dense.lean) · [Report](Dense-log.txt) · 4 statements. Closed additive subgroups of times containing two incommensurable delays and applications to continuous actions.
* [Envelope.lean](Envelope.lean) · [Report](Envelope-log.txt) · 16 statements. Drop inequalities for positive evolution under specified hypotheses and attainability within the class of scalar sequences.
* [Residual.lean](Residual.lean) · [Report](Residual-log.txt) · 14 statements. The overlap identity, signed bounds, summation by parts and quadratic estimate for abstract sequences and inner products.

The connection to physical instruments, centrality, timing applications, extremal constructions, spectral readout and access costs are written mathematics. The examples are synthetic. The number of Lean statements counts named proofs in these four files, with dependencies in the linked reports.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
