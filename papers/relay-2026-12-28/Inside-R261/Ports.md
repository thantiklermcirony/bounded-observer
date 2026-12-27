# The best possible release through fresh contacts

**R261 · Exact worst-input transfer and a construction using two directions at a time**

[Guide](README.md) · [Returning modes](Feedback.md) · [Local propagation](Walk.md) · [Replay](ports.py) · [Results](ports.txt)

Suppose an excitation occupies any superposition of $K$ internal modes. At contact $j$ one chosen internal direction can transfer a fraction at most $p_j<1$ of its probability to a new empty outgoing mode. It never returns. Allow arbitrary lossless internal rotations and coherent access to the whole outgoing record. All settings are fixed independently of the unknown input. The schedule is known in advance.

**Question.** How much probability of successful release can the best such device guarantee on every unit input?

## 1 · Answer

Set $h_j=-\log(1-p_j)$, sort in decreasing order for the formula, and pad with zeros as needed. Define

```math
H=\min_{0\le k<K}\frac{\sum_{j>k} h_j^\downarrow}{K-k}.
```

The optimal guaranteed probability is

$$
\boxed{\quad 1-e^{-H}.\quad}
$$

It is zero if fewer than $K$ contacts have positive strength. One very strong contact can fail to help the worst input. With three directions and log strengths $6,0.12,0.10,0.08$, the answer is $1-e^{-0.15}\simeq0.139292$. The first strength can be made arbitrarily large without raising that guarantee.

For $n\ge K$ identical contacts with positive $p$, the optimum is $1-(1-p)^{n/K}$. With eight directions and 1% at each contact the first integer reaching 95% is **2,385**. This resource assumes arbitrary internal mixing and fresh empty outputs. A local wave network can obey the much stronger [propagation bound](Walk.md).

## 2 · Converse

Write $A$ for the map from the initial input to the remaining internal amplitudes and $Y$ for the rows emitted to date. Then $A^\dagger A+Y^\dagger Y=I$. Each step combines a unitary with a contraction along one direction. It is invertible on the interior since $p_j<1$.

Fix $`k<K`$. Take a $(K-k)$-dimensional input subspace annihilated by the outgoing rows of the $k$ largest contacts. Such a subspace exists by rank, even when those rows depend on previous settings. The chosen contacts lose nothing from this subspace. For any other contact take an orthonormal basis of its currently propagated image. On that basis the contraction changes the squared volume by the determinant of $I-p'vv^\dagger$ with $p'\le p_j$ and $`\|v\|\le1`$, where $v$ represents the projected direction. This determinant is at least $1-p_j$. Multiplying along the trajectory bounds the final squared volume below by $\exp(-\sum_{j>k}h_j^\downarrow)$. At least one squared singular value on the subspace reaches its geometric mean. Optimizing in $k$ shows that some input retains probability at least $e^{-H}$.

## 3 · Constructive attainment in the supplied order

At a minimizing index $k$, adjacent comparisons give $h_k^\downarrow\ge H\ge h_{k+1}^\downarrow$, omitting the left comparison for $k=0$. At $k=K-1$ the right comparison follows directly from the tail sum. Thus $g_j=\min(h_j,H)$ satisfies $\sum g_j=KH$. Use these strengths in the original order. If $H=0$ the zero device suffices.

Maintain squared singular values of the interior map consisting of completed values $B=e^{-H}$, at most one partially completed $A=e^{-r}$ with $`0<r<H`$, and unused ones. Here $A$ denotes a scalar for this construction. A step of log strength $g$ fits directly into a partial or unused direction if $r+g\le H$. Otherwise it overlaps a partial and one unused direction. Write $d=e^{-g}$ and choose the unit direction $(\sqrt t,\sqrt{1-t})$ in those two left singular directions, where

$$
t=\frac{(A-B)(d-B)}{B(1-d)(1-A)} .
$$

The numerator is nonnegative. Denominator minus numerator is $(1-B)(B-Ad)\ge0$. The new pair of squared singular values has determinant $Ad$ and trace

$$
A+d+(1-d)(1-A)t=B+Ad/B .
$$

Hence they are $B$ and $Ad/B=e^{-(r+g-H)}$. Rotate inside the two modes to diagonalize their remaining row Gram matrix. This completes one direction and keeps at most one partial. All steps respect their strength caps. The sum rule ensures that all $K$ values finish at $B$. In particular three contacts of log strength one can serve two directions exactly. The middle contact puts weight 0.235003712 on the partially used direction.

## 4 · Meaning of transfer

At the optimum $Y^\dagger Y=(1-e^{-H})I$. For nonzero probability the outgoing map divided by the square root of that probability is an isometry. The receiver can check for the excitation without learning the arrival time, then invert the isometry on its image. Success is independent of the input and preserves entanglement with an untouched reference. The vacuum is a marked erasure.

For $K\ge2$ an exact heralded decoder for an arbitrary unknown state cannot succeed on a common vacuum branch. A nonzero positive output from that branch would have to lie in the one-dimensional span of every pure input, which is impossible. Here every input has a nonzero vacuum probability because each interior contraction is invertible. Thus the escape optimum also bounds exact heralded recovery. For $K=1$ the formula describes physical transfer of the excitation. A known state can be prepared locally.

## 5 · Relation to existing results

The optimum can also be deduced from existing spectral theory. The multiplicative singular-value theorem relates logarithms of singular values of products to additive eigenvalue data. [Klyachko](https://doi.org/10.1016/S0024-3795(00)00219-6), [Fulton, section 10.6](https://arxiv.org/pdf/math/9908012#page=38). For rank-one log losses the corresponding frame problem has prescribed squared lengths $h_j$. The least-majorized spectrum already contains the tail average used above. [Massey and Ruiz](https://arxiv.org/pdf/0710.1258#page=4). For constructive eigenvalue methods see [Cahill and colleagues](https://arxiv.org/abs/1106.0921). R250 used related product methods for monitored return. Here the objective is uniform outward transfer. The two-direction recipe supplies a direct implementation and proof under capped contact strengths.

[The replay](ports.py) tests 432 schedules and shuffled copies, random complex devices, the extremizing construction and the decoder on a reference pair. The calculation provides no values of $p_j$ for a particular physical horizon. In particular a final energy fraction observed in one wave simulation is not a per-contact transfer cap.
