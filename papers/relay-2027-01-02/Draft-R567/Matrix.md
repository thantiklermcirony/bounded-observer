# The matrix behind the Gaussian reading

**R567 · Conditional written proof for review**  
[Earlier scalar-probe theorem](../Draft-R566/Fluctuations.md) · [Hessian](../Draft-R566/Gauge.md) · [Finite checks](matrix.py) · [Output](matrix.txt)

The same device can give a Gaussian fourth moment of **three** when interrogated by a random rank-one probe and a spectral fourth moment of **two** when its matrix is multiplied around a closed path. Here the variance is normalized to one. The two experiments agree at second order. At fourth order they ask different questions.

## 1. Statement

Assume the precise ensemble, smooth four-vector tests $f(-p)=\overline{f(p)}$ of compact support, scales and directional readout of [R566](../Draft-R566/Fluctuations.md), including the [simultaneous concentration estimate](../Draft-R566/Polynomial.md). In particular $b=3/4$, $\beta=q^{96}$, $L=\lfloor(3/16)\log_{1/b}\beta\rfloor$, $m=O(\log\log q)\to\infty$, $a=m^{-1/10}$ and $t=\lfloor m^{1/3}\rfloor$. Use real Frobenius metrics. Put

```math
 X_f(T)=\sqrt\beta\,dS[Y_f(T)]=\mathrm{tr}(TM_f),\qquad
 B_f=M_f/\sqrt q,\qquad \tau_q=\mathrm{tr}/q .
```

Write $V_{fg}=V(f,g)$ for the limiting covariance in R566. Take a fixed finite family of tests. Under these hypotheses the **ordered** trace of every fixed word converges in every finite $L^p$ to

```math
 \tau_q(B_{f_1}\cdots B_{f_d})\longrightarrow
 \sum_{\pi\in NC_2(d)}\prod_{\{i,j\}\in\pi}V_{f_i f_j} .
```

Here $NC_2(d)$ consists of pairings whose chords on a circle do not cross. Odd words have limit zero. Each single-test empirical spectral measure therefore tends weakly in probability to a centered semicircle of variance $V_{ff}$, interpreted as a point mass at zero when that variance vanishes. There are no fixed-size outliers in probability:

```math
 \|B_f\|_{\rm op}\ \xrightarrow{\ \Pr\ }\ 2\sqrt{V_{ff}} .
```

For positive variance the limiting density is $`\sqrt{(4V_{ff}-x^2)_+}/(2\pi V_{ff})`$. In particular the second and fourth normalized traces tend to $V_{ff}$ and $2V_{ff}^2$ respectively. At unit variance the fourth moment of the rank-one reading $`\sqrt q\,u^\dagger B_f u`$ is instead three in the limit by R566. These claims concern one specified, filtered matrix readout of an equilibrium tuple. None identifies the operator with a local quantum field.

The pairing rule is the joint law of a semicircular family. Orthogonal tests in $V$ become freely independent in this trace sense. Context for the random-matrix methods includes [Voiculescu on free products](https://link.springer.com/article/10.1007/BF01245072), [Zhu on variance profiles](https://arxiv.org/abs/1806.11246) and [Bandeira and van Handel on spectral norm comparison](https://arxiv.org/abs/1408.6185). The model-dependent steps below are the comparison to a Gaussian matrix and the uniform row-sum estimate. We give the matrix estimates as well.

## 2. Gaussian comparison in the full coordinate space

Use all five doors $U$ before fixing the fifth as reference. Put

```math
 \mathcal R(U)=(U_iU_j^\dagger U_k-U_kU_j^\dagger U_i)_{i<j<k},\quad
 S=\tfrac12\|\mathcal R\|^2,\quad J=D\mathcal R .
```

Index the Hermitian coordinates by $i=(f,\ell)$ with $E_\ell$ an orthonormal real Hermitian basis. Let $Y_i=Y_f(E_\ell)$ be the direction of R566. Write $B_i=\mathrm{tr}(E_\ell B_f)$. Take an independent standard **real** Gaussian $\zeta$ on the residual space (dimension $20q^2$) and set

$$
 G_i(U)=q^{-1/2}\langle JY_i,\zeta\rangle,\qquad
 D_{ij}=q^{-1}\langle JY_i,JY_j\rangle .
$$

At fixed doors $D$ is the covariance of $G$. This Gaussian is an auxiliary variable for the proof. It does not assert Gaussianity of a deterministic score conditional on the exact doors.

**Comparison.** For any separately Lipschitz $F(U,z)$ on the product of unitary groups and the full Hermitian coordinate space, with constants $L_U,L_z$ for the product Frobenius metrics, for sufficiently large $q$,

$$
 |\mathbb E F(U,B)-\mathbb E F(U,G(U))|
 \le q^{-20} L_z + q^{-23} L_U .
$$

All constants implicit in the proof may depend on the fixed tests. We use $P_m$ for bounds polynomial in $m$ and $q^{o(1)}$ for factors including these and powers of $\log q$. For $B$ as matrix tuple, write $B_{\rm lay}=\log_{1/b}\beta$ for the layer scale called $B$ in the earlier concentration estimate.

**Proof.** Take the smooth cutoff $\chi$ of [R566 §3](../Draft-R566/Fluctuations.md), equal to one up to $S=Mq^2 B_{\rm lay}/\beta$ and zero above twice that threshold. Its discarded probability is at most $e^{-q^2 B_{\rm lay}}$. On the support, with $w=|\det\mathcal W_L|$,

```math
 \|\mathcal R\|\le q^{-47+o(1)},\qquad
 \|\nabla\log w\|\le C L q^2 b^{-L}\le q^{20+o(1)} .
```

Globally $`\|J\|`$ and its directional derivative in an invariant tangent frame per unit direction are bounded by the product rule for the fixed words. The operators $Y_f$ and their first directional derivatives have norms at most $P_m$ as in R566. Thus $`\|Y_i\|\le P_m`$, $`|\mathrm{div}\,Y_i|\le 5q^2 P_m`$. With $\partial_{Y_i}$ differentiating along the indicated field,

```math
 \frac{\partial_{Y_i} B_j}{\sqrt{\beta q}}
 =D_{ij}+q^{-1}\langle\mathcal R,\partial_{Y_i}(JY_j)\rangle,
 \qquad
 |\partial_{Y_i}G_j|\le P_m\|\zeta\|/\sqrt q .
```

Interpolate $`Z=\cos s\,B+\sin s\,G`$, $0\le s\le\pi/2$. Differentiate $I(s)=\mathbb E[\chi F(U,Z)]$ in $s$. Abbreviate $F_i=\partial_{z_i}F$, $F_{ij}=\partial_{z_j}F_i$, and write $\partial^U$ for differentiation holding $z$ fixed. Gaussian integration by parts at fixed $U$ gives $\mathbb E[\chi G_i F_i]=\sin s\sum_j\mathbb E[\chi D_{ij}F_{ij}]$. Haar integration by parts as in R566 gives, writing $N=\sqrt{\beta q}$,

```math
 \mathbb E[\chi B_i F_i]
 = N^{-1}\mathbb E\left[
 \{\chi(\mathrm{div}\,Y_i+\partial_{Y_i}\log w)+\partial_{Y_i}\chi\} F_i
 +\chi\,\partial^U_{Y_i} F_i+
 \chi\sum_j F_{ij}\partial_{Y_i} Z_j\right].
```

Consequently the terms containing $D_{ij}$ cancel exactly in $I'$. The coefficients of $F_i$ after summing absolute bounds over $O(q^2)$ indices cost $q^{-26.5+o(1)}$. Here and below the derivative of $\chi$ is treated separately, since it has at most polynomial growth confined to an exponentially small tail. Coefficients multiplying $`\|\nabla^U F_i\|`$ cost $q^{-46.5+o(1)}$. After summing over $O(q^4)$ ordered pairs the coefficients of $F_{ij}$ cost

```math
 q^{-44+o(1)}(1+\|\zeta\|/q).
```

All estimates are uniform in $s$. The geometry of a nearest commuting family never has to be differentiated.

For the Lipschitz comparison subtract $F(U,0)$ and convolve in the real $z$ coordinates with a centered Gaussian of standard deviation $q^{-22}$ per coordinate. The error is $O(q^{-21}L_z)$, since a standard Gaussian in that space has expected norm $O(q)$. The respective derivative bounds are $L_z$, $O(q^{22}L_U)$ and $O(q^{22}L_z)$, by differentiating the convolution density once and using the corresponding Lipschitz estimate. One may first smooth the $U$ argument by left translations against a smooth approximate identity on the compact group, preserving Lipschitz bounds, and pass to the limit at fixed $q$. Removing $\chi$ costs a negligible error since $`\|B\|+\|G\|`$ is bounded by a polynomial in $q$ and $`\|\zeta\|`$ globally. These bounds, $`\mathbb E\|\zeta\|=O(q)`$ and integration in $s$ prove the comparison.

**Trace moments of arbitrary fixed degree.** Mere Lipschitz comparison need not imply high moment convergence. For a fixed $n\ge1$ let $F$ be a product of normalized traces of words in the Hermitian matrices, of total degree at most $2n$. There is no explicit $U$ dependence. For each first or second derivative,

$$
 |F_i|+|F_{ij}|\le C_n H(Z),\qquad H(Z)=1+\sum_f\tau_q Z_f^{2n}.
$$

Each derivative inserts a matrix of operator norm at most one. Apply Hölder for normalized Schatten norms, filling missing factors with identities and bounding each normalized $2n$-norm by $H^{1/(2n)}$. The bound holds for $H$ itself with a fixed extra factor. On $`\|\zeta\|\le q^2`$ use the coefficient bounds just obtained. Outside, the Gaussian tail beats every power and $H$ has only polynomial growth for fixed $n$. Thus

$$
 |I_F'(s)|\le q^{-25}\mathbb E[\chi H(Z)]+O(q^{-100}).
$$

The right endpoint has $\mathbb E H(G)=O(1)$ as proved below. Apply the derivative inequality first to $H$ and integrate backwards to see $\sup_s\mathbb E[\chi H(Z)]=O(1)$. Apply it again to $F$. Removal of the cutoff therefore gives $\mathbb E F(B)-\mathbb E F(G)=o(1)$ for every such fixed trace polynomial.

## 3. Commuting Gaussian proxy and its row sums

On the good set of [Polynomial](../Draft-R566/Polynomial.md), choose a commuting approximation of the four relative doors within Frobenius error $\epsilon=q^{-21+o(1)}$, keeping $U_5$ unchanged when passing back to the five doors. For measurability a countable dense list of diagonal phases and unitary frames suffices. Take the first satisfying the bounds with slack by a factor of two. The Fourier estimate survives by continuity. Elsewhere choose identity relative doors. Denote the resulting tuple by $U^0$ and form $G^0=G(U^0)$ with the **same** $\zeta$. Then for every fixed finite $p$,

```math
 \left(\mathbb E\|G-G^0\|_F^p\right)^{1/p}\le q^{-20.5+o(1)}.
```

Indeed, the difference of the maps $JY_f$ is bounded by $P_m\epsilon$. Apply their adjoint difference to $\zeta/\sqrt q$ and use the exceptional probability bound. Thus in the Lipschitz comparison one may replace $G(U)$ by $G^0$ and $q^{-20}$ by $q^{-19}$ in the first error. For fixed trace moments one may pass from $G^0$ to $G$ by telescoping and Hölder once the trace bounds for $G^0$ are proved.

Condition on the tuple. In the common eigenbasis of the approximating relative doors, let $\theta_{xy}$ be the ordered phase difference and use $K,v,O,C_t$ from R566. At commutation $`J^*J`$ is the ring Hessian. In the complexification the cross covariance map $`Y_f^*J^*JY_g`$ acts by entrywise multiplication by

```math
 s_{fg}(\theta)=\frac{J_A}{a^2}
 f_m(\theta)^\dagger\,\frac{C_t(\theta)^2}{4}
 (K I-vv^\dagger)\,g_m(\theta) .
```

Here $f_m,g_m$ are the truncated four-component test functions. This follows directly from [Gauge §1](../Draft-R566/Gauge.md). In particular $s_{fg}(-\theta)=\overline{s_{fg}(\theta)}$ and $s_{fg}(0)=0$. In complex matrix coordinates the bilinear contraction reads

```math
 \mathbb E_\zeta[G^0_f(x,y)G^0_g(z,w)]
 =q^{-1}\delta_{xw}\delta_{yz}\,s_{fg}(\theta_{xy}).
```

To check orientation, use the complex linear traces against the matrix units $E_{yx}$ and $E_{wz}$ in the real covariance formula extended bilinearly. There is no same-orientation contraction for off-diagonal edges. Different unordered pairs are independent in this conditional Gaussian. The diagonal vanishes.

The crucial estimate is uniform in the row and in every good tuple:

$$
 \max_x\left|\frac1q\sum_y s_{fg}(\theta_{xy})-V_{fg}\right|\to0,\qquad
 \max_{x,y}|s_{fg}(\theta_{xy})|\le P_m.
$$

Indeed a row is integrated against a reflected translate of the empirical phase list. Its nonconstant Fourier coefficients at box radius $m$ are individually $O(e^{-cm/2})$ by [Window §6](../Draft-R566/Window.md) with the improved range from Polynomial. This is enough even after summing $O(m^4)$ terms. Truncation of the smooth tests can first be undone at uniform cost smaller than any inverse power of $m$ by their Fourier decay. The untruncated multiplier has sup norm $O(a^{-2}t)$ and Lipschitz bound $O(a^{-2}(t^2+t/a))$ by [Gauge §2](../Draft-R566/Gauge.md).

Product Fejér smoothing at degree $m$ therefore incurs uniform error $O(a^{-2}(t^2+t/a)\log(2m)/m)=o(1)$, exactly as in [the R566 paper](../Draft-R566/paper/SharedPole.pdf). The remaining Haar integral tends to $V_{fg}$ by the same change of variables and dominated convergence as in Gauge. Absolute row sums divided by $q$ are bounded as well, by pointwise Cauchy–Schwarz in the positive covariance matrix and then Cauchy–Schwarz over the row.

## 4. Trace words

At fixed good doors expand the normalized trace of a word of length $2k$ in $G^0$ and integrate by Gaussian pairings, obtained by repeated ordinary Gaussian integration by parts. Identify the two directed edges in each pair with endpoints reversed. After identification there is a connected graph with $k$ edges and $v\le k+1$ vertices. A free color label is summed at each vertex. Distinct vertices need not get distinct labels. Each contraction is bounded by $P_m/q$, and normalization supplies another $1/q$. Thus terms with $`v<k+1`$ vanish at fixed $k$.

Equality means that the graph is a tree. A leaf forces two adjacent reverse steps in the cyclic word, whose deletion removes one edge and one vertex. Repetition reduces a tree to the empty word. Conversely each deletion of adjacent paired positions removes a free intermediate vertex. The reducible pairings are exactly the noncrossing ones, since a crossing survives deletion of any disjoint adjacent pair and a noncrossing pairing always has an adjacent pair.

Sum over leaves of each tree from tips toward a root. The factor at a leaf converges uniformly to $V_{fg}$ by §3, irrespective of orientation. Bounded absolute row sums keep all preceding errors $o(1)$ along this fixed tree. The root sum cancels the trace normalization. This proves the stated rule for one trace in expectation. Odd moments vanish by symmetry.

For products of traces start with several cycles. Any contraction component joining $j\ge2$ cycles still has at most one more vertex than its number of pairs and now has the normalization $q^{-j}$. Its contribution vanishes. All remaining leading terms factorize. The estimates are uniform on good doors and bounds on exceptional tuples contribute negligibly. This proves the Gaussian moment bounds used in §§2–3 and, by those comparisons, the same product limits for $B$. Complex conjugation reverses words. Expanding each centered even absolute moment proves the claimed convergence in every finite $L^p$.

The one-test limit has moments $C_k V_{ff}^k$ at order $2k$, where $C_k=\binom{2k}k/(k+1)$ counts noncrossing pairings by the first-pair recursion. These are also the moments of the stated compactly supported density by elementary integration. This gives weak convergence in probability by the moment criterion, or by extracting a subsequence with simultaneous almost sure convergence of all moments, using the second moment for tightness and higher even moments for uniform integrability.

## 5. Spectral edge

Take one test $f$ with variance $V=V_{ff}$. In its Gaussian proxy the contraction weights $p_{xy}=s_{ff}(\theta_{xy})/q$ are symmetric and nonnegative. Fix $r>V$. On all good tuples, for large $q$ the row sums are bounded by $r$ and $\max p_{xy}\le r/d$ with $d=\lfloor\sqrt q\rfloor$. For a pairing of length $2k$ take a spanning tree of its $v$-vertex graph. Bound the $k-v+1$ remaining weights by $r/d$, then sum leaves of the spanning tree using the row bound. After normalization this pairing contributes at most

$$
 r^k d^{v-k-1}.
$$

This is $r^k$ times the **exact** corresponding pairing of a $d$ by $d$ Gaussian unitary ensemble $H_d$, whose coordinates on an orthonormal Hermitian basis are independent $N(0,1/d)$, including the diagonal. Indeed every edge then has weight $1/d$ and all vertex assignments count. This comparison remains valid for growing $k$ without any bound on the number of crossings.

For completeness we show

```math
 \mathbb E\,\tau_d H_d^{2k}\le 2(4+(k^2+1)/d)^k.
```

For complex unit $x$ set $X_x=x^\dagger H_d x$ and $T_x=\sqrt{2/d}\langle h,x\rangle_{\mathbb R}$ with $h$ standard real Gaussian in $2d$ coordinates. The increment variances are ordered because $`2-2|x^\dagger y|^2\le4(1-\mathrm{Re}\, x^\dagger y)`$. Hence $\mathbb E\sup X_x\le\mathbb E\sup T_x\le2$. Indeed for a finite net interpolate independent copies as $`\sqrt{1-u}\,X+\sqrt u\, T`$ and apply Gaussian integration by parts to the expectation of $\lambda^{-1}\log\sum_i e^{\lambda z_i}$. Its derivative is $\lambda/4$ times the expectation of the sum of increment-variance differences weighted by products of the two normalized exponential weights. It is nonnegative. Let $\lambda\to\infty$ and take dense nets using the integrable Frobenius bound.

Write $Z=\lambda_{\max}(H_d)$. As a function of standard Gaussian coordinates it is $1/\sqrt d$-Lipschitz. The Gaussian variance bound $`\mathrm{Var}\,h\le\mathbb E|\nabla h|^2`$ follows by differentiating $\mathbb E h(X)h(uX+\sqrt{1-u^2}Y)$ for independent standard vectors. Integration by parts gives the expected gradient inner product, bounded by the right hand side. Integrate over $0\le u\le1$ and use smooth approximation for Lipschitz functions and their fixed powers.

Apply this to $Z$ and $Z^k$. Since $0\le\mathbb E Z\le2$ (the maximal eigenvalue dominates the normalized trace), $\mathbb E Z^2\le4+1/d$. Cauchy–Schwarz gives

```math
 \mathbb E Z^{2k}\le(\mathbb E Z^k)^2+(k^2/d)\mathbb E Z^{2k-2}
 \le (4+(k^2+1)/d)\,(\mathbb E Z^{2k})^{1-1/k}.
```

The last step uses $`(\mathbb E Z^k)^2\le\mathbb E Z^2\,\mathbb E Z^{2k-2}`$ and monotonicity of root moments. The negative of the least eigenvalue has the same distribution, yielding the claimed bound.

For each $h>2\sqrt V$ choose $r>V$ so $`4r<h^2`$ and take $k=\lceil(\log q)^2\rceil$. Markov's inequality gives

```math
 \Pr_\zeta(\|G_f^0\|_{\rm op}>h)\le 2q
 \left(\frac{r(4+(k^2+1)/d)}{h^2}\right)^k
```

on good tuples. Hence the upper tail there beats every power of $q$. The same is true for $G_f(U)$, since on the same good event the difference is bounded by $`q^{-21+o(1)}\|\zeta\|/\sqrt q`$. Apply §2 to a piecewise linear ramp in the operator norm between two fixed thresholds above $2\sqrt V$. This gives the upper bound in probability for the original $B_f$, with probability $O_h(q^{-20})$ for each fixed excess. When $V>0$ weak convergence of the empirical law supplies a matching lower bound at both edges. At $V=0$ the upper bound suffices.

## 6. What a route translates

In four independent relative-door coordinates use the paper's invertible matrix $A$ with $k=A\theta$. Take a closing word $W_x$ in the relative doors and their inverses of length $O(1/a)$ and signed counts $n$ such that $a A^{-T} n\to x$. Rounding $A^T x/a$ gives one such choice. Measure

$$
 B_{f,x}=W_x B_f W_x^\dagger .
$$

The same joint trace and spectral theorem holds for any fixed finite list of these matrices with tests replaced by $f_x(p)=e^{-ix\cdot p}f(p)$. It also holds for their fixed real linear combinations. Indeed substitute $T\mapsto Y_f(W_x^\dagger T W_x)$ for $Y_f$ in §2. The derivative cost is still $P_m$, including a term for the moving word. In §3 the commuting profile acquires the phase $e^{i(n_x-n_y)\cdot\theta}$ for translations indexed by $x,y$. Its derivative costs $O(1/a)$ times the old sup norm, already covered by the Fejér estimate. At $k=ap$ the factor tends to $e^{i(x-y)\cdot p}$. Linear combinations simply sum the corresponding matrix maps before taking their positive Gram form. No hidden frame is required to implement the conjugating word if the relative operations and their inverses are available.

There is also a derivative version. For a fixed count $n$ with a fixed word, $(WB_fW^\dagger-B_f)/a$ has limiting test $-i(n\cdot A^{-1}p)f(p)$. On the support of the exact rescaled test the difference multiplier $(e^{-in\cdot\theta}-1)/a$ is bounded and its derivative is $O(1/a)$. Truncation outside that support remains negligible after any fixed polynomial loss. Thus the same proof applies. A single relative step acts nearly trivially in operator norm at these scales. Many such steps can implement a finite translation.

**A fourth-order test of the interpretation.** The trace of $B_f B_g B_f B_g$ tends to $2V_{fg}^2$. The trace of $B_f^2 B_g^2$ tends to $V_{ff}V_{gg}+V_{fg}^2$, with both traces normalized. Therefore

```math
 \tau_q\!\left([B_f,B_g]^\dagger[B_f,B_g]\right)
 \longrightarrow 2(V_{ff}V_{gg}-V_{fg}^2).
```

In particular orthogonal unit tests give two. For $g=f_x$ the cross covariance is a Fourier transform of an integrable function and tends to zero as $|x|\to\infty$. Taking the size limit first leaves a commutator cost approaching $2V_{ff}^2$ even at large translation. This concerns matrix multiplication on the common color register. It rules out interpreting this very multiplication as the product of mutually commuting separated readings. It supplies no superluminal signal or proof about commutators of local Lorentzian fields. Scalar probe outcomes, matrices, and a reconstructed algebra of physical observables are distinct objects.

## 7. What can be checked at small sizes

[The independent calculations](matrix.py) check contractions, translations and high-moment comparison at finite sizes. The script enumerates all 124 pairings from orders two through eight. Two profiles check the termwise comparison, including an inhomogeneous control. For a separate flat off-diagonal profile with variance $1/(q-1)$ and zero diagonal, the spectral fourth moment is exactly two in expectation. Conditional on a probe $u$ the corresponding scalar Gaussian variance is $q(1-\sum_i|u_i|^4)/(q-1)$. Its fourth moment follows by averaging three times the squared variance using the uniform simplex law of the squared moduli of a complex Haar vector. This calculation gives about 2.999 at $q=4096$.

For the finite door calculations the test is an explicit short Fourier polynomial with real coefficients. We omit the common scale $\sqrt{J_A}/a$ in both compared expressions. There are 2,886 real-Jacobian versus complex covariance entries and nine noncommuting mixed derivatives tested. The full high-penalty ensemble and its limit are not sampled. The assertions above are conditional on the analytic equilibrium estimates quoted in §1. The small program and the older Lean lemmas do not formalize the argument.
