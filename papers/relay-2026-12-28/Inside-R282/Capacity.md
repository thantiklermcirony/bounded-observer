# How much interaction does a physical record need?

[Overview](README.md) · [Triangle test](Records.md) · [One Hamiltonian](Motion.md) · [Numerical checks](cap.txt)

A reader may be able to rule out an alternative long before it can identify what happened. How far must an initially common record move for either task? This optimization allows **any** code in the stated angular budget, with a separate optimal reading for each task.

## 1 · The two edges of the same probability

Take $n\ge2$ equally likely labels and a pure marker of dimension $d\ge1$. Each label may rotate the marker away from a common ray $s$ by at most $A\in[0,\pi/2]$. In projective angle this means $|\langle s|m_i\rangle|\ge\cos A$. Use a positive operator measurement $`\{E_i\}`$ summing to the identity, with one answer in the label set and no refused trials.

Consider the probability that the announced label equals the actual one. For identification maximize it. To rule out a label minimize it. Put $D=\min(n,d)$, $k=\sqrt{D-1}$ and $C=\cos A$, $S=\sin A$. For $D\ge2$ the **sharp** extrema over markers and measurements are

```math
 p_{\min}=\frac{[C-kS]_+^2}{n},\qquad
 p_{\max}=
 \begin{cases}
 (C+kS)^2/n & S\le kC,\\
 D/n & S\ge kC .
 \end{cases}
```

For $D=1$ both are $1/n$. When $D\ge2$, perfect exclusion first becomes possible at $\arcsin(1/\sqrt D)$. The full dimension-limited identification probability $D/n$ first becomes possible at $\arccos(1/\sqrt D)$. Perfect identification also requires $d\ge n$.

| Three possible paths | First perfect exclusion | Best identification at that budget | First perfect identification |
|---|---:|---:|---:|
| Two-level marker | 45° | 2/3 | Impossible |
| Three or more levels | 35.2644° | 8/9 | 54.7356° |

The first row can be realized by three equatorial qubit rays. Both rows have constructions with all three pair overlap magnitudes equal to one half at exclusion. The product of the three cyclic inner products is $-1/8$ in the first construction and $+1/8$ in the second. A change of phase convention cannot change this product. Thus the same [Gaussian boundary](Records.md) can conceal a difference in identification power.

## 2 · Universal bounds inside the angular region

Compress the measurement to the span of the actual vectors. The dimension is at most $D$. Project the common direction into it and normalize. This can only increase its absolute overlaps. If the projection vanishes the budget is already $\pi/2$. That endpoint follows from the elementary bounds zero and $D/n$.

Write $m_i=a_i s+b_i t_i$ after an irrelevant phase adjustment, with $a_i\ge C$, $0\le b_i\le S$, and $t_i$ a unit orthogonal direction when needed. Define

```math
 u_i^2=\langle s|E_i|s\rangle,\qquad
 v_i^2=\mathrm{tr}\, E_i-u_i^2,\qquad
 e_i=\|\sqrt{E_i}\,m_i\|.
```

Take nonnegative square roots. Then $\sum u_i^2=1$, $\sum v_i^2\le k^2$. Positivity gives $`\|\sqrt{E_i}t_i\|\le v_i`$.

For exclusion the triangle inequality gives $Cu_i\le e_i+S v_i$. Taking Euclidean norms of these lists yields $C\le\sqrt{\sum e_i^2}+kS$. This is a norm on the list of probability amplitudes, with no assumption about the spatial geometry occupied by the source. [Lean](Record.lean) proves the finite scalar bound **cap_error** from the per-outcome and total trace inequalities.

For identification use $e_i\le a_i u_i+b_i v_i$. In the interior $`0<S\le kC`$ define $\lambda=C(C+kS)$ and $\mu=S(C+kS)/k$. Then $\lambda\ge\mu>0$ and

$$
 a_i^2/\lambda+b_i^2/\mu\le C^2/\lambda+S^2/\mu=1 .
$$

Weighted Cauchy–Schwarz yields $e_i^2\le\lambda u_i^2+\mu v_i^2$. Summing gives $(C+kS)^2$. At zero angle all signals coincide. Above the transition use $`\sum e_i^2\le\sum\mathrm{tr}\,E_i\le D`$.

## 3 · Realizing both optima

For $D>1$ let $s$ be the first axis. In the remaining $D-1$ dimensions use $n$ unit vectors $t_j$ with components $\exp(2\pi i\ell j/n)/k$, $\ell=1,\ldots,D-1$, $j=0,\ldots,n-1$. Their sum vanishes and the sum of their projectors is $nI/(D-1)$ on that subspace. These identities follow by summing a finite geometric series.

Use $`m_j=\cos B\,s+\sin B\,t_j`$. Choose $B$ equal to the smaller of the available angle and the first threshold for the desired task. The measurement vectors $(s\pm k t_j)/\sqrt n$ have outer products summing to identity on the active dimensions. Their squared norms are $D/n$. Choose minus for exclusion, plus for identification. The probability of an equal label is exactly the claimed bound for every input. Unused dimensions can be assigned arbitrarily to complete the measurement.

The measurement problem for a fixed group-generated ensemble has an established spectral solution. [Diebra and colleagues](https://arxiv.org/abs/2503.02568) give that result. The proof above optimizes over all encodings in the common angular region. It imposes no symmetry on competitors. For $d\ge3$, symmetric real three-marker overlaps $v\in[0,1]$ give exclusion error $`[\sqrt{1+2v}-2\sqrt{1-v}]_+^2/9`$, consistent with their formula. No literature priority is claimed.

## 4 · Turning an angle into an action

In a common interaction frame, let the marker start in the same pure state and have a label-dependent Hermitian generator $H_i(t)$. The angular distance of each ray is bounded by $`\int\|H_i(t)\|_{\rm op}\,dt/\hbar`$, since its projective speed is the energy standard deviation divided by $\hbar$. [Anandan and Aharonov](https://doi.org/10.1103/PhysRevLett.65.1697)

Charge the maximum of these integrals. For unit duration and $\hbar=1$ the Hermitian matrix $iB(|t_i\rangle\langle s|-|s\rangle\langle t_i|)$ attains angle $B$ at cost $B$. Control it by the occupation of each input path before the source pulse. In a degenerate one-excitation marker this is a number- and energy-preserving two-body interaction between the path and the record. The [calculation](cap.py) checks the matrix exponential for both three-path thresholds and 2,128 attaining Fourier frames over different label counts and dimensions.

The cost counts writing the record in this control model. It does not charge for building the modes, preparing the common state, operating the reader or supplying a timing reference. The simultaneous Hamiltonian in [Motion](Motion.md) is another allowed physical design and has its own costs.

## 5 · A narrow check against published optical observations

[Clarke and colleagues, Physical Review A 64, 012303 (2001)](https://doi.org/10.1103/PhysRevA.64.012303) measured three polarization directions and their orthogonal partners. The trine and antitrine settings of [Figure 5 and Section IV A](https://arxiv.org/pdf/quant-ph/0008028#page=8) correspond to identification and exclusion at the qubit limit. The paper calibrated detector responses and normalized each input over three photodiodes. Its discussion puts uncertainty near the ideally dark outputs at about 2.5%. These are optical rates, not raw all-start outcomes for the fermion experiment.

[The extraction](optics.py) reads 17 nonzero vector bar heights and treats the absent last bar as zero plotted height. Renormalizing each group gives approximately 65.4% correct identification and 1.65% forbidden outputs for the two settings. The corresponding mutual information estimates, 0.3118 and 0.4927 bits, are within 0.002 bits of [Table I](https://arxiv.org/pdf/quant-ph/0008028#page=11). The small difference is retained. The finite precision of the plot precludes recovering exact rates. The absence of a bar cannot certify a physically zero probability.

If the normalized antitrine percentages were exact probabilities in a trace-preserving qubit model, the error bound would give an angular lower limit of about 35.95°. This is an illustration of inversion only. It is neither a fitted Hamiltonian nor an experimental confidence bound. The published experiment exercises the marker readout. It did not prepare the three-rail fermion source, test its hidden outcomes or compare fixed Gaussian operations.
