# R372 · What can one inventory reveal?

**Daniel John Murray · Bounded Observer · Research draft · 29 December 2026**

[Programme overview](../Where-we-stand-R372.md) · [Paper](Matter.pdf) · [Strongest test](One-reading.md) · [Previous paper](../Draft-R371/Clocks.pdf)

Can an observer with three particles learn how a fourth would interact? Can the observer test how much binding energy contributes to a clock reading, while keeping the particle count fixed throughout?

## Read in this order

1. **[One reading](One-reading.md)** gives a shortcut in a restricted class. Take a thermal state. Turn on a uniform field for a bounded time and turn it off. In the specified hopping networks, zero mean energy absorption forces the uniform perturbation to have the form $B=\gamma H+cI+\mu Q$. A uniform ring, a pair of hubs and a badly timed pulse give distinct ways to miss a real change. The final section gives an error bound. This supplement was developed after the paper's wider comparison.
2. **[Main paper](Matter.pdf), pages 1–8.** Allow general number-preserving terms in consecutive intervals. With rate comparisons or local thermal data the extension has sharp size and filling thresholds. At one site below the size threshold the entire ambiguity can be described exactly. The [stability proof](Stability.md) also treats graphs given solely by which sites can interact.
3. **[Main paper](Matter.pdf), pages 9–14.** A spatially varying response can expose what the uniform test leaves open. In one model, a pulse on a composite and a clock difference corrected for the intervening material agree even for finite changes. Both use the same postulated local operators. This extends [R371](../Draft-R371/README.md) in a special case.
4. **[Moving a packet](Packet.md)** gives finite sampling and leakage bounds. **[Exchange](Exchange.md)** uses one time-independent Hamiltonian in which two composites exchange interaction energy, drive a field and read it with different initial preparations. These illustrations have different controls.
5. **[Recovering local operators](Many.md)** asks when order data determine an unknown local operator up to a scalar at fixed count. [Order](Order.md) treats a different range restriction.

## What was checked

| Source | Verified scope |
|---|---|
| [Slice](Slice.lean) · [Explanation](Slice.md) · [Log](Slice-log.txt) | 9 Lean statements. Count comparisons force agreement with at least one spare site. Includes a sharp error factor and failure without slack. |
| [Order](Order.lean) · [Explanation](Order.md) · [Log](Order-log.txt) | 13 Lean statements. A spanning condition gives uniqueness and a reconstruction bound for a range-restricted operator. |
| [Still](Still.lean) · [Explanation](Still.md) · [Log](Still-log.txt) | 21 Lean statements covering finite spectral comparisons. The explanation specifies their scope. |
| [Interval dimensions](dimensions.py) · [Report](dimensions.txt) | Exact integer ranks for widths 2–5 and 29 path/cycle decompositions on seven sites. |
| [Fixed-count hopping](still.py) · [Report](still.txt) | 116 exact commutator ranks. Includes magnetic phases and hidden exchanges. |
| [Field pulse](quench.py) · [Report](quench.txt) | Energy absorption, timing failure, singular values, ring and hub counterexamples. |
| [Thermal comparison](thermal.py) · [Report](thermal.txt) | Canonical states, local coherences and the loss of resolution at low temperature. |
| [Equilibrium](balance.py) · [Report](balance.txt) | Six finite field comparisons, matter matrices, conditional quantum ground states and two orders of local pulse and transfer. |
| [Order experiment](packet.py) · [Report](packet.txt) | Finite simulated counts and 256 adversarial mixing checks. |
| [Exchange](exchange.py) · [Report](exchange.txt) | A fixed five-qubit Hamiltonian and competing couplings. |
| [Many-body uniqueness](many.py) · [Report](many.txt) | Exact ranks on 32 sectors, with symmetric and symmetry-broken examples. |

The interval and graph theorems, the full connection between work and the pulse generator, the stability estimates, and the coupled equilibrium proof are written arguments. The Lean modules check specified parts. No experiment was performed. The models assume a Hilbert space, specified local supports, controllable preparations and a relation between clocks and matter. They leave the origin of these structures open.

[Editable paper](Matter.tex) · [Vector figure](draw.py). Copy both into an empty build directory. Run `python draw.py` with ReportLab, then `pdflatex -no-shell-escape Matter.tex` twice. Metadata may differ on rebuild.

### Reproduce

Keep the sibling study folders in place for the cross-references. Use Python with assertions enabled. The reference run used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. The first command uses the standard library. The latter commands add the numerical checks and then strict Lean compilation.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean /path/to/formal
```

The [verifier](verify.py) checks file hashes, local Markdown links, declaration counts and saved axiom reports. The Lean option recompiles these three modules and checks their output using Lean 4.37.0-rc2 with warnings treated as errors and Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e in the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal). Numerical output is compared as text and can depend on the numerical libraries.

AI-assisted research. The local calculations are reproducible checks of examples and hypotheses. No equipment was operated and no experimental counts were collected.
