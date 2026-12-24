# What does a second use of a phase reference cost?

**R79 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Local research**

[Variance theorem](Variance.md) · [Lean lemmas](Block.lean) · [Compiler report](Lean-log.txt) · [Numerical replay](check.py) · [Results](results.txt)

The same source must power a sequence of measurements. The first question is whether each individual reading looks right. The harder question is whether an outside tester could distinguish the *entire record* from the one promised by the theory.

For the four-outcome measurement of R78, an apparatus with a strictly bounded energy ladder **can never produce the exact target** under the conservation and independence assumptions below. With fixed nonzero tolerance below 50%, the number of initial energy levels needed grows as the **square root of the number of signals**. A tester can expose a shortage using only separately prepared signals and a statistic of the classical record. And a device can reach this order while issuing each reading immediately.

This comparison allows the measurement to be redesigned. It targets the full terminal probabilities, including correlations on entangled inputs. The two-sided benchmark can match them exactly. Finite hardware allows the stated block error. It makes no promise about a particular internal history, a retained signal, the identity of a path or the condition of the reference after use. A successful terminal test alone cannot establish any of those.

## 1. Model and results

Take signal energy $|1\rangle\langle1|=(I-Z)/2$ in gap units. Set $q=1/\sqrt3$. The ideal effect of a sign pair $s,t=\pm1$ is
$$
E_{st}=\frac{I+q(s Z+t X+stY)}4=|e_{st}\rangle\langle e_{st}|.
$$
These four effects have trace $1/2$, rank one and independent Pauli coefficients. The block target on $n$ fresh signal wires is their tensor product $E_y$, with $y$ the entire sign transcript. We score the largest total variation distance $\epsilon$ between the implemented and target output probabilities over **every** input density matrix on these wires. A sequence with correct one-wire marginals can still fail this test. This metric concerns the classical output law. It excludes joint testing with a retained external quantum memory.

Assume a fixed apparatus independent of the input with an initial reference supported on $D$ consecutive integer energies. Gaps within this interval are allowed. The reference can have degeneracies, mixed states and internal correlations. Count any initial phase-bearing controller as part of it. Extra independent energy-diagonal reservoirs can be conditioned on their initial energies for the lower bounds. Unitaries commute with total energy and all final pointer tests commute with energy. Classical feedback, invariant memory and arbitrary collective processing are allowed. No phase data are supplied to the controller between uses. There is no discarded outcome. The apparatus can retain spent wires for their energy capacity. The cost $D$ counts the width of the **initial** coherent support, and excludes the number of pointer cells, discarded heat, timing hardware and gate complexity.

Let $D_{\min}(n,\epsilon)$ be the least such width for error at most $\epsilon$. The following bounds have constants independent of $n$ and $\epsilon$ for $n\ge1,\ 0<\epsilon\le1/8$.

```math
\boxed{D_{\min}(n,\epsilon)=\Theta\!\left(\sqrt{n\log(1/\epsilon)}+\log(1/\epsilon)\right).} \tag{1}
```

For fixed $n$, writing $\epsilon_D$ for the infimum error,
$$
\lim_{D\to\infty}-D^{-1}\log\epsilon_D=\tfrac12\log(2+\sqrt3).
\tag{2}
$$
For fixed $\epsilon\in(0,1/2)$ the width is $\Theta_\epsilon(\sqrt n)$. Exact implementation fails even for a ladder extending indefinitely upwards from a lowest occupied level. A mathematical benchmark with **two-sided unbounded** energy allows exact implementation. In that benchmark the minimum initial energy variance in the sense of an infimum is $n/2+\Theta(n^{2/3})$. [The separate proof](Variance.md) explains why the extra term is necessary. No physical negative-energy reservoir is proposed.

The sector method builds on the invariant measurement framework in [Navascués and Popescu, *How energy conservation limits our measurements*, especially Eq. 15](https://arxiv.org/pdf/1211.2101). The rest of this note derives the specialized reduction, estimates and implementation directly. No claim of priority is made.

## 2. An exact test via a noisy bit

Write $p_k$ for the initial energy law and $x$ for an input bit string. Purify the apparatus using a spectator of zero energy. The global pointer effects commute with total energy. The compression of the effect for transcript $y$ from total energy $\ell$ to the input is positive. Summing these compressions over $y$ gives

```math
H_\ell=\mathrm{diag}_x p_{\ell-|x|},
```

where $|x|$ counts excitations. This follows by projecting each basis input tensored with the initial apparatus. The projected vectors for distinct inputs remain orthogonal. If exact, the compressions for fixed $y$ sum to the rank-one $E_y$. Each is therefore $w_y(\ell)E_y$ with $w_y(\ell)\ge0$.

An exact average over stationary offsets requires exactness on each positive-weight component. Rank one forces the component effects to be proportional to their targets, and normalization plus linear independence fixes every multiplier at one. For a continuous mixture the same argument holds almost surely, by testing each effect on a basis of its kernel.

The product effects are linearly independent. Expanding the diagonal $H_\ell$ in this basis uses only coefficients depending on the string of $s$ signs. Indeed summing over $t$ on each wire gives the diagonal binary measurement with conditional probabilities

```math
K=\tfrac12\begin{pmatrix}1+q&1-q\\1-q&1+q\end{pmatrix},
```

with input bits indexing the rows and $+,-$ the columns. This invertible matrix already spans diagonal inputs. Thus the vector of shifted probabilities is $K^{\otimes n}w(\ell)$. With $z$ denoting a unit upward shift, so $`(zp)_\ell=p_{\ell-1}`$, define
$$
a=(1+\sqrt3)/2,\quad b=(\sqrt3-1)/2,\quad A=a-bz,\quad B=az-b .
$$
The inverse has diagonal $a$ and off-diagonal $-b$. Applying it one wire at a time gives the complete test
$$
\boxed{w_j=A^{n-j}B^j p\ \text{is nonnegative at every energy for }j=0,\ldots,n.} \tag{3}
$$
Here $j$ counts the negative signs. All sequences have sum one. If (3) holds at length $n$, it also holds for every shorter prefix by applying the forward channel with the other input bits fixed to zero. The inverse test is necessary for every apparatus with law $p$ and sufficient **for some apparatus** with that law. A diagonal mixed state with the same energy distribution need not suffice.

Already at length one, $`(Bp)_{\ell_0}=-b p_{\ell_0}<0`$ at the first occupied energy. This proves the obstruction. On an integer ladder without endpoints, length one requires the ratio of adjacent nonzero weights to lie between $r=b/a=2-\sqrt3$ and $1/r$. A normalized two-sided geometric law

```math
p^{(1)}_k=\frac{1-r}{1+r}r^{|k|},\qquad \sum_k p^{(1)}_k z^k=\frac1{A(z)A(1/z)}
```

passes. It **fails at length two**. The weight $`(A^2p^{(1)})_1=-r`$ would have to be negative. The same one-use apparatus cannot be presumed ready for a second independent use. The $n$-fold convolution $`p=(p^{(1)})^{*n}`$ passes at length $n$ since each factor can absorb one $A$ or $B$ with nonnegative result.

## 3. A causal construction

Start with the pure reference $\sum_k\sqrt{p_k}|k\rangle$. For a current law $p$ write $p_+=Ap,\ p_-=Bp$. For each total energy $\ell$ use the following map on occupied input columns $i=0,1$,

```math
|i,\ell-i\rangle\longmapsto
\sum_{s,t}\langle e_{st}|i\rangle
\sqrt{\frac{p_s(\ell)}{p_{\ell-i}}}\ |\ell\rangle\,|s,t\rangle.
\tag{4}
```

The old signal contributes its energy to the running reference. The last ket is a zero-energy pointer. Columns are orthonormal because $\sum_{st}p_s(\ell) E_{st}=\mathrm{diag}(p_\ell,p_{\ell-1})$. Zero denominators need no action on the occupied input. Complete the isometry arbitrarily within each sector.

Contracting (4) with the reference gives the target bra on the signal and the new pure reference with law $p_s$, also on inputs entangled with future wires. If a column is absent, the diagonal equation forces all $p_s(\ell)$ there to vanish, as each effect has strictly positive diagonal entries. The record may now be copied and used for feedback. Condition (3) for the remaining wires holds for either next law. Induction proves sufficiency and yields immediate, durable classical records. **The reference changes**. Its variance on each ideal step drops by $1/2$ since convolution by either signed filter adds $-ab=-1/2$ to the variance.

For finite hardware, retain only the initial levels $[-L,L]$ of $`p=(p^{(1)})^{*n}`$ and renormalize. Translate the origin by $L$. At step $j$ the occupied running energies now lie in $[0,2L+j]$. One can store a representative for each energy in the original ladder and $j$ spent wires. Use the same coefficients (4) computed for the untruncated ideal profiles, restricted to reachable columns. They remain isometric. There is no need for negative physical energies or access to future inputs. The resulting state on each prefix need no longer equal the ideal profile. The error analysis compares the entire sequence with a single change to the initial reference.

## 4. A uniform upper bound

Let $T_n(L)=\Pr_p(|k|>L)$ and take $T_n(L)=1$ for negative $L$. The trace distance between the two pure initial references is $\sqrt{T_n(L)}$. No subsequent operation can increase distinguishability. There is a second bound. For unshifted total energies $\ell\in[n-L,L]$ every input string has its required reference level inside the retained interval. In those sectors every output probability is the original contribution divided by $1-T_n(L)$. The common probability mass is therefore at least the ideal contribution from those sectors, which is at least $1-T_n(L-n)$ on every input. For $D=2L+1$,

```math
\epsilon_D\le\min\{\sqrt{T_n(L)},T_n(L-n)\}.
```

The generating function gives the elementary Chernoff estimate

```math
T_n(L)\le 2e^{-u(L+1)}(2-\cosh u)^{-n},\quad 0<u<\lambda=\log(2+\sqrt3).
```

For $u\le1/2$, $-\log(2-\cosh u)\le 2u^2$, by $\cosh u-1\le u^2$ and $-\log(1-x)\le2x$ for $0\le x\le1/2$. Use $u=\min(1/2,(L+1)/(4n))$. The first bound proves the upper order in (1). For fixed $n$, the second with any $u<\lambda$ gives the lower limit $\liminf -D^{-1}\log\epsilon_D\ge \lambda/2$. For even widths one may leave a level unused.

## 5. Why the edges still matter for approximate measurements

Use just the first wire, putting the rest in energy eigenstates and forgetting their outcomes. Let $F_{y,\ell}$ be the positive contribution to the implemented one-wire effect from sector $\ell$. Set $P_y=2E_y$ for the ideal one-wire rank-one projector and
$$
\delta_\ell=\sum_y\mathrm{tr}[(I-P_y)F_{y,\ell}].
$$
Each ideal outcome is impossible on the state $I-P_y$. Uniform accuracy thus implies $\sum_\ell\delta_\ell\le4\epsilon$.

Decompose each positive contribution into vectors $v$ with outer products summing to it. For each vector there is a complex ratio $\rho$ matching the components on the target ray with $|\rho|^2\le R=2+\sqrt3$. Then $`|v_0-\rho v_1|\le\sqrt{1+R}\|(I-P_y)v\|`$. The swapped components obey the same bound with the inverse ratio. Taking Euclidean norms across all the vectors and using sector completeness gives
$$
\sqrt{p_\ell}\le\sqrt R\sqrt{p_{\ell-1}}+\sqrt{1+R}\sqrt{\delta_\ell}
$$
and the reverse inequality with the two probabilities exchanged. Start at zero mass outside either edge and apply Cauchy–Schwarz to the iterated sum. For $`0\le k<D`$ put $d_k=\min(k,D-1-k)$. Then
$$
p_k\le 4\epsilon(1+R)\sum_{j=0}^{d_k}R^j,\qquad
\epsilon_D\ge\left[4(1+R)\sum_{k=0}^{D-1}\sum_{j=0}^{d_k}R^j\right]^{-1}. \tag{5}
$$
If independent classical mixtures of energy offsets are used, apply the inequality with the actual total defect on each component, then average before using the bound $4\epsilon$. The double sum is $\Theta(R^{D/2})$ by summing geometrically from each end. This proves the other half of (2) and the logarithmic lower bound of (1).

## 6. A test with an observable high harmonic

Testing the single coherence between the all-zero and all-one input strings would produce an exponentially small ideal response at large $n$. Instead, estimate a lower power on each of several groups and multiply the estimates.

On each wire prepare the equatorial state with Bloch angle $\theta+\phi_i$, where the independent offsets $\phi_i$ are uniform on the circle and known only to the tester. Withhold the common phase $\theta$ from the apparatus too. From the pointer signs form
$$
u_i=e^{-i\phi_i}(t_i+i s_i t_i)/\sqrt2.
$$
At the target the $u_i$ have modulus one and conditional mean $\beta e^{i\theta}$ with $\beta=q/\sqrt2=1/\sqrt6$. The law of $e^{-i\theta}u_i$ is independent of $\theta$ by shifting $\phi_i$ in the integral. For a group of $m$ signals let $U$ be the direction of their sample mean, a unit complex number. A zero mean has probability zero under continuous offsets. With $k$ a positive integer,

```math
\begin{aligned}
\mathbb E|U-e^{i\theta}|^2&\le4(1-\beta^2)/(m\beta^2)=20/m,\\
\Re\mathbb E[U^k e^{-ik\theta}]&\ge1-10k^2/m .
\end{aligned}
```

The first line follows by inserting the sample mean divided by $\beta$ between the two unit vectors and using the reverse triangle inequality. The second uses $|z^k-w^k|\le k|z-w|$ on the unit circle.

For the real apparatus **any** bounded function of the record and offsets, chosen independently of $\theta$, has expected Fourier degree at most $D-1$ as a function of $\theta$. Indeed conservation lets a common signal rotation be moved to the initial reference with opposite sign. Its matrix elements acquire only energy differences between occupied levels. This argument includes adaptive instruments with durable records. The ideal record has degree at most $n$ before scoring. One can therefore extract the $D$-th coefficient for $D\le n$ by averaging over $2n+1$ equally spaced common phases.

For a unit-bounded complex score the discrepancy of a Fourier coefficient is at most $2\epsilon$. A single group with $k=D$ gives
$$
2\epsilon\ge 1-10D^2/n.
$$
This already proves the fixed-error lower bound. For a smaller error take $D\le n/25$ and divide $D$ as evenly as possible into $g=\lceil25D^2/n\rceil\le D$ positive integers $k_i$. Rounding around their mean gives $\sum_i k_i^2\le D^2/g+g/4\le 5D^2/(4g)$. Use $20k_i^2$ signals for each group, at most $n$ altogether. The score $\prod_i U_i^{k_i}$ has ideal $D$-th coefficient equal to a product of factors each of modulus at least $1/2$. The actual coefficient vanishes. Thus
$$
\epsilon\ge 2^{-1-\lceil25D^2/n\rceil}.\tag{6}
$$
For $0<\epsilon\le1/8$ this gives $D=\Omega(\sqrt{n\log(1/\epsilon)})$ in this range. If $D>n/25$, (5) gives $\log(1/\epsilon)=O(D)$ and $n<25D$, which proves the same estimate. This completes (1).

For a simple finite comparison the script also uses two common phases $\pi/2\pm\alpha/2$ with no offsets. The number of positive $t$ signs ideally has binomial laws with parameters $(1\pm q\sin(\alpha/2))/2$. Their total variation distance is bounded above by $2\epsilon+\sin((D-1)\alpha/2)$ for $(D-1)\alpha\le\pi$. To see this, rotate the reference as above. The overlap of its two purifications has modulus at least $\cos((D-1)\alpha/2)$ by centering the occupied arc. The distance of the output distributions cannot exceed the pure-state trace distance plus the two errors. The two binomial probabilities cross at the middle count, allowing direct evaluation.

## 7. Practical scale and limits

The bounds in [the replay](results.txt) leave room for better constants. The lower column combines (5), the harmonic tests and a grid of binomial comparisons. The upper column uses the optimized geometric Chernoff bound. The finite numbers are floating point illustrations.

| Signals | Allowed block TV | Levels necessarily available, at least | Levels sufficient by construction |
|---:|---:|---:|---:|
| 1 | 0.01 | 3 | 13 |
| 10 | 0.01 | 3 | 35 |
| 100 | 0.01 | 6 | 91 |
| 1,000 | 0.01 | 15 | 283 |
| 10,000 | 0.01 | 45 | 891 |
| 10,000 | 0.000001 | 85 | 1,507 |

The diagnostic uses independent tester preparations, a separate phase standard, and no information channel from test settings to the controller beyond the signals. A repeatable nonzero harmonic above the calibrated apparatus bandwidth would force a review of those assumptions, the assigned energy law or an uncounted supply of coherence. A small harmonic can also mean that the device misses the desired batch target. Repeating a finite laboratory test requires independent resets or an explicit model of memory across batches. These are mathematical predictions. No observations of physical apparatus were used.

**Replay.** Run **python -B check.py** with NumPy and SciPy. The script checks the inverse transfer, an explicit failed reuse, energy-sector isometries at every prefix, all terminal effects through four signals, randomized estimators and the numerical bounds. Run **lean -DwarningAsError=true Block.lean** with the R79 Mathlib environment. The 15 [Lean statements](Lean-log.txt) cover the inverse, first-level obstruction, signed variance change, scalar opposite-phase cost, edge induction and aggregation inequalities. The operator reduction, tester design, asymptotics and contour estimates are written proofs. Reproducible numerical checks complement them.
