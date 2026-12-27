# How many pairs must the observer compare?

**Daniel John Murray · R252 · 27 December 2026 UTC · Proof on paper**

[Guide](README.md) · [The apparatus and identification theorem](Scale.md) · [Exact checks](cuts.txt)

An observer can prepare each of ten settings and count outcomes one setting at a time. Comparing two states also requires joint access. Which of the 45 pairs must meet?

**Nine suffice. Eight cannot guarantee the answer.** This holds for the measurements specified below. For specially chosen models and other measurements the cost can be different.

## 1 · The measurement model

Use [the same finite positive target, one fixed port and unknown source strengths](Scale.md). Fix $m$ distinct settings. We have exact probabilities $P_i,Q_i$ at each setting and may request the squared overlap $F_{ij}$ of any two. A request reveals one exact number. Repeated preparations to estimate that number are a separate cost.

For $m\geq 2$, a connected graph of requested pairs suffices for the full-data test and reconstruction. Conversely, with $r=m$ visible energies, for generic choices of the settings **every disconnected graph admits a rival with more visible energies** and the same available readings. Here generic means outside a finite union of proper algebraic zero sets in the distinct positive shifts, for any fixed distinct positive energies and positive normalised weights. No upper bound on the rival's dimension is supplied to the observer.

Thus $m-1$ is the sharp worst-case number of comparisons to reach the same identification verdict and spectrum as all pair readings. Even adaptive pair choices cannot guarantee less. This is a cost within the specified experiment. It is not a universal lower bound for quantum measurement.

## 2 · Connecting the settings

Write $f_i=u_i^2=Q_i/P_i=s_iB(s_i)$. This is strictly increasing in the shift because every term $s/(\lambda+s)$ is strictly increasing. Repeated strengths can be identified and removed. For each measured edge the [strength-ratio formula](Scale.md) fixes $g_j/g_i$. Multiplying along paths in a spanning tree gives all strengths up to a common unit, hence also $s_i=g_i u_i$ up to that unit.

Put $y_i=u_i x_i$ and $H_{ij}=\langle y_i,y_j\rangle$. The vectors have coefficients $s_i/(\lambda+s_i)$ multiplying the port components. Thus $\langle d,y_i\rangle=f_i$ and $K y_i=s_i(d-y_i)$. The diagonal is $H_{ii}=f_i(1/P_i-1)$. For distinct indices, symmetry of the energy form gives

$$
 H_{ij}=\frac{s_j f_i-s_i f_j}{s_j-s_i},\qquad
 M_{ij}=\langle y_i,K y_j\rangle=s_j(f_i-H_{ij}).
$$

This recovers every missing overlap through $G_{ij}=H_{ij}/(u_i u_j)$. The denominator $s_j-s_i$ warns of numerical sensitivity near a repeated setting. An exact guarantee does not specify a good noisy design.

## 3 · Why a missing connection can change the answer

Start with $r=m$. Both $H$ and $M$ are positive definite since the vectors are independent. The port is in their span. With $f$ a column, define

$$
 c=H^{-1}f,\qquad \delta=1-f^T H^{-1}f .
$$

Here $\delta=0$. Choose any nonempty proper group of indices $S$ with no measured pair crossing to its complement. Multiply all shifts in $S$ by $a$ near one. Keep $f$ and all diagonals of $H$ fixed. Recompute the off-diagonal entries and $M$ by the preceding formulas. These matrices remain real symmetric and positive definite for a small enough change. All within-group readings are unchanged on both sides of the cut.

**Claim.** Generically $\delta'(1)\ne0$ simultaneously for every such cut. Differentiating the inverse gives $\delta'(1)=c^T H'(1)c$. For $i\in S$, $j\notin S$,

```math
 H'_{ij}(1)=\frac{s_i s_j(f_i-f_j)}{(s_j-s_i)^2}.
```

Entries on the same side have derivative zero. To check that cancellation cannot be an identity, write $d=\sum_i c_i y_i$ in the original target. Clearing the denominators gives the identity in $z$

$$
 1-\sum_i \frac{c_i s_i}{z+s_i}
 =\frac{\prod_{l=1}^m(z-\lambda_l)}{\prod_{i=1}^m(z+s_i)}.
$$

The numerator is monic and vanishes at all $m$ visible energies. In particular $c_i$ equals minus the residue of the right side at $-s_i$ divided by $s_i$.

Vary the original shifts before the cut perturbation. Let one pair $s_i,s_j$ across the cut approach the same positive value while the others stay apart. Both coefficients have simple poles in the difference with nonzero leading coefficients. The derivative entry above has a simple pole too, since $f(s)=sB(s)$ has strictly positive derivative. The term $`2c_i c_j H'_{ij}(1)`$ has a third-order pole. Every other nonzero term contains at most one singular coefficient and a bounded derivative entry. Therefore the rational function $\delta'(1)$ is not identically zero. Excluding its numerator zero set for each of the finitely many cuts proves the claim. A symmetric exception with zero derivative is tested below.

**Constructing the rival.** Choose the side of $a=1$ giving $\delta>0$. Realise $H$ as the Gram matrix of $m$ independent columns of $Y$. Take a new perpendicular unit vector $v$ and $`d=YH^{-1}f+\sqrt{\delta}\,v`$. Then $d$ has unit norm and the required inner products. In the basis $[Y,v]$ prescribe the matrix of the Hermitian form of $K$ with the changed shifts $s$ as

```math
 \begin{pmatrix} M & \sqrt{\delta}\,s \\ \sqrt{\delta}\,s^T & b\end{pmatrix},
 \qquad b>\delta\,s^T M^{-1}s.
```

The Schur complement gives positivity. Taking inner products with every basis vector proves $K y_i=s_i(d-y_i)$.

Take $g_i=s_i/u_i$ and $x_i=y_i/u_i$. Then $Kx_i=g_i(d-u_i x_i)$, $\langle d,x_i\rangle=u_i$ and the norms give the original source probabilities. These are genuine ground states by positivity of the target. The port increases the Gram rank, hence there are exactly $m+1$ visible energies in this $(m+1)$-dimensional target. The original had $m$. Every recorded edge and individual probability is unchanged.

This works for every disconnected transcript on the same generic instance. An adaptive rule querying fewer than $m-1$ distinct pairs leaves a disconnected graph and receives the same answers along the same path in a rival. This proves the lower bound. The argument does not cover adding settings, calibrated strength ratios, a known dimension cap or other joint measurements.

## 4 · The smallest example

Two settings suffice to see the difference. Each row gives one model. Strengths are $s_i/\sqrt{f_i}$.

| Model | Energies | Port weights | Shifts |
| --- | --- | --- | --- |
| A | $1,11$ | $1/2,1/2$ | $1,11$ |
| B | $19-4\sqrt{22},3,19+4\sqrt{22}$ | $1/8,3/4,1/8$ | $1,9$ |

In both, the first and second moments of $s_i/(\lambda+s_i)$ are $(7/24,37/288)$ and $(17/24,157/288)$ at the two settings. Consequently $(P_1,Q_1)=(84/121,49/242)$ and $(P_2,Q_2)=(204/361,289/722)$. A single pair comparison separates them. Their squared overlaps are about 0.942521 and 0.914856. Only A has exhausted the visible spectrum at two settings.

[Exact arithmetic](cuts.py) checks the moments and squared overlaps, then constructs rivals across cuts using rational Gram matrices. [Lean](Record.lean) checks selected identities including the finite change of a cross entry.

## 5 · An exception where fewer comparisons actually work

Take three equal weights with both energies and shifts $(1/2,1,2)$. The cut isolating the middle setting has zero first derivative. A determinant resolves this case exactly.

Measure **only the outer pair** in addition to the individual counts. The ratio formula fixes the two outer shifts up to scale. In those units the shifts of any rival must be $(1/2,a,2)$ with $`1/2<a<2`$ by strict response ordering. The observed $f$ is $(31/90,1/2,59/90)$ and the diagonal of $H$ is $(361/2700,29/108,1201/2700)$. The off-diagonals are forced by section 2. For the augmented Gram matrix $J$ with last column $(f,1)$ one finds

$$
 (a-2)^2(2a-1)^2 \det J =
 -\frac{7}{1822500}(a-1)^2(394a^2+723a+394).
$$

Only the middle row and column vary. Each determinant term has at most two varying factors with linear numerators and denominators, so the left side after clearing has degree at most four. [Five exact evaluations](cuts.py) certify the identity. The Gram determinant must be nonnegative. This forces $a=1$ and all the missing overlaps. The original three columns are independent and exhaust the visible spectrum. Thus **one comparison suffices here**, despite the disconnected graph. The [formal sign step](Record.lean) assumes the quartic identity and nonnegative determinant.

The worst-case cost and the cost for a particular physical system are different questions. A useful next test for a particular transcript is whether positivity alone pins down the missing relative scales.
