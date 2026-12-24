# The clock cost of imitating a relativistic exchange law

[R85 overview](../README.md) · [Run the checks](../Checks.md)

Daniel John Murray · Bounded Observer programme · R85 · Working research · 24 December 2026

[Study overview](../README.md) · [One-mode example](../Rival/README.md) · [Contact class](../Contact/README.md) · [Lean](Delay.lean) · [Proof log](Lean-log.txt) · [Calculations](check.py) · [Output](results.txt)

**Main result.** Fix a finite interval of positive momenta with nonzero length. Two passive point contacts can imitate a particular relativistic spin exchange probability there to any prescribed root mean square error $\epsilon>0$. For small $\epsilon$, the least possible phase slope of **each** reflection grows as $\log(1/\epsilon)$, up to positive constants depending on the fixed bands and target. The minimum number of internal poles in **each** contact has the same order. These conclusions allow different hidden signs at different momenta. They require a specified common reference for the clock.

An exchange measurement compares two waves. It cancels a phase accumulated by both. A clock at a calibrated location can detect the time each wave spends relative to a reference reflection. This gives a way to tell a well-fitted substitute from a target whose individual delays stay bounded. The target rate by itself imposes no upper limit on either delay.

## 1 · The two models and the observable

Use dimensionless variables

```math
k=\mu\sinh(u/2),\quad w=e^{u/2},\quad x=k/\mu,\quad
p_*(u)=\frac{g^2}{u^2+g^2},\qquad \mu,g>0.
```

Here $u$ is a relative rapidity. The scale $g=\pi$ is selected by the [specific crossing condition of R82](../../R82/Cross/README.md), based on the [SU(2) example of Nakayashiki and Takeyama](https://arxiv.org/pdf/math-ph/0105040#page=2). Allowing free $g$ also covers the R84 numerical comparison. We are asking how well a nonrelativistic boundary device can imitate the curve as a function of the physically calibrated momentum. No relativistic structure is inferred from its success.

Let $S(k),T(k)$ be scalar singlet and triplet reflections. For the lower bound suppose each is holomorphic and bounded by one for $`\mathrm{Im}\, k>0`$, and smooth with modulus one on the relevant real axis. For simplicity take analytic continuation across each positive real point. Finite [nonnegative point contacts](../Contact/README.md) have these properties, as [shown directly](../Rival/README.md). The detector measures

$$
p=|S-T|^2/4 .
$$

Use a uniform draw of $w$ on $I=[a,b]$, $`1<a<b<\infty`$. Put $`\epsilon^2=\mathbb E_I (p-p_*)^2`$. A density bounded above and below on the band gives equivalent asymptotic orders. At $u_0>0$ let $D_S,D_T$ be the individual derivatives of phase with respect to $u$ at the same reference plane. Phase here is unwrapped locally. On any compact subinterval of positive momenta the Jacobians to momentum and to the energy $E=k^2$ are positive and bounded above and below. For a narrow packet the energy derivative gives the phase contribution to group delay in units with $\hbar=1$. The statement concerns phase slopes. A distorted pulse peak or the first possible arrival can behave differently. See [Smith's lifetime matrix](https://doi.org/10.1103/PhysRev.118.349) for the energy derivative convention.

**Precise claim.** For every fixed compact clock band $J\subset(0,\infty)$ of rapidities, even one disjoint from the fitted band, every admissible pair with small enough RMS error satisfies

$$
\min_{u_0\in J}\min(D_S,D_T)\ \ge\ c_1\log(1/\epsilon).
$$

Finite contacts exist with RMS error at most $\epsilon$ and $\max_J\max(D_S,D_T)\le c_2\log(1/\epsilon)$, for sufficiently small $\epsilon$. Both constants can depend on $I,J,g$. A positive length $J$ will be used for the pole count. Exact agreement on a band is impossible for a pair with finite slopes.

## 2 · From probability alone to an analytic inequality

In the open strip $`0<\mathrm{Im}\,u<2\pi`$, the number $w=e^{u/2}$ lies in the upper half-plane. The momentum $k=\mu(w-1/w)/2$ also lies there. Crucially the two points

```math
u_1=u_0+i v,\qquad u_2=2\pi i-u_1,\qquad 0<v\le\pi/2
```

give **the same momentum**. Write $A(u)=(u-ig)/(u+ig)$ and abbreviate the composed amplitudes by $S,T$. Define

$$
H(u)=\frac{(A S-T)(A T-S)}4 .
$$

It is holomorphic and bounded by one on this strip. On the measured band $|S|=|T|=|A|=1$. Expanding and dividing by $ST$ gives $`H/(ST)=A(p-p_*)`$. This is the reason a probability-only observation works. Neither the sign of the relative phase nor its continuity from one sign choice to the next has to be reconstructed.

At least half of $I$ has $`|p-p_*|\le\sqrt2\,\epsilon`$. Denote that subset by $G$. Write $w_j=e^{u_j/2}$. The harmonic weight of $G$ at $w_j$ is

```math
\omega_j=\frac1\pi\int_G\frac{\mathrm{Im}\,w_j}{|s-w_j|^2}\,ds.
```

For $`\delta=\sqrt2\,\epsilon<1`$,

$$
|H(u_j)|\le\delta^{\omega_j}.
$$

For completeness, send $w_j$ to zero by a disk map. Apply the submean inequality to the logarithm of the modulus on circles of radius tending to one. The logarithm is bounded above by zero. On the arcs corresponding to $G$ its boundary upper limit is at most $\log\delta$. Truncating the logarithm below before taking limits handles zeros. The argument derivative of $(s-w_j)/(s-\bar w_j)$ gives the displayed weight. This is the two-constants argument. For zero error take any positive tolerance and pass to the limit.

Take $U=\max J$ and $W=e^{U/2}$. Each $|w_j|=r$ lies in $[1/W,W]$ and $`\mathrm{Im}\, w_j=r\sin(v/2)\ge rv/\pi`$. Therefore both $\omega_j\ge hv$, where

```math
h=\frac{b-a}{2\pi^2}\min_{r\in\{1/W,W\}}\frac r{(b+r)^2}>0 .
```

The minimum over the whole interval is at an endpoint by differentiation. At each of the two preimages at least one of $|A_j S-T|, |A_j T-S|$ is at most $2\delta^{hv/2}$. Both choices are allowed. The determinants for equal and opposite choices have magnitudes

$$
|A_1-A_2|=\frac{2g|u_1-u_2|}{|(u_1+ig)(u_2+ig)|},\qquad
|1-A_1 A_2|=\frac{4\pi g}{|(u_1+ig)(u_2+ig)|}.
$$

Both are at least $d_0=2\pi g/[U^2+(2\pi+g)^2]$. The two linear relations concern the **same two unknowns** because the momenta coincide. Eliminating one unknown and using $|A_j|\le1$ gives

$$
\max(|S|,|T|)\le M=\frac4{d_0}\delta^{hv/2}
$$

at that upper half-plane momentum. [Lean](Delay.lean) checks both determinant estimates from the two linear inequalities, including the mixed sign case. The analytic estimates preceding them are written arguments.

## 3 · Turn the interior amplitude bound into a clock bound

For either channel let $f(w)$ be its reflection composed with the momentum map. Set $w_0=e^{u_0/2}$. Schwarz's lemma after moving a point $z$ to zero in source and target gives

```math
\frac{(1-|f(z)|^2)(1-|f(w_1)|^2)}{|1-\overline{f(z)}f(w_1)|^2}
\ge \frac{4\mathrm{Im}\,z\mathrm{Im}\,w_1}{|w_1-\bar z|^2}.
```

This is the two-point Schwarz–Pick inequality. Take $z=w_0+i y$ and send $y$ down to zero. If $D$ is the phase derivative with respect to $u$, then $1-|f(z)|^2=4yD/w_0+o(y)$. Using $|f(w_0)|=1$ and $w_1=w_0e^{iv/2}$ gives

$$
K(1-|f(w_1)|)^2\le D(1-|f(w_1)|^2),\qquad K=\tfrac12\cot(v/4).
$$

Constant unit reflections cannot have the interior bound $M<1$. For the others, $D\ge K(1-M)/(1+M)$ whenever $M<1$. Choose

$$
L=\log(1/\delta),\qquad v=\frac{2\log(8/d_0)}{hL}.
$$

As soon as $v\le\pi/2$ we have $M=1/2$ and $K\ge1/v$, using $\tan t\le 2t$ on $[0,\pi/8]$. Consequently

$$
\boxed{\displaystyle
\min(D_S,D_T)\ge\frac{h\log(1/(\sqrt2\epsilon))}{6\log(8/d_0)} .}
$$

The constants are deliberately conservative. For $I=[2,4]$ and $U=\log 16$ the [numerical check](results.txt) shows how extreme a precision this simple proof requires before its asymptotic inequality applies. It should not be used as a practical estimate of the delay for a particular apparatus. For any desired finite clock budget one can, however, give a positive error floor by inverting the inequality together with its threshold.

## 4 · A construction at the same order

Use $x=k/\mu$, $A_0=2/g$, $X=(b-1/b)/2$ and $\rho=X^2/(2+X^2)<1$. The [two-channel construction](../Rival/README.md) gives

```math
F_*(x)=A_0\mathrm{arsinh}\,x=A_0 x\int_0^1\frac{d\nu(z)}{1+x^2z},\qquad
z=V^2\sin^2\Theta
```

where $V$ is uniform on $[0,1]$ and $\Theta$ is independently uniform on $[0,\pi/2]$. Its moments are $`\int z^j\,d\nu=\binom{2j}j/[4^j(2j+1)]`$, by direct integration and the reduction formula for even sine powers.

Choose an $n$-point positive quadrature for $\nu$ exact through degree $2n-1$. To see it exists, take the monic degree-$`n`$ orthogonal polynomial. Its $n$ roots are distinct and interior, since otherwise multiplying by the product of its interior sign-changing factors contradicts orthogonality. Integrate the Lagrange interpolation polynomials at the roots to get the weights. Dividing any polynomial of degree at most $2n-1$ by the orthogonal polynomial proves exactness. Applying exactness to the squares of the interpolation polynomials proves strict positivity.

Expand the kernel in powers of $-x^2(z-1/2)/(1+x^2/2)$, keeping terms through degree $2n-1$. The remainder equals the original kernel times the $`2n`$th power of this ratio. It is bounded by $\rho^{2n}$ on $[0,X]$. The integral and quadrature of the polynomial agree, so the discrepancy is at most $2\rho^{2n}$. Mix the quadrature with a mass $\rho^{2n}$ at zero, scaling the other weights by $1-\rho^{2n}$. This adds at most $\rho^{2n}$ to the discrepancy and keeps the high-momentum exchange limit zero. Call the resulting function $F_n$. We have

```math
|F_n-F_*|\le3A_0 X\rho^{2n},\qquad
|p_n-p_*|\le 3A_0 X\rho^{2n}.
```

The second inequality uses $|d(1+F^2)^{-1}/dF|\le1$. The [explicit factorization](../Rival/README.md) realizes the ratio $(F_n-i)/(F_n+i)$ or its inverse by two nonnegative contacts with $n+1$ and $n$ factors $(x-i\alpha)/(x+i\alpha)$, all $\alpha>0$. Each contributes $2\alpha/(x^2+\alpha^2)\le1/x$ to the phase slope in $x$. On a fixed compact positive clock band, conversion to $u$ costs only a bounded factor. Taking $n$ of order $\log(1/\epsilon)$ proves the upper bound.

**How many internal levels?** Each product with $N$ factors here needs $\lfloor N/2\rfloor$ positive contact poles. Conversely a contact with $m$ distinct coupled poles has rational reflection of degree at most $2m+2$ in $k$ by clearing denominators. Its phase derivative integrates over the whole real momentum line to at most $2\pi(2m+2)$ by the elementary factors in [Rival](../Rival/README.md). All slopes are nonnegative. Integrating the lower bound over any positive length $J$ forces $m$ in each channel to grow at least logarithmically. Adding uncoupled states cannot help. This proves matching orders for the pole count and the delay, with no optimal prefactor claimed.

## 5 · What a bounded observer can record

Draw one momentum by drawing $w$ uniformly in the fitted interval. At this same setting run two independent trials, recording exchange indicators $Y_1,Y_2$. Keep the real score

```math
(Y_1-p_*)(Y_2-p_*).
```

Its expectation conditional on the setting is $`(p-p_*)^2`$, so its average over settings estimates the squared error used in this theorem. [Lean](Delay.lean) verifies the two-bit identity. The scores lie in $[-1/4,1]$. With $N$ independent pairs the probability of an absolute estimation error above $t$ is at most $2\exp(-32Nt^2/25)$ by the [bounded-sum inequality](https://doi.org/10.1080/01621459.1963.10500830). A shared random drift between the two trials can add a covariance term. A fixed discrete list of settings is vulnerable to the [exact interpolation examples](../Interpolation/README.md). Unknown packet width replaces the point probability with a smeared one. This is a way to specify the mathematical observable, with no claim that the extreme precision implied by the conservative lower constant is attainable.

For a separate finite comparison, [Flight](../Flight/README.md) specifies the **full** target including its scalar phase. A transverse spin measurement and an arrival-time centroid then have a finite gap without requiring ultra-precise exchange probabilities.

## Scope of verification

The [calculation](check.py) checks the residual, both determinants, harmonic weight and derivative inequalities numerically, tests the paired-score identity with exact fractions, and reconstructs quadratures and products at high precision. The seven [Lean results](Delay.lean) prove the elimination, paired-score and slope inequalities given their inputs. Complex continuation, the submean and Schwarz–Pick arguments, Gaussian quadrature, and the realization theorem remain written mathematics. This note derives a cost within a class of passive models. No priority claim or experimental confirmation is implied.
