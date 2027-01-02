# How much mismatch makes one bit readable?

**R565 · An exact operational consequence of the proposed face penalty**  
[Full 64-state calculation](transfer.py) · [Output](transfer.txt) · [Lean scalar inequalities](Readout.lean) · [Axiom report](Readout-log.txt)

The same network, the same matched ground state, and the same entropy for every cut can coexist with either zero transmission or perfect transfer. We first give a tight bound on what a reader can recover at a specified face, then exhibit both dynamics.

## 1. A sharp receiver bound

For the [three-shape half-spin cost](Shapes.md), let $H=24I-12(XX+ZZ)$ on the receiver's pair. Its ground state is $|0\rangle=\Phi^+$, unique with gap 24. Put $|1\rangle=\Phi^-$. For two equally likely messages, suppose each received pair has mean cost at most $e$ in the given dimensionless normalization. No correlated side information is accessible. Allow arbitrary measurements of the pair. For $p=\min(e/24,1/2)$ the best achievable success is

```math
P_{\rm read}^*(e)=\tfrac12+\sqrt{p(1-p)} .
```

For $e\le12$ each density operator places at least $1-p$ probability on $|0\rangle$. Purify each separately, rotating the two purifying systems so that the components along $|0\rangle$ use the same unit auxiliary vector with positive amplitudes. Their overlap in absolute value is at least $(1-p)-p=1-2p$ by Cauchy–Schwarz on the residuals. Measuring only the receiver cannot outperform measuring the purifications. For two equal-prior pure states of overlap magnitude $a$, diagonalize the difference of the projectors in their span. Its nonzero eigenvalues are $\pm\sqrt{1-a^2}$. The positive eigenspace gives success $(1+\sqrt{1-a^2})/2$ and no effect between zero and identity can exceed it. This proves the upper bound. The [Lean file](Readout.lean) checks the last scalar inequality, the perfect threshold and an energy estimate below.

For attainment use $\sqrt{1-p}|0\rangle\pm\sqrt p|1\rangle$. Measuring just one half in the computational basis achieves the bound. At $e=12$ these states are $|00\rangle,|11\rangle$, so the bound remains sharp for every larger budget. In a larger register the same proof works whenever the reader sees only a system with a unique lowest state and a spectral gap, replacing 24 by the gap. With a degenerate zero-cost sector the conclusion can fail.

| Mean cost allowed per message | Excited probability in a saturating pair | Optimal readout |
| ---: | ---: | ---: |
| 0 | 0 | 50% |
| 0.24 | 0.01 | 59.95% |
| 2.4 | 0.10 | 80% |
| 6 | 0.25 | 93.30% |
| 12 | 0.50 | 100% |

The numerical coincidence between the perfect readout threshold and the separable minimum here follows from this particular spectrum and these particular optimal words. A value lower than 12 can still convey substantial information. The cost is a local observable at readout. No universal energy per bit or thermodynamic erasure cost has been inferred.

## 2. An explicit signal with unchanged ground-state data

Index independent matched pairs by vertices of a finite simple graph of maximum degree $\Delta$. Let $b_i=|0\rangle_i\langle1|$ on that pair, acting as zero on the remaining Bell states. In units with $\hbar=1$ add one assumed exchange term

```math
H_g=\sum_i H_i-g\sum_{\{i,j\}}(b_i^\dagger b_j+b_j^\dagger b_i),\qquad
0\le g\Delta<24 .
```

For each edge $(b_i-b_j)^\dagger(b_i-b_j)\ge0$. Thus $H_g$ dominates $(24-g\Delta)$ times the sum of excited-state projectors. The product of matched Bell vectors is its unique ground state for every allowed $g$. All its equal-time ground-state measurements agree. At $g=0$ a perturbation at one pair has no influence on another.

In the subspace with a single $|1\rangle$ defect the Hamiltonian is $24I-gA$ for the adjacency matrix $A$. The transfer amplitude at graph distance $r$ begins with $`e^{-24it}(igt)^r(A^r)_{ji}/r!`$. Thus time-dependent probes reveal path information missing from the ground state. This is a standard single-excitation walk, related to [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131). The graph and coupling are supplied as inputs.

For the three-vertex path, the endpoint amplitude is $e^{-24it}(\cos(\sqrt2gt)-1)/2$ by diagonalizing the path adjacency. At $T=\pi/(\sqrt2g)$ for $g>0$ it has unit modulus. Prepare the two signs of the preceding code at the first pair, with the known transfer phase compensated. The last pair then attains the sharp receiver bound, including perfect readout at cost 12. The [calculation](transfer.txt) evolves the full six-qubit Hamiltonian and checks the reduced receiver, optimal measurement and one-half measurement. A change of coupling changes the first transfer time while leaving every ground-state entropy unchanged.

## 3. The remaining test

Can the five-door dynamics itself induce an interaction with an independently predicted coupling, graph and operator readout? A direct sum of phase labels supplies none of these tensor pairs on its own. A decisive comparison would fix them before measuring a response at two or more distances. This example rules out determining propagation from matching and entropies alone.
