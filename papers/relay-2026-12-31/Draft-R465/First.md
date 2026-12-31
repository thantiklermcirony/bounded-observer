# Eight sites can expose a hidden winding

**R465 · Daniel John Murray · Written argument for review · 30 December 2026**

[What the previous test assumed](../Draft-R464/Finite.md) · [Earlier winding question](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-29/Inside-R337/Winding.md) · [Calculation](patch.py) · [Log](patch.txt)

Can an observer certify the seven-step range without already possessing a bound on every link length? Under a positivity condition and access to boundary phases, an exact answer costs one extra real contrast. Any fixed positive measurement tolerance changes the answer completely.

## Experiment

Use a cubic periodic room of side $N\ge4$ with the vertex stiffness of R464. Suppose the **whole untwisted stiffness** is known and has exactly the seven allowed positive displacements, their reverses and the diagonal. Assume translation-independent additive link energies with real positive semidefinite $d$ by $d$ matrices on a fixed cover. Any finite range is allowed, without a known bound. A link of displacement $v$ contributes

```math
 \sum_x \|A_v^{1/2}(f_x-f_{x+v})\|^2 .
```

Here complex fields denote ordinary real quadratures, and energy uses no factor one half. Representatives count each undirected bond once. The off-diagonal coefficients of the untwisted operator are negatives of sums of positive matrices. No cancellation can hide another nonzero residue. Orient each visible link so $v=s+Nz$ with $`s\in\{0,1\}^3\setminus\{0\}`$ and integer winding vector $z$. Keep $s=0$ for invisible whole-period links, choosing one of each pair of opposite displacements. The exact zero displacement can be discarded.

Impose $f_{x+Nw}=e^{i w\cdot\theta}f_x$. This couples to **actual boundary crossings**, an additional operation on the cover. Applying phases to endpoints after forgetting the winding would not implement this test. Load the same unit internal vector on the eight sites $`x\in\{0,1\}^3`$ with amplitude $1/\sqrt8$, zero elsewhere. Average over an orthonormal internal basis. Let $D(\theta)$ be the change in the mean energy from the untwisted room. Then

```math
 D(\theta)=\frac1{4d}\sum_{s,z} m_s\,t_{s,z}\,[1-\cos(z\cdot\theta)],
 \quad m_s=\prod_i(2-s_i),\quad t_{s,z}=\mathrm{tr}\,A_{s+Nz}.
```

Only links whose two endpoints lie inside the patch can change their energy. Exactly $m_s$ directed starts contribute for each displacement. Because $N\ge4$ no extra ordinary wrap occurs between two patch sites in the selected orientation. This includes the eight starts of each whole-period term. The factor two in the changed cross term and the normalization by eight give the stated coefficient.

If $1,\theta_1/(2\pi),\theta_2/(2\pi),\theta_3/(2\pi)$ are rationally independent, every nonzero winding gives a strictly positive multiplier. Thus **$D(\theta)=0$ if and only if all nonzero winding weights vanish**. A continuously sampled uniform phase triple has this property almost surely by the countable union of exceptional planes. A finite list of rational-turn phases can be defeated by a common multiple. Even a complete untwisted measurement alone leaves a full-period link invisible.

This counts a population comparison with a specified calibrated preparation. Neither an exact irrational control nor exact zero can be certified by finite noisy readings. R337 treated unrestricted Hermitian hoppings and reconstruction with bounded support. This test uses positivity and asks only about a specified support.

## Finite precision

Let $T=\sum_{z\ne0,s}t_{s,z}$ and $`J=\sum_{z\ne0,s}\|z\|^2 t_{s,z}`$. With a uniform independent phase triple,

```math
 T\le4d\,\mathbb E D,\qquad J\le4d\,\Delta_\theta D(0)
```

by integrating the cosines or differentiating. For the true acoustic polynomial $Q$ and the inferred shortest-link polynomial $Q_0$, expansion gives

```math
 \|Q(p)-Q_0(p)\|_{\rm op}
 \le (N^2+2\sqrt3N)\|p\|^2 J .
```

Indeed $`\|A_v\|_{\rm op}\le t_{s,z}`$, $`\|s\|\le\sqrt3`$ and $`\|z\|\le\|z\|^2`$ on nonzero integer points. The curvature of the contrast would control the error without a range promise. Measuring a derivative is itself a stronger resource than observing a finite number of values.

If a tail bound $`\sum_{s,z}\|z\|^{2+\delta}t_{s,z}\le B`$ with $\delta>0$ is known, Hölder gives

```math
 J\le T^{\delta/(2+\delta)} B^{2/(2+\delta)}
 \le (4d\,\mathbb E D)^{\delta/(2+\delta)} B^{2/(2+\delta)} .
```

A uniform mean remains a population quantity. For independent exact random settings and bounded $B$, $0\le D\le4B/d$ since $m_s\le8$ and $T\le B$. Hoeffding gives an upper bound on the mean by adding $(4B/d)\sqrt{\log(1/\beta)/(2n)}$ to the mean of $n$ trials at one-sided error probability $\beta$. Bounded additive instrument error can be added separately. No estimate of $B$ follows merely from the observed contrast.

**Failure without the tail.** Add a single invisible link $v=Nq e_1$ with matrix $P/(Nq)^2$, for a fixed unit-trace rank-one projection $P$ and arbitrarily large integer $q$. Its acoustic contribution is exactly $p_1^2P$ while
$$
 \sup_\theta D(\theta)=4/[d(Nq)^2]\longrightarrow0.
$$
Even the entire twisted stiffness changes by at most $4/(Nq)^2$ in operator norm at every setting. Thus no uniform positive tolerance on stiffness data alone controls the acoustic limit over this family. A bounded second moment by itself still permits the example. At a fixed higher moment the choice $A_v=q^{-2-\delta}P$ realizes the power $\delta/(2+\delta)$ in the mean-contrast estimate.

## What the observer can actually read

The [five-site patch](Small.md) minimizes the footprint for this bond-by-bond contrast. A [reference-based reading](Return.md) or a [single sector bit](Sector.md) can estimate the energy under distinct frequency promises. The [general reconstruction theorem](Main.md) uses more coherent access, works without the seven-step restriction, and accounts for repeated wave queries.
