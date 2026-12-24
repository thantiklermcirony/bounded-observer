[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Reference/Cost.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What must the second clock bring?

[Physical model and decision](README.md) · [Pointer and pressure](Pointer.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.py) · [Lean](../../../../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean)

The decision theorem reduces the late observer's problem to a property of the blank state **before** the signal is written. For an $m$-level reference the recoverable fraction is
$$
 V=2\sum_{i=0}^{m-2}|\langle\uparrow,i|\rho|\downarrow,i+1\rangle|.
$$
We ask how much entanglement the preparation needs and how that answer changes when we restrict fluctuations in the matter load.

Use concurrence for a pure qubit-reference state, $C=2\sqrt{\det\rho_{\rm witness}}$, and the minimum average of this quantity over pure decompositions for mixed states. This is the qubit case of the convex roof described by Rungta and Caves, *I-concurrence and tangle for isotropic states* (arXiv quant-ph/0208002). It counts entanglement of the supplied state with the specified tensor split. It is not an energy, time or gate count.

Write a pure state as $|\uparrow\rangle u+|\downarrow\rangle v$, with $`\|u\|^2+\|v\|^2=1`$. Then

```math
 V=2\sum_i|u_i v_{i+1}|,\qquad
 C^2=4(\|u\|^2\|v\|^2-|\langle u,v\rangle|^2).
```

An empty sum is zero. Unless stated otherwise $m\ge2$.

## 1. Two sharp endpoint prices

**Separable preparations.** A product state has $u=a x$, $v=b x$ with $`\|x\|=1`$. Hence
$$
 V=2|ab|\sum_{i=0}^{m-2}|x_i x_{i+1}|
 \le\cos(\pi/(m+1)).
$$
Indeed on a path of $k$ entries, the sum of consecutive products of a nonnegative unit vector has maximum $\cos(\pi/(k+1))$. The normalized maximizing vector is

```math
 z_i=\sqrt{\frac{2}{k+1}}\sin\!\left(\frac{(i+1)\pi}{k+1}\right),
 \qquad 0\le i<k .
```

To see this, put $z_{-1}=z_k=0$ and $d=\cos(\pi/(k+1))$. The sine recurrence gives $z_{i-1}+z_{i+1}=2dz_i$. Split each product as
$$
 x_ix_{i+1}\le \frac{z_{i+1}}{2z_i}x_i^2+
                \frac{z_i}{2z_{i+1}}x_{i+1}^2 .
$$
After summing, each square has coefficient $d$. Equality is attained at $z$. The case $k=1$ is immediate. The vector normalization follows by summing the cosines at the nontrivial $`(k+1)`$st roots of unity. The formal path certificate in [Lean](../../../../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean) uses $v_i=z_{i-1}/(2z_i)$ as scalar weights.

Choose a balanced witness and that reference vector. Convexity of $V$ extends the upper bound to all separable states. A common phase average over $e^{itQ}$ preserves $V$ and separability because these unitaries are products and the observed matrix entries are within equal-charge sectors. Thus even a preparation with no absolute phase standard attains the separable bound given the required relative calibration.

**Unit visibility.** The identity
$$
 1-V=|u_{m-1}|^2+|v_0|^2+
      \sum_{i=0}^{m-2}(|u_i|-|v_{i+1}|)^2
$$
forces balanced witness populations at $V=1$. Write $x_i=\sqrt2|u_i|=\sqrt2|v_{i+1}|$ on the remaining $m-1$ entries. This is a unit vector. Applying the path inequality a second time gives
$$
 2|\langle u,v\rangle|\le\sum_i x_i x_{i+1}\le\cos(\pi/m),
 \qquad C\ge\sin(\pi/m).
$$
The sum uses only existing neighbors. Aligned real amplitudes from the normalized sine vector on $m-1$ entries attain the lower bound. A mixed state of unit visibility has only unit-visibility components of positive weight in any pure decomposition, by convexity and $V\le1$. Thus the same lower bound holds for its concurrence. Averaging the optimal pure state over common phase keeps $V=1$ and cannot raise its preparation cost, so the lower bound is attained by an invariant mixed state too.

A very large reference can make the minimum concurrence small. This relies on occupation of several values of $Q$. If only **one** charge is allowed, a pure state with $V=1$ is an equal superposition in a single matched pair. It has $C=1$. For a mixed state supported in that sector, every pure component of any decomposition lies in the same sector by positivity. The same cost follows.

## 2. A sharp two-level price including stress fluctuations

For $m=2$ order the states as $\uparrow0,\uparrow1,\downarrow0,\downarrow1$. Their charges are $0,2,-2,0$. Define $s_Q=\mathrm{Tr}(\rho Q^2)/4$. This is the probability of occupying the two outer sectors, which do not carry signal in the averaged experiment. It is a second moment. For zero mean charge it is a quarter of the variance. On the storage plateau the corresponding squared material perturbation has mean $4b^2 s_Q$ in units of $(P_0a^{-4})^2$.

**Theorem.** The entire achievable region is $s_Q\ge0$, $V\ge0$, $s_Q+V\le1$. At fixed values the minimum concurrence is
$$
 \boxed{C_{\min}(V,s_Q)=\max(0,V-s_Q).}
$$
In particular a measured visibility above the normalized second moment certifies entanglement under the stated model. If the load is unmeasured, the sharp bound is $\max(0,2V-1)$.

**Proof.** For pure amplitudes $(a,b',c,d)$, $V=2|ad|$, $s_Q=|b'|^2+|c|^2$, $C=2|ad-b'c|$. The arithmetic-geometric mean and reverse triangle inequalities give $V\le1-s_Q$ and $C\ge V-s_Q$. Convexity of $V$ and linearity of the second moment give the same inequalities for the mixed-state convex roof.

The following four preparations attain every point by mixing. All have zero mean charge and no marginal sign signal.

| Preparation | $V$ | $s_Q$ | $C$ |
|---|---:|---:|---:|
| Balanced product of the two systems, averaged over common phase | 1/2 | 1/2 | 0 |
| Equal positive superposition in charge zero | 1 | 0 | 1 |
| Equal classical mixture of the two outer levels | 0 | 1 | 0 |
| Equal classical mixture of the two charge-zero levels | 0 | 0 | 0 |

Use respective weights

```math
 2\min(V,s_Q),\qquad (V-s_Q)_+,\qquad (s_Q-V)_+,\qquad 1-V-s_Q .
```

The relevant coherences have the same phase. The resulting visibility is therefore the weighted mean, and the ensemble concurrence upper bound equals the lower bound. This proves both feasibility and optimality. With only a ceiling $s_Q\le L$, choose $s_Q=\min(L,1-V)$ to obtain $C_{\min}=\max(0,2V-1,V-L)$.

This result counts fluctuations in the extra storage term. A constant background and any separate pointer still contribute to the full gravitational constraint. No bound on the energy of manufacturing the preparation follows.

## 3. An exact tradeoff at arbitrary finite dimension

Here is a one-parameter construction of the optimal visibility at any allowed mixed-state concurrence budget, without an ansatz about which sectors are populated. Define the upper shift matrix $S_{i,i+1}=1$ with other entries zero. For $\lambda>0$ take nonnegative unit left and right leading singular vectors $x,y$ of $S+\lambda I$. Set
$$
 T=x^Ty,\qquad
 C_\lambda=\sqrt{1-T^2},\qquad
 V_\lambda=x^TSy .
$$
Add the two endpoint pairs $(0,\cos(\pi/(m+1)))$ and $(\sin(\pi/m),1)$. Include the origin. Form the convex hull of all these points in the $(C,V)$ plane. **The largest ordinate in this hull with abscissa at most the budget is the optimal visibility.** Only two points need be mixed. A pure point on the curve uses $u=x/\sqrt2$, $v=y/\sqrt2$.

**Balanced pure states.** For any such state set $T=2|\langle u,v\rangle|=\sqrt{1-C^2}$. Taking componentwise absolute values gives the bound

```math
 V+\lambda T\le\|S+\lambda I\|_{\rm op}.
```

The displayed singular pair saturates it. Its $T$ is continuous for $\lambda>0$. Indeed the squared singular problem has a symmetric tridiagonal matrix with positive neighbor entries. A maximizing vector can be taken nonnegative. The eigenvalue equation then forbids any zero component, and the recurrence determines the full vector from its first entry. The top singular vectors are therefore unique after choosing positive signs and vary continuously by compactness. Comparing the optimality inequalities for two different $\lambda$ shows that $T$ is nondecreasing.

As $\lambda\to\infty$, comparison with $x=y$ forces $T\to1$. As $\lambda\downarrow0$, comparison with the full-visibility sine construction forces $V_\lambda\to1$ and $T\ge\cos(\pi/m)$. Every limit point must satisfy the opposite bound on $T$ from Section 1, hence $T\to\cos(\pi/m)$. At the high-$`\lambda`$ end, comparison with the zero-cost sine pair and the bound for $x=y$ likewise give $V_\lambda\to\cos(\pi/(m+1))$. Thus every intermediate balanced concurrence through $\sin(\pi/m)$ is covered. At a given such concurrence the supporting inequality bounds every competitor by the corresponding $V_\lambda$. Larger budgets already allow $V=1$.

**Imbalance and mixtures.** For a pure state with both components nonzero put $`p=2\|u\|\|v\|`$. Replacing the two norms by $1/\sqrt2$ and retaining their directions gives a balanced state. Both original $V$ and original $C$ equal $p$ times their balanced values. Thus this point is achieved for no greater cost by mixing the balanced preparation with a zero-cost zero-visibility state. A vanishing component gives the origin. In an arbitrary decomposition of a mixed state the visibility is at most the average of its component visibilities. Apply the preceding argument to a decomposition attaining the minimum concurrence. Existence follows from finite-dimensional compactness of the convex hull of pure-state projectors paired with their continuous cost. This proves the upper bound.

Conversely all curve preparations have nonnegative real coherences in the relevant entries. Mixing them yields the average visibility at no more than the average concurrence. The upper boundary of a compact planar convex hull uses at most two original points on a supporting line. Averaging the resulting state over common phase also retains the score at no greater cost. This proves attainability for the budget problem. It does not assert uniqueness of the decomposition.

The exact two-level load result in Section 2 is a stricter problem. The arbitrary-size curve here imposes no additional constraint on the distribution of $Q$.
