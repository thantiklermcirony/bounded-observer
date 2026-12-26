# What a bounded local apparatus can see

**Daniel John Murray · The Bounded Observer · R203 · 26 December 2026**

[Guide](README.md) · [One pair of translations](Cone.md) · [Consequences for matter](Orbit.md) · [Access cost](Cost.md)

R202 used a polynomial shell representation for ideal point fields. Here the tested observables can be bounded and confined to finite spacetime regions. One suitable wedge suffices. We obtain analyticity in **one** rapidity, including a bound on finite differences of integrated readings. We then specify precisely when a fixed finite set of local sources sees a full finite rank almost everywhere. A label that sorts the final states arbitrarily is outside the analyticity result.

## 1 · Two strips from one region

Take one pair of directions as in [Cone §§1–2](Cone.md), the spectral projection measure $E$ of translations, and the wedge modular group $D(t)$. Assume that any bounded local observable $A$ under consideration can be translated by $a$ into the wedge algebra and by $b$ into its commutant. The spacetime localization and opposite-wedge commutation in [Clocks](Clocks.md) suffice. We need no equality between the opposite wedge and the full commutant.

Write $\psi=A\Omega$. By Tomita theory $`U(a)\psi\in\mathrm{Dom}\,\Delta^{1/2}`$ and $`U(b)\psi\in\mathrm{Dom}\,\Delta^{-1/2}`$. For example, $`\|\Delta^{1/2}U(a)\psi\|=\|A^*\Omega\|`$. By spectral calculus $D(t)U(a)\psi$ extends holomorphically to $`0<\mathrm{Im}\,t<\pi`$ and continuously to the edges. Its norm is at most $`\|A\|`$ by interpolation of the two endpoint moments of the spectral measure of $\Delta$. The other vector gives the lower strip.

For any compact spectral set $K$, the following vector on the real axis has a two-sided continuation,

$$
 E(K)D(t)\psi=E(K)U(-B_{ij}(e^t)a)D(t)U(a)\psi .
$$

Use the right-hand expression above the real axis and the same expression with $b$ below. The product $E(K)U(-B_{ij}(e^t)a)$ means multiplication on $K$ by $\exp(-i p(B_{ij}(e^t)a))$ and zero off it. It is entire in operator norm by compactness. No unbounded imaginary translation acts on the full vector. Both sides agree on the real axis by Borchers covariance of translations. Scalar inner products glue by Morera's theorem and the local bounds give a vector-valued holomorphic extension on $`|\mathrm{Im}\,t|<\pi`$.

## 2 · A quantitative check on total readings

For $\phi=A'\Omega$ do the same construction. Using the convention antilinear in the first slot, form measures on subsets $L$ of $K$ by

$$
 \mu_t(L)=\langle E(K)D(\bar t)\psi,E(L) E(K)D(t)\phi\rangle ,
$$

with both vectors understood through their continuations. The spectral pairing into finite complex measures has variation norm at most the product of the vector norms by Cauchy–Schwarz on disjoint sets. Thus this is a holomorphic function with values in the Banach space of measures.

For real $t$ it is a translated reading. In coordinates on $p_i=p(u_i)>0$, $p_j=p(u_j)>0$ put

```math
 \theta=\tfrac12\log(p_i/p_j),\quad \xi=(\sqrt{p_i p_j},\,p|_{K_{ij}}).
```

The translated measure at $(\theta,\xi)$ uses the original measure at $(\theta+t,\xi)$ because $`D(t)^* U(x) D(t)=U(B_{ij}(e^{-t})x)`$. No transformation of the local apparatus under boosts was assumed.

Fix $0<\rho<\pi$ and $T\ge0$. Let $M_A$ be the maximum of $`|\mathrm{Im}\,p(B_{ij}(e^t)c)|`$ on $p\in K$, $`|\mathrm{Re}\,t|\le T+\rho`$, $`|\mathrm{Im}\,t|\le\rho`$ and $c=a,b$. Use the analogous number for $A'$. If $0\le nh\le T$ and $L\subseteq K$, Cauchy's inequalities and integration of the derivative over an $n$-dimensional cube give

```math
 \left|\sum_{j=0}^n(-1)^{n-j}\binom{n}{j}\mu_{jh}(L)\right|
 \le n!(h/\rho)^n\|A\|\|A'\|\exp(M_A+M_{A'}).
```

For $n\ge1$ the left is the $`n`$th forward difference. An error of $\epsilon$ on each reading adds at most $2^n\epsilon$ to the bound. This is an inequality on **fixed bins shifted along the orbit**. It need not be tight, particularly for large regions or momenta. Individual exclusive counts do not obey it on this argument.

## 3 · From analytic measures to densities

Work on a separable vacuum Hilbert space. Take a finite scalar spectral measure $\sigma$ with exactly the null sets of $E$, by mixing the diagonal measures of a countable dense set of unit vectors with positive summable weights. Restrict to the positive pair patch. Let $\nu$ be its marginal on $\xi$. Unitary covariance makes the measure class invariant under all shifts in $\theta$. Averaging these shifts against a strictly positive Gaussian density therefore gives an equivalent measure. This average is equivalent to $`d\theta\,d\nu(\xi)`$. Indeed for each original point it integrates along its entire line with strictly positive density. Fubini gives equivalence in both directions.

All the spectral Gram measures thus have densities in this product measure. The subspace of absolutely continuous measures is closed in variation norm. On any compact coordinate box the real translates in §2 belong to this subspace, so all their Taylor coefficients do too by real differentiation. The power series at zero thus converges in $L^1$ and the sum of the coefficient norms times $\rho^n$ is finite for every $\rho<\pi$, using a slightly larger Cauchy radius.

Write $f$ for a measurable density. For almost every $(\theta,\xi)$ the series of coefficient values converges absolutely with the same radius bound, by integration. For almost every such base point its sum agrees with $f(\theta+t,\xi)$ for almost every $|t|<\rho$, by Fubini also in $t$. For almost every fixed $\xi$, pick countably many dense good centers in the box. Their analytic representatives agree on overlapping intervals by almost-everywhere equality, hence glue. Countably many boxes and probes can be handled simultaneously. This proves real analyticity along the entire rapidity line for almost every transverse label. A singular mass measure is allowed. For the part absolutely continuous in ordinary momentum volume, take the absolutely continuous part of $\nu$ and divide by the volume Jacobian, independent of $\theta$ since $`dp_i\,dp_j=2\sqrt{p_i p_j}\,d\sqrt{p_i p_j}\,d\theta`$ in absolute value. This gives the same conclusion for Lebesgue-almost every $\xi$, including zero densities.

In particular every finite total Gram matrix has constant maximal rank along a good line except possibly at isolated drops, by its analytic minors. This conclusion is one-dimensional. It gives no smoothness as the invariant mass changes. Related rapidity analyticity for form factors in a different setting is studied by [Bostelmann and Cadamuro](https://arxiv.org/abs/1402.6127).

## 4 · How many sources?

For the fixed-room version, assume $\Omega$ cyclic for one bounded region. It suffices that translates of every smaller nonempty open region generate the global algebra. Indeed choose a smaller region with closure in the given one. A vector orthogonal to the local vacuum orbit annihilates products of small translates from the smaller region acting on $\Omega$. Express the translations by successive increments between insertions, including the first displacement. Each increment enters once as a unitary between fixed bounded factors. The box continuation of [Clocks §3](Clocks.md) extends vanishing to all increments. Generation and global cyclicity finish the argument. Without this extra assumption the family can range over bounded regions, with no common bound on size.

Choose Hermitian contractions $A_j$ whose vacuum vectors have dense **complex** linear span. In the direct integral over $`d\theta\,d\nu`$ their sections $v_j(p)$ span densely in almost every fibre. Otherwise measurable Gram–Schmidt against a fundamental sequence gives a measurable nonzero orthogonal section on a set of positive finite measure. Cutting down and normalizing gives a global vector orthogonal to the whole family.

Let $F(p)$ be a specified measurable positive contraction on each fibre of rank at most $r<\infty$, describing a partial spectral measurement. A translation-invariant subspace gives a projection of this kind if its fibre dimensions are so bounded. Its partial Gram matrix is that of $F(p)^{1/2} v_j(p)$. Density implies that for almost every $p$ **some** finite subset attains the rank. There is a stronger statement for the fixed room. Form $r$ sources

$$
 L_i=\sum_{j=1}^\infty 2^{-j} X_{ij} A_j
$$

with independent uniform real coefficients on $[-1,1]$ and $j$ starting at one. They are Hermitian contractions localized there by norm convergence. Fibre sums converge absolutely almost everywhere uniformly over the coefficients, since $`\sum_j 2^{-j}\|v_j(p)\|`$ has finite $L^2$ norm. At a point with rank $k>0$ choose $k$ independent images. Condition on all coefficients except their $k$ by $k$ block in the first $k$ sources. In coordinates on the range, the determinant has a nonzero highest-degree term given by the determinant of the chosen images times that of the weighted coefficient block. A nonzero polynomial has a zero set of Lebesgue measure zero, also for complex coefficients on a real domain by taking a nonvanishing real or imaginary part. Fubini gives one **fixed** tuple attaining rank almost everywhere. This is an existence result for a specified kernel. It supplies no calibrated lower bound on a singular value. [Cost](Cost.md) gives a separate bound in a concrete model.

## 5 · The remaining dynamical test

Here are sufficient conditions on a proposed opening, stated to avoid exchanging rank with physical identification. Take a regular defining function $x=u(E,k)(E-B(k))$ with $u$ analytic and strictly positive. Suppose the rapidity orbit crosses the graph transversely, so $x$ changes to first order with $\theta$ there. Locally $(x,\xi)$ are coordinates by the inverse function theorem. The transverse labels admitting a crossing fill an open box. Use the absolutely continuous total density and a regular open set of positive detunings approaching zero on almost every such line. The following are **extra hypotheses** about a physical response, in either of two forms.

* **Full matrix.** Along good lines let the measured total jump after analytic calibration be $J=G-G^\dagger$, $G=(T-S_+)^{-1}$. The old outgoing inverse $T$ extends holomorphically through zero. The new self-energy $S$ is Hermitian on a negative interval and continues from there through a connected domain to the lower side of a positive cut with $S_-=S_+^\dagger\ne S_+$. We require such regular points and domains in arbitrarily small disks with invertibility at the physical readings. At negative readings, putting $C=T^\sharp-S$ with $T^\sharp(z)=T(\bar z)^\dagger$, we have $(T-S)(I+JC)=C$. The total jump is analytic by §3, so this equation continues to the lower side. The actual reading gives the same equality with $S_+$ on the left and the same $C_-=T^\dagger-S_-$ on the right. Since the physical inverse and $C_-$ are invertible the common right factor cancels. This would give $S_-=S_+$. [Loop.visible](Loop.lean) checks this R202 contradiction.
* **Reciprocal partial matrix.** Retain the previous assumptions on $T,S$, negative readings, continuation and their limits. Require that the measured projected total jump after the same analytic calibration on both regular sides equals $Q^T(G-G^\dagger)Q$. Suppose the same tuple of sources from §4 has a compatible real port matrix $Q$ along each tested segment, fixed or real analytic there. The continued inverses exist on the connecting region and have regular lower limits. At regular positive readings put $G=(T-S_+)^{-1}$, $H=(T-S_-)^{-1}$, $S_+-S_-=2iVV^T$ with $V$ real of column rank $d>0$, and assume symmetric response matrices. Suppose the physical partial Gram matrix from §4 agrees up to positive scalar normalization with that of $X=V^TGQ$, and the rank of $F$ is $d$ there. Analyticity of the projected total jump would give $Q^T(G-H)Q=0$ by continuing the negative-axis difference as above. But $G-H=2iGVV^TH$ and $Y=V^THQ$ has the same rank as $X$ by the two inverse identities. Thus $Q^T(G-H)Q=2iX^TY$ has rank at least $`2\,\mathrm{rank}(X)-d`$ by dimension counting. Section 4 gives rank $d$ almost everywhere. Even a rank strictly larger than $d/2$ suffices. See [Ports.lean](Ports.lean).

In both cases assume agreement with the measured analytic representative on regular intervals, or almost everywhere with continuous readings there. Fubini gives good transverse lines and, in the second case, full rank at regular points arbitrarily close to the opening. It is crucial to use the **same** analytic segment and apparatus on the two sides. The random-source lemma alone does not guarantee any port representation. [Labels](Labels.md) exhibits a complete family of local sources where sorting an existing continuum creates a moving edge.

Under either stated dynamical identification there can be no transverse crossing. Thus the boost vector field is tangent to the tested graph. [Orbit](Orbit.md) shows what just that one direction can decide.
