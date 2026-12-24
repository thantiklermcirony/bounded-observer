# Use another encounter as the reference

Daniel John Murray · R86 · Working research · 24 December 2026

[Overview](../README.md) · [Analytic bound](../Arc/README.md) · [Lean](Rails.lean) · [Proof log](Lean-log.txt) · [64-channel replay](check.py) · [Output](results.txt)

A clock origin and a fixed reference amplitude are different resources. The [Arc calculation](../Arc/README.md) removes the first while assuming the second. We can go further **at the scattering-matrix level**. Compare a collision at the test momentum to another collision governed by the same law at a smaller relative momentum. No phase of the comparison collision needs to be known under the passive alternative.

The price is an additional two-valued label. We call its values rails A and B. Different rails pass through each other without interacting during the encounter. The source and detector must be able to interfere different assignments of the rails. Both alternatives have two particles on A and one on B. They also have identical total energy and momentum, including on each rapidity line taken without its rail label.

## 1 · What is physically assumed

For the relativistic example take two transparent copies of the same elastic doublet. On equal rails use the [specified SU(2) matrix](https://arxiv.org/pdf/math-ph/0105040#page=2). On different rails use the identity in rapidity-line order. In symbols, if $D_{ij}$ projects onto equality of the two rail labels,

```math
U_{ij}=(I-D_{ij})\otimes I+D_{ij}\otimes U^{\rm spin}_{ij}.
```

The equal-rail and different-rail blocks are unitary. For three equal rails the ordering identity is that of the original matrix. For two equal rails only one pair interacts, so the ordering identity is immediate. The replay checks both full orders of the 64-dimensional matrix for the bare example. The passive alternative only needs the sector with two equal rails, where it makes a single elastic encounter. We do not assume every possible passive law is a consistent many-particle relativistic theory.

A nonrelativistic apparatus would have to justify its own conversion of momentum to the chosen gaps. The passive comparison assumes precisely the supplied momentum distribution, without inferring a relativistic kinetic law for the contact.

A rail can represent a copy or an unobstructed path. Here it is a genuine extra degree of freedom. The two copies are isolated while scattering, with coherent preparation and joint readout allowed outside that stage. A fixed signal travelling entirely inside a single copy does not furnish this control. No experiment is being reported, and we have not constructed a local relativistic Hamiltonian for the source, splitters and archives.

## 2 · Fixed charges and an internal comparison

Order the three rapidities as $\theta_1>\theta_3>\theta_2$. Take two independent gap variables

$$
u=\theta_1-\theta_2=2\mathrm{arsinh}(4t e^\eta),\qquad
w=\theta_1-\theta_3\in[0.01,0.02].
$$

Use the [Arc distribution](../Arc/README.md) of $t,\eta$ and any fixed probability law of $w$ in the displayed interval, independent of both. This gives $u>w$ throughout the support. Any common boost cancels. With the notation $s_{ij}$ for a singlet, use orthogonal states

```math
a=|A A B\rangle\otimes |s_{12}\,\uparrow_3\rangle,\qquad
b=P_{23}a=|A B A\rangle\otimes |s_{13}\,\uparrow_2\rangle .
```

The operator $P_{23}$ exchanges both internal labels of lines 2 and 3 while leaving their momenta fixed. The two inputs differ in which pair is on the same rail. They have the same total particle counts, the same total spin quantum numbers, and no energy difference on which a common time origin could act. The momentum allocated to rail A can differ. A rail-resolving environment can destroy the coherence.

Prepare $(\chi a+b)/\sqrt2$ with $|\chi|=1$. At the output the two components have factors $s(u)$ and $s(w)$, where $s(v)$ abbreviates the same singlet amplitude at $k=\mu\sinh(v/2)$. The mean sign of $P_{23}$ is

```math
\mathrm{Re}\{\chi s(u)\overline{s(w)}\}.
```

The signal can be read as the product of two commuting swaps, one of the rail labels and one of the spin labels. On each two-state pair, the negative outcome is the antisymmetric sector. Thus two copies of the [R84 writer](../../R84/Pair/README.md) can store those two signs if the rail qubit admits the same exchange interaction as the spin qubit. A parity comparison reads their product. This is an additional detector coupling. Treating it as supplied separates what the scattering matrix predicts from what makes a lasting record.

## 3 · Three preparations, one binary output per launch

Use $c=(3-4i)/5$, $\phi=2\arctan t$, $d=2\arctan(1/64)$. The Arc input is uniform in $\phi$ on $[d,\pi-d]$ and $B(t)=-\cos\phi-i\sin\phi$. The following preparations implement the complex weighting using only fixed input phases. Draw a row with probability proportional to the integral of its nonnegative weight. Within that row prepare $\phi$ with density proportional to the weight. In every row use the same independent $\eta$ and $w$ distributions.

| Weight in $\phi$ | Integral | Input phase $\chi$ |
|---|---:|---:|
| $\max(0,\cos\phi)$ | $1-\sin d$ | $c$ |
| $\max(0,-\cos\phi)$ | $1-\sin d$ | $-c$ |
| $\sin\phi$ | $2\cos d$ | $ic$ |

The measured mean sign, multiplied by the known factor $L$, is

$$
Z=-\mathrm{Re}(c A\overline R),\quad
A=\mathbb E[B(t)s(u)],\quad R=\mathbb E[s(w)],\quad
L=\frac{2(1-\sin d+\cos d)}{\pi-2d}\simeq1.27847.
$$

Indeed the three weighted coefficients sum to $-cB(t)$ at each $\phi$. The reference average factors by independence. No photon, spin or clock has to report the sampled momentum. Preparation does require the calibrated spectral distributions and three controlled phases. A finite set of deterministic point momenta cannot replace these densities.

## 4 · Predictions

**Passive singlet.** Every member of the [Arc class](../Arc/README.md) has $|A|\le0.67$. Although the reference can carry an unknown phase and arbitrarily many narrow resonances, $|R|\le1$. Thus $Z\le0.67$.

**Bare relativistic singlet.** The Arc certificate gives $-\mathrm{Re}(c A_0)\ge0.813$ at zero spread and $|A-A_0|\le1/192$. At low gap the amplitude starts at one. The phase bound $|d\theta/dy|\le2$ with $y=w/(2\pi)$ gives $|R-1|\le0.02/\pi<1/150$ for **any** reference distribution in the stated band. Therefore

$$
Z\ge0.813-1/192-1/150>0.80 .
$$

The [combined Lean statement](Rails.lean) imports the complex contour estimate and proves the threshold comparison from these hypotheses. The gamma bound and physical interpretation are supplied separately. The raw probability of a positive swap product is $(1+Z/L)/2$.

| Case | Positive outcomes |
|---|---:|
| Passive ceiling | 76.21% or less |
| Bare lower bound | More than 81.28% |
| Numerical calculation with uniform $w$ | 82.04% |

For the specified ideal, independent trials, classify at $Z=0.735$. With $N=5000$, the [bounded-sum inequality](https://doi.org/10.1080/01621459.1963.10500830) gives either one-sided error at most $\exp[-N(0.065)^2/(2L^2)]<0.006$, using $L\le\sqrt2$. This bound assumes complete collection and no systematic error. With an additional known absolute score bias $b<0.065$, replace $0.065$ by $0.065-b$. There is no universal time at which an arbitrary passive device has completed its scatterings.

## 5 · What removes the common-phase ambiguity?

In the [ordinary two-pair comparison](../Reference/README.md) both alternatives cross the same unknown interaction at the same list of momenta. A common phase on those momenta cancels. Here the alternatives use **different** momenta for the only nontrivial encounter. A momentum-independent factor still cancels between the two rails. A momentum-dependent factor can be observed. Any extra phase on the unequal-rail path must be accounted for as well.

If all rails interacted identically, the common factors would cancel again. If which-rail information leaked out, the interference term would shrink. If the source could not produce the three relative phases or if charge on each rapidity line were superselected, this test would be unavailable. The calculation pinpoints a physical requirement for internal timing. It does not force nature to provide the required alternatives.
