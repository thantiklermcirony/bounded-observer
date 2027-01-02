# The return channel mixes on the inverse squared signal scale

**R569 · Conditional mathematical result**  
[Five-door model](../Draft-R566/Fluctuations.md) · [Concentration](../Draft-R567/Scale.md) · [Matrix comparison](../Draft-R567/Matrix.md) · [Reference question](../Draft-R568/Reference.md) · [Finite checks](decay.py) · [Output](decay.txt)

Which record does an unobserved trip destroy? Consider a reader that does not know which two doors were passed on a round trip. If the door choices are independent and uniform, forgetting them implements the very channel used in the scalar resolvent. Two distinct time scales emerge. A fixed band of the filtered force loses its direct correlation on the diffusion scale. The full matrix algebra retains correlations much longer. The slow scale is the **square of the exposure scale** for reading out the small signal in R567.

## 1. Statement

Write $V_i=U_iU_5^\dagger$, $V_5=I$, $\tau=\mathrm{tr}/q$, and $`\mathrm{Ad}_V T=VTV^\dagger`$. Define

```math
 X=\tfrac15\sum_i \mathrm{Ad}_{V_i},\qquad
 W=XX^\dagger=\tfrac1{25}\sum_{i,j}\mathrm{Ad}_{V_iV_j^\dagger},
 \qquad \Pi(T)=\tau(T)I.
```

Here the adjoint of a channel is in the Hilbert–Schmidt inner product. Each step is two calls. The tuple is fixed throughout. Basis changes at the home site conjugate the entire channel. No coordinates of physical space enter.

Use the full determinant model with $b=3/4$, ring cost $S$ and any of the three schedules $\beta=q^{96},q^{16},q^{11}$ with respective heights as in [Matrix §1](../Draft-R567/Matrix.md), [Scale §1](../Draft-R567/Scale.md) and [Scale §7](../Draft-R567/Scale.md). The last path uses the additional covered-volume and inverse arguments in Scale §§7–8. Assume the written estimates of those notes. Write $D=\sqrt{\beta/q}$. With probability tending to one, for fixed constants $`0<c<C`$,

```math
 \frac c{D^2}\ \le\ \gamma:=1-\|W-\Pi\|_{2\to2}
 \ \le\ \frac C{D^2}.
```

This is an order estimate, with no claim about the optimum constants. Since $W$ is positive self-adjoint on matrices, $`\|W^n-\Pi\|_{2\to2}=(1-\gamma)^n`$ exactly. Thus reducing the worst normalized Hilbert–Schmidt correlation by a fixed factor takes order $\beta/q$ hidden steps. This is **channel mixing for one draw**. It gives no sampling-time bound for drawing the doors from equilibrium.

For the matched reference $\Omega=q^{-1/2}\sum_x |x,x\rangle$ set $\rho_n=(W^n\otimes\mathrm{id})(|\Omega\rangle\langle\Omega|)$. The two marginals stay maximally mixed and

```math
 \mathrm{tr}\,\rho_n(A^\dagger\otimes B^T)=\tau(A^\dagger W^n(B)).
```

Section 6 gives trace-distance bounds. Section 7 derives the faster diffusion scale from the *actual* hidden steps. Section 8 shows why the decay of a particular correlation need not even approximately measure the loss of useful side information.

## 2. Sharpening the action bound

We first establish $S\le C q^2/\beta$ with high probability. The explicit logarithm saved here matters for matching the gap. Write $B_0=\log_{1/b}\beta$, $s=b^L$, and let $m$ be the certified frequency cutoff of [Scale §6](../Draft-R567/Scale.md), so $m\asymp\log B_0$. On its good event the nearest commuting list has empirical phase measure $\mu$ satisfying the low-frequency bound there. The original high-penalty schedule is covered by the same argument since $L\epsilon/s=o(1)$, $s^8/\epsilon^4=O(1)$ and $q^{-6}\epsilon^8(\epsilon+s)^8\beta^3=O(B_0^{18})$ with $\epsilon=Cq^{11/8}B_0^{1/4}\beta^{-1/4}$. These are the actual sufficient estimates at the start of Scale.

Uniformly in the center, an angular ball of radius $u$ has mass at most $C(u+1/m)^4$. Indeed a product of four Fejér kernels of degree $m$ has integral against any translate of $\mu$ at most $1+O(m^2 e^{-c m})$ by Cauchy–Schwarz and the Fourier estimate. It is bounded below by $c m^4$ on a box of side $c/m$ about the center. Cover larger balls by such boxes. Chord and wrapped-angle lengths are comparable throughout. In particular at most $C q^2/m^4$ unordered pairs are closer than $1/m$, and

```math
 \sum_{x<y,\ r_{xy}\ge1/m} \log_+(1/r_{xy})=O(q^2).
```

The sum bound follows by integrating the ball bound at radii $e^{-t}$ for $0\le t\le\log m$.

Use the same reference factors $`Q,Z_*`$ of Scale §5. Its lower construction already gives $`Z\ge Q Z_*\exp(-Cq^2)`$: the periodic-to-open lower cost uses only a fixed power of the first-door chord times a constant per pair, absorbed by the Vandermonde calculation there. The angular boxes cost $O(q\log(qL))$ in the logarithm, displacement and chart costs are $O(q^2)$, and $L T_\ell=o(1)$. The periodic log quadrature error per ordered pair is bounded independently of $L$ by [Window §2](../Draft-R566/Window.md).

For the upper bound integrate only on the existing good event, keeping its *original* cutoff. Replace $\exp(-\beta S)$ in the integrand by $\exp(-\beta S/2)$ while keeping $L$ and the event fixed. Three details sharpen the estimate of Scale.

1. In projected commutator coordinates $G$ of Scale §4, $`S\ge\|G\|_F^2/2`$. Integrate $`\exp(-\beta\|G\|_F^2/4)`$ over the full image space instead of using the radius of the cutoff ball. The per-far-pair volume factor becomes $C\beta^{-3}r_{xy}^{-6}$. In Scale §7 the same estimate loses $\beta^{p/2}$ for $p=O(q^2/B_0)$ removed directions, costing only $\exp(O(q^2))$ including the cover and their exceptional-coordinate volume.
2. For pairs at distance at least $1/m$ use the plain periodic upper bound $C\exp(Lg)$ per ordered sector. This follows from the bounded periodic inverse, bounded-rank boundary perturbation and bounded quadrature error of Window §2. Such pairs are far. Including the normal Jacobian $r_{xy}^2$, the excess factor per pair beyond $\beta^{-3}$ and the periodic weight is at most $C r_{xy}^{-4}$. Its product is at most $\exp(Cq^2)$ by the log bound above.
3. For pairs closer than $1/m$, retain the upper bound with $L^8(r_{xy}+s)^8$ for the two ordered sectors. The far factors $(r_{xy}+s)^8/r_{xy}^4$ are bounded by the scale hypotheses. For the near pairs the integrated radii and Jacobian give at most $C\beta^{-3} B_0^{19}$ per pair apart from the periodic weight and $L^8$, by Scale §§4,7. All extra logarithms here add at most $O(q^2 \log B_0/m^4)=o(q^2)$.

The determinant comparison away from the commuting list costs $o(q^2)$ in the logarithm, including the one-sided comparison on the covered path. The remaining energy deficit is nonnegative. Hence the modified integral is at most $`Q Z_*\exp(Cq^2)`$. The original probability on the good event of $\beta S>M q^2$ is at most $\exp((C'-M/2)q^2)$, proving the assertion by choosing $M$ large. The already discarded probability is $o(1)$.

## 3. The upper gap bound and a useful slow observable

Write $\mathcal E(T)=\langle T,(I-W)T\rangle$ with unnormalized Frobenius inner product. Then

```math
 \mathcal E(T)=\tfrac1{25}\sum_{i<j}\|[V_iV_j^\dagger,T]\|_F^2 .
```

This follows by expanding squared differences and pairing the two orientations. In particular it controls each individual door commutator since $V_5=I$. Conversely the product rule bounds it by $`C\sum_{i=1}^4\|[V_i,T]\|_F^2`$. Taking $T=V_1$, the ring terms containing door five give $\mathcal E(V_1)\le C S$. Since $\tau V_1=o(1)$ by angular uniformity, $`\|V_1-\Pi V_1\|_F^2\sim q`$. The Rayleigh quotient gives $\gamma\le Cq/\beta$.

An exactly commuting tuple with distinct angular labels has an entire diagonal fixed algebra, hence zero gap. It can pass the same short-word uniformity tests. It is excluded from the typical lower bound by the equilibrium fluctuation law, not by any geometric assumption.

## 4. Why a much smaller gap is unlikely

### The available witnesses

Use the five unfiltered Hermitian ring gradients $F_j=D\nabla_j S$ in the left frame, before fixing the fifth door. Each $F_j$ is a fixed finite sum of words in relative doors and inverses, with coefficients bounded by $C D$. This follows by differentiating $`q-\mathrm{Re}\,\mathrm{tr}(U_iU_j^\dagger U_k U_i^\dagger U_j U_k^\dagger)`$ and cycling the tangent to the front. Consequently

```math
 \sum_j\|[F_j,T]\|_F^2\le C D^2\mathcal E(T).
```

For use here and in §§7–8 the doors, these scores and the finitely many filtered forces can be coupled with a commuting tuple and its Gaussian proxies within Frobenius distance $o(m^{-M})$ in probability for every fixed $M$. Here are the details of that use of [Matrix §§2–3](../Draft-R567/Matrix.md).

Add the five identity tangent insertions $Y_{j,\ell}(E_\ell)$, placing a single Hermitian coordinate in one door. These have norm one and constant coefficients. Their first derivatives in the invariant frame are zero. The proof of the joint Lipschitz comparison is unchanged: dimensions remain $O(q^2)$, and all bounds on the direction maps and divergences remain valid. Use [Transfer §2](../Draft-R567/Transfer.md) or Scale §8 for the other schedules. At worst the comparison error for a unit Lipschitz function of the pair of tuple and force list is $O(q^{-1/10})$. Replacing the proxy doors by their commuting approximation costs a further polynomially small error in expectation by the cutoff and the Frobenius estimate, also on the $q^{11}$ path. The comparisons need no derivative of the diagonalization.

To see the coupling implication, approximate both laws by finite nets with expected displacement arbitrarily small, truncating the Gaussian tails first. For two finite distributions, minimum mean distance is the supremum of differences of expectations of unit Lipschitz functions. Indeed the finite transport linear program has dual $u_i+v_j\le d(x_i,y_j)$. Replacing $u_i$ by the values of $\phi(x)=\inf_j(d(x,y_j)-v_j)$ and $v_j$ by $-\phi(y_j)$ only increases its objective. Lift a finite coupling by sampling conditional points in each bin and apply Markov's inequality. This coupling is a proof device. It does not assert randomness of the score given the actual tuple.

Condition on the commuting proxy $D_1,\ldots,D_5$ in its diagonal basis, writing $D_5=I$ and $D_i(x,x)=e^{i\theta_{xi}}$. Denote the five Gaussian scores by $G_j$. By [Gauge §1](../Draft-R566/Gauge.md), the covariance on an ordered pair is $H_{xy}/q$, with $H$ the uncompressed ring Hessian and

$$
 \mathrm{tr} H_{xy}=3 K_{xy},\qquad
 K_{xy}=25-\left|\sum_{j=1}^5 e^{i(\theta_{xj}-\theta_{yj})}\right|^2
 \ \ge\ \sum_{j=1}^4|D_j(x,x)-D_j(y,y)|^2.
$$

Indeed $K$ is the sum of all ten squared phase differences. The real Gaussian covariance of the full list has operator norm at most $C/q$. Entries on distinct unordered pairs are independent, the diagonal vanishes, and each off-diagonal entry is circular, as in Matrix §3.

### Expansion on all projections

Fix a projection $P$ of rank $k\le 2q/3$. For the real Gaussian variable $`Z=((I-P)G_jP)_j`$ one has

```math
 \mathbb E\|Z\|_F^2=\frac3q\sum_{x,y} K_{xy}(1-P_{xx})P_{yy}\ge c k.
```

The equality follows by the reversed-edge contraction. For the lower bound remove a fixed small ball about each $y$. It contains at most $q/6$ points by §2, leaving at least $q/6$ of the total weight $1-P_{xx}$ outside it. The covariance of $Z$ has norm at most $C/q$ since the left and right compressions are contractions. Hence $`\Pr(\|Z\|_F^2<c'k)\le \exp(-c''q k)`$. In detail diagonalize the real covariance with eigenvalues $\nu_l$. Apply the exponential Markov bound to the negative quadratic form with parameter $q/(2C)$ and use $\log(1+x)\ge x/2$ for $0\le x\le1$. The bounds are uniform.

Also $`\max_j\|G_j\|_{\rm op}\le M_0`$ with probability tending to one for an absolute constant $M_0$. A $1/4$-net of the complex unit sphere has size at most $9^{2q}$, and each quadratic form has real Gaussian variance at most $C/q$. Taking $M_0$ sufficiently large proves the claim by the net estimate.

Cut the four angular circles into equal intervals of fixed small length $l$, allowing arbitrary shifts of each grid. For large $q$ each product cell contains at most $\eta q$ points, with $\eta$ arbitrarily small by choosing $l$ small **after** fixing the preceding expansion constants. There are only polynomially many distinct partitions as shifts vary, since assignments change only at an eigenangle. For one partition and given block ranks $k_j$ summing to $k$, the block projections admit a net of Frobenius radius $\delta\sqrt k$ and size at most $(1+4/\delta)^{2\eta q k}$. Indeed concatenate the orthonormal frames in their block spaces, cover the resulting radius-$`\sqrt k`$ set by a packing argument and use the factor-two Lipschitz bound on frame-to-projection distance. The number of rank lists is polynomial in $q$ for fixed $l$. On the operator-norm event, $`P\mapsto ((I-P)G_jP)_j`$ is Frobenius Lipschitz with constant $2\sqrt5 M_0$. Choose $\delta$ small for this loss, then $\eta$ small enough to beat the lower-tail exponent. Union bounding over the nets, ranks and partitions gives simultaneous expansion for every such block projection.

Now let $P$ be any projection of rank $k\le q/2$. If $`\sum_i\|[D_i,P]\|_F^2\le u^2 k`$, a uniformly shifted grid separates $x,y$ with probability at most $C r_{xy}/l$ where $r_{xy}$ is their combined chord separation. For some shift, deleting off-block entries produces a positive contraction $P_0$ with

```math
 \|P-P_0\|_F^2\le(C/l)\sum_{xy}r_{xy}|P_{xy}|^2\le C u k/l .
```

Round $P_0$ at $1/2$ to a projection $Q$. It is a Frobenius-nearest projection, by diagonalizing $P_0$ and choosing the diagonal occupancy to minimize the linear term in the squared distance. Thus $`\|P-Q\|_F\le2\|P-P_0\|_F`$. For sufficiently small fixed $u$, $Q$ has rank between $k/2$ and $2q/3$ since rank discrepancy is at most squared Frobenius distance. The net expansion transfers to $P$. If the door commutators exceed the assumed threshold they already supply expansion. This proves

```math
 \sum_i\|[D_i,P]\|_F^2+\sum_j\|[G_j,P]\|_F^2\ge c k
 \qquad (k\le q/2)
```

uniformly with high probability. The coupling transfers it to $V_i,F_j$, since a perturbation in operator norm of size $o(1)$ changes a commutator by $o(\sqrt k)$ in Frobenius norm. The operator norms remain bounded.

## 5. Passing from cuts to the full spectral gap

For Hermitian $T$, diagonalize it with real eigenvalues $t_x$. In this basis define symmetric nonnegative weights

```math
 w_{xy}=\tfrac12\sum_{M\in\{V_i,F_j\}}(|M_{xy}|^2+|M_{yx}|^2).
```

The row sums are bounded by a constant by the operator-norm event. The sum of squared commutator norms is $\sum_{xy}w_{xy}(t_x-t_y)^2$. Each cut of at most $q/2$ indices has outgoing weight at least a constant times its size by applying §4 to the corresponding diagonal projection.

For any nonnegative $f$ supported on at most $q/2$ indices integrate that cut inequality on the level sets of $f^2$. This gives

$$
 c\sum_x f_x^2\le\sum_{xy} w_{xy}|f_x^2-f_y^2|
 \le\left(\sum_{xy}w_{xy}(f_x-f_y)^2\right)^{1/2}
       \left(C\sum_x f_x^2\right)^{1/2}.
$$

Apply the bound to positive and negative parts of $t$ minus a median. The sum of the two energies is at most the original energy, and the mean minimizes the squared distance to a constant. Hence

```math
 c\|T-\Pi T\|_F^2\le
 \sum_i\|[V_i,T]\|_F^2+\sum_j\|[F_j,T]\|_F^2
 \le C D^2\mathcal E(T).
```

The same bound follows for arbitrary complex matrices by splitting into Hermitian parts, since $W$ is self-adjoint and preserves adjoints. This proves the lower gap bound.

## 6. The reference and the observable meaning of the gap

Define trace distance as half the trace norm of the difference of states. For a slow witness use $A=B=V_1$ in §1. The correlation differs from its independent value by

$$
 \tau(V_1^\dagger W^n(V_1))-|\tau V_1|^2
 \ge (1-|\tau V_1|^2)(1-C/D^2)^n .
$$

Indeed center $V_1$ and apply Jensen to the spectral measure on $[0,1]$ using §3. The corresponding paired observable has norm one. Thus the trace distance from $I/q^2$ is at least half this displayed lower bound. In the other direction, expanding $\Omega\Omega^\dagger$ in matrix units gives

```math
 \|\rho_n-I/q^2\|_F^2=q^{-2}\sum_{\lambda\perp I}\lambda^{2n}
 \ \le (1-\gamma)^{2n},\qquad
 \tfrac12\|\rho_n-I/q^2\|_1\le (q/2)e^{-c n/D^2}.
```

The sum is over eigenvalues of $W$ on traceless matrices with multiplicity. For small fixed trace-distance tolerance this gives a lower time of order $D^2$ and upper time of order $D^2\log q$. No sharp trace-distance cutoff is claimed.

For two uniformly operator-bounded target observables on the first register, the optimum of the larger *squared* noise in [Reference](../Draft-R568/Reference.md) differs between $\rho_n$ and $I/q^2$ by $o(1)$ for $n/(D^2\log q)\to\infty$. To justify the error comparison on nontracial inputs, note that the first register stays exactly in the trace state. For each apparatus with bounded RMS on $\rho_n$, clipping an output pointer to a fixed interval need not improve its noise on an arbitrary correlated input. The following argument avoids that assumption.

Write $\sigma=I/q^2$, $`\Delta=\|\rho_n-\sigma\|_1`$ and choose the spectral projection $J$ of $\rho_n$ on eigenvalues at least $(1-\sqrt\Delta)/q^2$ for $0<\Delta<1$. The complementary rank divided by $q^2$ is at most $\sqrt\Delta$. For either target $Z$ of norm at most $b_0$ and error operator $E=PV-VZ$, positivity gives $`\mathrm{tr}(\rho_n E^\dagger E)\ge(1-\sqrt\Delta)\|EJ\|_F^2/q^2`$. Replace the input to the apparatus by its $J$ component, with a separate zero answer on $I-J$. The new isometry has branches $VJ,I-J$. Its tracial RMS is bounded above by

```math
 q^{-1}\|EJ\|_F+2 b_0\Delta^{1/4},
```

since the correction to the first branch is $V[Z,J]$ and the second is $-(I-J)Z$. In fact the two off-diagonal blocks of $[Z,J]$ have combined squared Frobenius norm at most $2 b_0^2\mathrm{rank}(I-J)$ and the second branch adds at most another $b_0^2\mathrm{rank}(I-J)$. The same device works for both targets. Thus their optimum is at least $\sqrt{1-\sqrt\Delta}(e_{\rm tr}-2b_0\Delta^{1/4})$, while ignoring the reference always gives $e_{\rm tr}$. The $\Delta=0$ case is immediate.

## 7. Diffusion of the direct pointer

Take a fixed smooth test $f$ on a compact annulus of nonzero four-momentum with the real symmetry and unit covariance of [Matrix](../Draft-R567/Matrix.md). Use $a=m^{-1/10}$ and the actual force matrix $B_f$. If $n a^2\to u$ with $0\le u<\infty$, then in probability

```math
 \tau(B_f W^n(B_f))\longrightarrow
 \int \frac{d^4p}{(2\pi)^4}\,
 \frac{ f(p)^\dagger (I-pp^T/|p|^2) f(p)}{|p|^2}\,
 e^{-4u|p|^2/25}.
```

For $n a^2\to\infty$ the limit is zero. The direct reading $I\otimes B_f^T$ has squared noise $2\tau(B_f^2)-2\tau(B_f W^n(B_f))$ on $\rho_n$. Thus it loses accuracy on the diffusion scale, much earlier than the full-channel scale.

**Proof.** At bounded $na^2$ the coupling in §4 permits replacing both the matrix and every channel factor by their commuting Gaussian counterparts. The channel discrepancy costs at most $C n$ times the maximum operator error of the doors by telescoping Hilbert–Schmidt contractions. The matrix second moments are tight and the coupling error beats every inverse power of $m$. In this frame $W$ multiplies an entry by $\lambda=1-K/25$. The conditional mean of the normalized trace is the commuting covariance sum of Matrix §3 with an extra multiplier $\lambda^n$. The conditional variance tends to zero by independence of unordered pairs: each entry variance is bounded by $C/(q a^4)$ and the normalized sum of variances is bounded.

Indeed on the annulus $k=ap$ the symbol in Matrix §3 is at most $C a^{-4}$ and has first derivatives bounded by $C a^{-5}$ before multiplication. Use $K\asymp a^2$, $C_t=4(1-\lambda^t)/K$ and $t a^2\to\infty$ at a positive power of $m$. The truncated Fourier tails and their first derivatives are smaller than any inverse power of $m$ by smoothness. The extra multiplier costs at worst $O(a^{-2})$ in first derivatives. The uniform empirical replacement by the Haar integral follows from the same Fejér bound as in Matrix, since $(\log m)a^{-6}/m\to0$. Finally $K=4a^2|p|^2+O(a^4)$ uniformly on this support, giving the formula. The scalar correlation is nonnegative and decreasing in $n$ for every draw by positivity of $W$ as an operator on matrices. Taking arbitrary fixed $u$ before $u\to\infty$ proves the infinite-time case without telescoping across a large $n$.

## 8. A calibrated record can outlast the direct pointer

For two orthogonal unit annular tests $A=B_f$, $B=B_g$ as in [Records](../Draft-R567/Records.md), allow access to the original register and its initially matched partner, without the hidden path label. Use the RMS definition of [Reference](../Draft-R568/Reference.md). For **every** sequence of integers $n=o(a^2 D^2)$ the infimum of the larger of the two errors on $\rho_n$ tends to zero in probability. In particular the simple transposed pointer can have squared error near two while an optimized single joint reading has arbitrarily small noise. This concerns the specified state-dependent RMS error, not agreement on every spectral projection.

**The state remains in an angular tube.** For each $i$,

```math
 \mathrm{tr}\,\rho_n |V_i\otimes I-I\otimes V_i^T|^2
 =2-2\tau(V_i^\dagger W^n(V_i))\le C n/D^2,
```

using $1-\lambda^n\le n(1-\lambda)$ and §3. Pass to the commuting tuple of the coupling in §4. In the resulting basis and its conjugate on the reference, the total of these four squared differences is diagonal with entries $r_{xy}^2$. For any fixed small $\delta>0$, the state has weight $1-o_{\Pr}(1)$ on pairs with $r_{xy}\le\delta a$ by the bound above, the coupling error and Markov's inequality. No comparison of channel powers is made at these longer times.

**Small angular subspaces.** For each reference index $y$ let $P_y$ project onto first-register indices in this tube. Its rank is at most $C q(\delta a)^4$ by §2 for each fixed $\delta$ at large size. Consider

$$
 L_y:(P_y\mathbb C^q)^{\oplus3}\longrightarrow\mathbb C^q,
 \qquad (z,u,v)\longmapsto z+A u+B v .
$$

For every desired accuracy $\epsilon>0$, choose $\delta$ sufficiently small. With probability tending to one, simultaneously for all $y$,

```math
 \|L_y^\dagger L_y-I\|_{\rm op}\le\epsilon .
```

To prove it work first with the coupled Gaussian proxies. For a fixed unit triple, $Au+Bv$ is a centered real Gaussian on the complex output space. Its covariance norm is at most $C/(q a^4)$ since the covariance of the matrix list in Frobenius coordinates has that bound and the evaluation map is a contraction. Its expected squared norm is $`\|u\|^2+\|v\|^2+o(1)`$ uniformly in the triple: the conditional matrices $\mathbb E A^2,\mathbb E B^2,\mathbb E AB$ are diagonal with entries tending uniformly to $1,1,0$ respectively by the row result of Matrix §3. The real Gaussian cross term with $z$ has variance $O(1/(q a^4))$. Diagonalizing the covariance gives tail at most $C\exp(-c\epsilon^2 q a^4)$ for a fixed error below one. For the centered sum of squared Gaussian components this follows from the exponential moment formula and $\sum\nu_l^2\le (\max\nu_l)\sum\nu_l\le C/(q a^4)$, with $\nu_l$ the real variances.

A $1/4$-net of the input sphere has logarithmic size at most $C q(\delta a)^4$. For fixed $\epsilon$ choose $\delta$ to absorb that size and take a union bound over all $q$ centers. The Hermitian quadratic form bound on the net transfers to the full operator norm at cost at most two. Replacing the two Gaussian matrices by their coupled actual values costs $o(1)$ in the norm of $L_y$, uniformly in $y$.

**A single apparatus.** Replace $L_y$ by its polar isometry $J_y$ with norm error $O(\epsilon)$. Use four equally weighted sign pairs $`(s,t)\in\{-1,1\}^2`$ and the isometry sending $(z,u,v)$ to the four rows $(z+s u+t v)/2$. The two commuting output pointers multiply the rows by $s$ and $t$. Multiplying the image of $(z,0,0)$ by either pointer gives the image of $(0,z,0)$ or $(0,0,z)$. Compose this construction with $J_y^\dagger$ on its range and extend to an isometry of the full first register using extra output dimensions with zero answers. On the input $z$ in $P_y$, both error operators now have norm at most $C\epsilon$: compare $z,Az,Bz$ to the three approximate images under $J_y$. The input and targets themselves have not been modified.

Control these isometries by the orthogonal reference labels $y$, keeping that label in the output. This is one device and needs no path label. Its global error operators have bounded norm with high probability since the pointer norms are at most one and the force operator norms converge in probability to two. Splitting $\rho_n^{1/2}$ into tube and complement and using the triangle inequality thus gives RMS at most $C\epsilon+o_{\Pr}(1)$. Letting $\epsilon$ be arbitrarily small proves the claim. The proof needs existence of suitable subspaces for each tuple and an apparatus optimized for that tuple. The coupling supplies such a witness with high probability. It does not give a low-cost way to find it.

**Boundary of the result.** The loss time for optimal joint records is bracketed here, with a remaining interval between $a^2 D^2$ and $D^2\log q$. The proof assumes uniform independent random door choices and loss of their labels. If the reader can read those labels, it can reverse the path and recover the matched preparation exactly. If the choices remain coherent, a different channel may result. These assumptions do not follow from the equilibrium measure.

## 9. What happens during the slow part at fixed register size?

A separate finite calculation identifies the generator of motion on almost preserved labels. Fix $q$ and diagonal $D_i$ with distinct **relative** joint labels for their five phases. Take $U_i(\delta)=e^{i\delta H_i}D_i$ for fixed Hermitian $H_i$. Use the same channel of paired trips $W_\delta$, since $V_i V_j^\dagger=U_i U_j^\dagger$. For $x\ne y$ define

```math
 z_i=D_i(x,x)\overline{D_i(y,y)},\qquad
 h_i=H_i(x,y),\qquad
 c_{xy}=\frac25\|\mathrm{proj}_{\{\mathbf 1,z\}^\perp}h\|^2.
```

Let $\mathcal L$ be the classical graph Laplacian on the labels, $`(\mathcal L f)_x=\sum_{y\ne x} c_{xy}(f_x-f_y)`$. For each $t>0$,

```math
 W_\delta^{\lfloor t/\delta^2\rfloor}
 \ \longrightarrow\
 [T\mapsto\mathrm{diag}(e^{-t\mathcal L}\mathrm{diagvec}\, T)]
```

in operator norm on the Frobenius space. The $q$ smallest eigenvalues of $I-W_\delta$, divided by $\delta^2$, converge with multiplicity to the eigenvalues of $\mathcal L$. Some may be zero. Common left and right changes of frames give zero rates. Only the three complex transverse components contributing to the ring Hessian also contribute to this label motion.

**Proof.** Let $R_\delta T$ list the ten matrices $`[U_i U_j^\dagger,T]\, (U_i U_j^\dagger)^\dagger/5`$. Then $R_\delta^\dagger R_\delta=I-W_\delta$. At zero its kernel is exactly the diagonal space. On the orthogonal complement the map has a positive least singular value at this fixed size. Write $R_\delta=R_0+\delta R_1+O(\delta^2)$. For diagonal $f$ the effective quadratic form is

```math
 \min_{\mathrm{diagvec}\, Z=0}\|R_1 f+R_0 Z\|_F^2.
```

To verify this reduction, the restriction to diagonal inputs gives $q$ eigenvalues of size $O(\delta^2)$ or smaller by the variational principle. All other eigenvalues stay bounded below. In a normalized low eigenvector write the diagonal part as $f$ and the rest as $u$. In the complementary equation, $R_0^\dagger R_0$ restricted there is invertible. Hence $u=-\delta(R_0^\dagger R_0)^{-1}R_0^\dagger R_1 f+O(\delta^2)$ on that complement. Substitution into the diagonal equation and division by $\delta^2$ gives the displayed form up to $O(\delta)$ in matrix norm. Along every convergent subsequence of the $q$ low orthonormal eigenvectors their diagonal parts tend to a full orthonormal eigenbasis of this form. This proves convergence with multiplicity. Raising $W_\delta$ to the indicated powers kills all other modes by $0\le W_\delta\le I$ and exponentiates the limiting rates.

For one ordered pair of labels the ten entries of the linearization, before division by five, are

```math
 i(f_y-f_x)(h_i-z_i\bar z_j h_j)+(z_i\bar z_j-1)Z_{xy},\quad i<j.
```

The sum of $|h_i-z_i\bar z_j h_j|^2$ equals $`5\|\mathrm{proj}_{z^\perp}h\|^2`$ by the complete pair-difference identity applied to $\bar z_i h_i$. Minimizing in $Z_{xy}$ removes the projected constant direction as well. This leaves $`|f_y-f_x|^2\|\mathrm{proj}_{\{\mathbf 1,z\}^\perp}h\|^2/5`$ after division by 25. Both orientations of the label pair give the stated graph coefficient.

Conditional on the commuting labels, choosing transverse perturbations with density proportional to $`\exp[-K_{xy}\|h_\perp\|^2]`$ on the three complex transverse coordinates gives mean edge rate $6/(5K_{xy})$. This is the quadratic ring approximation by Gauge §1 and the conjugate-pair multiplicity. It suggests an inverse-stiffness jump kernel, separate from the angular diffusion of §7. The fixed-size proof requires no randomness. It does not commute the limits $\delta\to0$ and $q\to\infty$ or transfer the proposed kernel to the full equilibrium.

The [finite script](decay.py) compares the graph and the full channel on three independent perturbation families, checks the Dirichlet and reference identities, and tests the four-row construction in a synthetic angular subspace. The [transcript](decay.txt) uses direct finite matrices. It is neither a full equilibrium simulation nor an experimental observation.
