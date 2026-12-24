[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Move/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What does recovering a phase cost the record?

**Daniel John Murray · Bounded Observer R124 · Research draft · 25 December 2026**

[Overview](../README.md) · [Three-path test](../Shape/Examples.md) · [Geometry theorem](../Shape/README.md) · [Numerical experiment](../../../../papers/records-2026-12-25/Inside-R124/Move/check.py) · [Formal inequalities](../../../../papers/records-2026-12-25/Inside-R124/Move/Move.lean)

Prepare two paths. One is tagged with clock tick 0, the other with tick 5. The two possible messages differ only by a relative sign. A reader can recover the sign if it brings the two clock readings together. How much must the clock reading change, even if the reader uses arbitrary coherent processing?

We first answer for any finite number of paths, any label space with orthogonal record sectors and any nonnegative cost table. The two-tick case gives a sharp shift bound, even without an absolute time origin. Perfect recovery across several paths leads to a test of [when the costs admit Euclidean coordinates](../Shape/README.md).

## 1. An operational contract

Write $u_j=|j\rangle|x_j\rangle$ for orthogonal path inputs, $`0\le j<n`$. Record labels can repeat. Use the equiprobable phase messages

```math
 |\psi_l\rangle=n^{-1/2}\sum_{j=0}^{n-1}e^{2\pi i j l/n}u_j,\qquad 0\le l<n.
```

All paths start with the same ready apparatus. One common quantum operation produces an answer $l'$ and a surviving record label $z$. They must be jointly readable. Include any waste in an isometry $U$ and denote the commuting final projectors by $E_l$ and $Q_z$. This includes arbitrary joint measurements by adding classical output registers. Calibrate on the individual path inputs through exactly the same channel,

```math
 P_{jz}=\|Q_z Uu_j\|^2,\qquad
 R=\frac1n\sum_{j,z}P_{jz}c(x_j,z).
```

Here $c$ is the agreed output-displacement cost. The cost refers to the specified output record, not all intermediate operations. A hidden path tag, an answer-dependent restoration procedure or a final relabeling cannot improve the bound if the same complete operation is used on calibration trials. Changing the reader after being told that a trial is calibration would invalidate the test.

## 2. Exact reduction to conditional probabilities

At fixed stochastic matrix $P$, the best probability of recovering the entire phase symbol is
$$
 \boxed{S(P)=\frac1{n^2}\sum_z\left(\sum_j\sqrt{P_{jz}}\right)^2.} \tag{1}
$$
For the upper bound take the triangle inequality on each $E_lQ_z U|\psi_l\rangle$. Then apply the triangle inequality in the Euclidean space indexed by $l$ to the vectors with entries $`\|E_lQ_z Uu_j\|`$. Their norms are $\sqrt{P_{jz}}$. This gives (1) after summing over all labels and outcomes. No restriction on the sizes of the waste registers is used.

For equality send each input to $|j\rangle\sum_z\sqrt{P_{jz}}|z\rangle$. The path factors keep these images orthogonal, so the map extends to a unitary with extra blank space if needed. Read the inverse Fourier transform on the paths, leaving the record untouched. The correct amplitude for each $z$ is $\sum_j\sqrt{P_{jz}}/n$ for every input symbol. This establishes the optimum under unrestricted coherent controls. Conservation laws can restrict attainability. The cyclic construction below achieves it in its own conserving class.

Consequently **perfect recovery is equivalent, at optimum, to all path distributions being identical**. Indeed the right hand side is the average pairwise overlap of the square-root rows, which are unit vectors. If all rows are the same distribution, minimizing the cost reduces to
$$
 \inf_z\frac1n\sum_j c(x_j,z).
$$
No assumption about distance was needed. Rational input weights for this cost are implemented by repeating labels on distinct paths while testing the full phase alphabet.

A useful noise margin follows if $c\le C_0$. Put $q_z=\sum_jP_{jz}/n$ and $a_z=\sum_j\sqrt{P_{jz}/q_z}/n$ for nonempty sectors. At each $z$, use Cauchy–Schwarz on $(\sqrt{P_{jz}}-\sqrt{q_z})(\sqrt{P_{jz}}+\sqrt{q_z})$. This bounds the mean total variation from $q$ by $\sum_z q_z\sqrt{1-a_z^2}\le\sqrt{1-S(P)}$. Any actual success $s$ therefore implies
$$
 R\ge\inf_z n^{-1}\sum_j c(x_j,z)-C_0\sqrt{1-s}.
$$
Sharper bounds for a concrete table use the following certificate. If $\lambda\ge0$ and each $c(x_j,z)+\beta>0$ satisfies
$$
 \frac{\lambda}{n}\sum_j\frac1{c(x_j,z)+\beta}\le1
 \quad\text{for every }z, \tag{2}
$$
weighted Cauchy–Schwarz in (1) gives $R\ge\lambda s-\beta$. This can certify the optimum at imperfect success without solving for all possible unitaries.

## 3. Two paths and an intrinsic tick distance

Take two labels $a,b$ separated by $d$ in a metric, squared-distance cost and requested success $(1+C)/2$, $0\le C\le1$. Write $P_z,Q_z$ for the two calibration rows and $u_z,v_z$ for the distances from the two inputs to $z$. By (1), $\sum_z\sqrt{P_zQ_z}\ge C$. Use $d\le u_z+v_z$ and
$$
 (P+Q)(Pu^2+Qv^2)=(Pu-Qv)^2+PQ(u+v)^2 .
$$
Sum the square roots and apply Cauchy–Schwarz. The root mean squared shift obeys
$$
 \boxed{\sqrt R\ \ge dC/2 .}
$$
If a shortest segment contains points at fractions $p$ and $1-p$ of its length, where $2\sqrt{p(1-p)}=C$, this is attained. Put respective masses $1-p,p$ on these points from $a$ and $p,1-p$ from $b$. At the midpoint merge coincident outcomes. This construction uses only two outputs along the segment for every $C$.

For perfect recovery on a unit tick lattice, the best mean square is $d^2/4$ for even $d$ and $(d^2+1)/4$ for odd $d$. Indeed a common output needs distances summing to at least $d$, and the least sum of two integer squares occurs at the nearest split. For ticks 0 and 5 this gives **6.5 squared ticks**, above the continuous answer 6.25. The [Lean calculation](../../../../papers/records-2026-12-25/Inside-R124/Move/Move-log.txt) covers the distance and selected parity steps. The operator calculation in section 2 is a written proof.

For any intermediate target the exact discrete cost is the lower convex boundary, allowing success greater than requested, generated by
$$
 \left(2\sqrt{p(1-p)},\quad p k^2+(1-p)(d-k)^2\right),
 \qquad 0\le p\le1,\quad k=0,\ldots,d .
$$
Here the first coordinate is contrast. Each output carries weight $(P_z+Q_z)/2$ and posterior $p=P_z/(P_z+Q_z)$. A label off the chosen shortest segment is dominated by an integer split from that segment by the triangle inequality. Conversely average each proposed point with its reflection $k\mapsto d-k$, $p\mapsto1-p$. The two rows now normalize. Merging coincident outputs leaves cost fixed and can only increase contrast by Cauchy–Schwarz. This proves the boundary statement for both a line and a cyclic integer clock with $d$ chosen as its shortest separation.

### Exact lines and the cost of missing the midpoint

For coincident labels the best cost is zero at every required minimum contrast. The supporting-line formulas below assume $d>0$.

On a symmetric integer segment put $x=|d-2k|$ and let $z\le d^2$ be a real parameter. Choose the available $x^2$ nearest $z$. Set
$$
 b=(z-d^2)/4,\qquad t=\tfrac14\sqrt{(x^2-z)^2+4d^2(d^2-z)} .
$$
Then $R\ge b+tC$. Indeed at any tick $k$,
$$
 16(k^2-b)((d-k)^2-b)=((d-2k)^2-z)^2+4d^2(d^2-z)\ge16t^2 .
$$
Both factors are nonnegative. Apply the arithmetic–geometric mean inequality after weighting by the two probabilities, then sum over outputs. The nearest mirrored pair attains the line at posterior $p=(1+2dx/(2d^2+x^2-z))/2$ on the nearer side. This follows by equating the two weighted factors at the selected tick. Tied pairs can be mixed at equal slope. These are the supporting lines of the lower convex boundary above, with slopes running from zero at $z=d^2$ to infinity in the limit $z\to-\infty$.

In particular, take the smallest available $x$ and put $r=\sqrt{1-C^2}$. For $`0<dr\le x`$ the optimal pair has $p=(1+r)/2$ and
$$
 R_{\min}=\frac{d^2 C^2+(x-dr)^2}{4}.
$$
Use $z=2d^2+x^2-2dx/r\le x^2$ and the supporting line just derived. At perfect contrast the formula continues by the common-output result. On an odd tick separation $x=1$. Thus for distance five and a 99% answer ($C=0.98$), the minimum is about 6.002506 squared ticks. Going to certainty costs 6.5. This additional cost comes from the missing midpoint.

## 4. The reader need not know where the clock starts

Use an $M$-state clock with equally spaced energies. Its orthogonal cyclic time states are Fourier transforms of those energies. A shift $S$ by one tick is diagonal in energy. For an unknown common origin $m$, the branch inputs are $|0,m\rangle$ and $|1,m+d\rangle$. With degenerate auxiliary labels $k$ act as

```math
 \begin{aligned}
 |0,m\rangle&\mapsto\sum_k\sqrt{P_k}|0,m+k,k\rangle,\\
 |1,m+d\rangle&\mapsto\sum_k\sqrt{Q_k}|1,m+k,k\rangle .
 \end{aligned}
```

Use controlled shifts $S^k$ and $S^{k-d}$ on the respective branches. The amplitudes depend on the branch but the shifts require no $m$. The isometry extends in every energy sector with degenerate paths and auxiliary registers. A final $X$ read on the path gives success $(1+\sum_k\sqrt{P_kQ_k})/2$ for all origins. This attains the optimized displacement tradeoff using only energy-conserving unitaries. Conditional cyclic translations are assumed available. Their synthesis time and a possible prohibition on backward shifts would be additional constraints.

## 5. An operational distinction

Interference visibility and which-path information have a substantial experimental and theoretical history. See [clock interferometry](https://arxiv.org/abs/1105.4531), [the laboratory comparison](../Lab/README.md) and [finite autonomous clocks](https://arxiv.org/abs/1607.04591). Here we specify a different control question. How far must the surviving **record reading** move when the phase must be recovered on every trial? If the phase reader has unrestricted access to a different spare memory and its displacement is never counted, the meaning of the cost changes. A bound on answer alphabet size alone does not impose the tick bound.

[Three labels that defeat all pair tests](../Shape/Examples.md) · [Recovery code](../../../../papers/records-2026-12-25/Inside-R124/Move/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R124/Move/check.txt)
