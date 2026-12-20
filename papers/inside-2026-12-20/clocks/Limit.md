# Moving the walls past the mode sum

**20 December 2026 · Technical supplement · Conditional mathematical result**

For the scalar chain below the wall limit commutes with the weighted mode integral, including at the light end. It also commutes with refinement of the specified Gauss quadrature. **At fixed lattice spacing the two clocks still differ.** For the Gaussian input centred 20 links from the cut the limiting ratio, direct clock over sharp entropy response, is approximately **1.00006936**. The strict inequality follows analytically. The digits are a [numerical check](check_limit.py).

## 1. The comparison

Take sites $i=1-h,\ldots,h$, positions $i-1/2$, unit links, and zero field just beyond either end. For $m>0$ let $A$ have diagonal $2+m^2$ and adjacent entries $-1$. Perturb $A$ to $A+\epsilon B$, where $B=\mathrm{diag}(b_i)$ restricts one fixed nonnegative profile on the integers with $\sum_i(1+|i|)b_i<\infty$. Dots denote derivatives at zero. The ground state has covariances $X=A^{-1/2}/2$, $P=A^{1/2}/2$ and no mixed covariance, in units $\hbar=1$.

Write $S_h$ for the **derivative** of the entropy in nats on $i\ge1$. The direct clock measures the change in the expectation of a fixed quadratic observable. There is no explicit derivative of its coefficients. With $`y_i=(i-1/2)_+`$ it reads

$$
D_h=\pi\sum_i y_i(\dot P_{ii}+m^2\dot X_{ii})
+\pi\sum_{i=1}^{h-1}i(\dot X_{ii}+\dot X_{i+1,i+1}-2\dot X_{i,i+1}).
$$

Counting the final link to the wall would give $C_h=D_h+\pi h\dot X_{hh}$. The omitted link is included in the state preparation in both cases.

For each $T=S,D,C$ the limit $T_\infty(m)$ exists for $m>0$ and, for $`0<M<\infty`$,

```math
\lim_{h\to\infty}\int_0^M mT_h(m)\,dm
=\int_0^M mT_\infty(m)\,dm. \tag{1}
```

Take ratios **after** integration. This statement concerns the sharp half-chain and the two direct readings. It makes no assumption about a minimizing purification or its differentiability.

## 2. Control the sharp derivative before sending the walls away

Reflect $i\mapsto1-i$. The two halves have equal entropy for every pure state on the row. Thus the derivative at this symmetric background is unchanged by replacing $B$ by its reflection average. In even and odd coordinates let $U,V$ be the positive roots of the resulting half-size stiffness blocks, respectively. Both squared blocks have the same perturbation $b$ on the half-row. At zero, $`V^2=U^2+2e_1e_1^*`$.

In fact $V-U>0$ as a quadratic form. The square-root integral and rank-one inverse formula give

```math
V-U=\frac{2}{\pi}\int_0^\infty
\frac{\sqrt t\,w_tw_t^*}{1+2e_1^*w_t}\,dt,\qquad
w_t=(U^2+tI)^{-1}e_1 .
```

Orthogonality to every $w_t$ implies orthogonality to all powers of $U^2$ applied to $e_1$ by expansion at large $t$. The nonzero nearest-neighbour entries make those vectors span a dense subspace. This holds on the half-line as well. In finite size all symplectic eigenvalues below exceed $1/2$, so the ordinary entropy derivative used in the reflection argument exists.

The right covariances are $(U^{-1}+V^{-1})/4$ and $(U+V)/4$. Set $Z=U^{-1/2}VU^{-1/2}$. The canonical change $q\mapsto U^{1/2}q$, $p\mapsto U^{-1/2}p$ makes the two covariances $(I+Z^{-1})/4$ and $(I+Z)/4$. For an eigenvalue $\lambda=e^u$ of $Z$ the oscillator has occupation $N=\sinh^2(u/4)$. This is the standard [Gaussian mode decomposition, Eqs. 12–16](https://arxiv.org/pdf/2007.01804#page=5). Its entropy is $g(N)=(1+N)\log(1+N)-N\log N$. Consequently

$$
\phi(u)=\frac{d}{du}g\big(\sinh^2(u/4)\big)
=\tfrac12\sinh(u/2)\mathrm{arsinh}(1/\sinh(u/2))
\quad (u>0).
$$

It extends continuously by zero at $u=0$ and satisfies $0\le\phi\le1/2$. This bounded derivative avoids the divergent derivative with respect to occupation at a pure mode.

For $Vv=\lambda Uv$, $`v^*Uv=1`$, the change in $\log\lambda$ is $`v^*\dot Vv/\lambda-v^*\dot Uv`$. At a repeated eigenvalue sum this expression over an orthonormal basis in the $U$ metric, which gives the trace of the first-order splitting. With $a=U^{-1/2}\dot U U^{-1/2}$ and $c=U^{-1/2}\dot V U^{-1/2}$ this yields

$$
S_h=\mathrm{Tr}\big[\phi(\log Z)(Z^{-1}c-a)\big]. \tag{2}
$$

Both root derivatives are positive since $`\dot U=\int_0^\infty e^{-tU}b e^{-tU}\,dt`$ and likewise for $V$. Bounding the two terms separately gives

$$
|S_h|\le\tfrac12\mathrm{Tr}(U^{-1}\dot U+V^{-1}\dot V)
=\tfrac14\mathrm{Tr}(A^{-1}B)
\le\frac{\sum_i b_i}{4m\sqrt{m^2+4}}
\le\frac{\sum_i b_i}{8m}. \tag{3}
$$

The middle equality uses the root equations and reflection. The inverse diagonal is bounded by the infinite-row Green function given below.

For fixed $m>0$ extend each half-size stiffness by $m^2I$ beyond its last site and its perturbation by zero. The stiffnesses converge strongly to the half-line blocks, with spectrum in $[m^2,m^2+4]$. Continuous functions of the blocks converge strongly by polynomial approximation. The perturbations converge in trace norm. The integral for each root derivative converges in trace norm by finite-rank approximation and the majorant $`e^{-2tm}\|b\|_1`$. Thus $a,c$ converge in trace norm. The other factors in (2) converge strongly with uniform bounds, so the traces converge. This step requires no infinite-volume entropy differentiation.

## 3. An exact identity for the direct clock

By linearity first take one unit input at site $r$. Write

$$
\mu^2=m^2+\omega^2,\quad \kappa=2\mathrm{arsinh}(\mu/2),\quad
s=\sinh\kappa,\qquad G=(A+\omega^2 I)^{-1},\quad g_i=G_{ir}.
$$

Differentiating the elementary resolvent integrals gives $`\dot X=-\pi^{-1}\int_0^\infty gg^*d\omega`$ and $`\dot P=\pi^{-1}\int_0^\infty\omega^2gg^*d\omega`$. The infinite-row solution is $g_i^\infty=e^{-\kappa|i-r|}/(2s)$. In a box $0\le g_i\le g_i^\infty$ by the difference equation and positive boundary comparison.

With $Y=\mathrm{diag}(y_i)$, the position quadratic form including the wall equals $(AY+YA)/2$ plus $1/4$ in the two off-diagonal entries crossing the cut. Multiplication by $g$ therefore gives the integrand $2\omega^2\sum_i y_i g_i^2-y_rg_r-g_0g_1/2$ for $C_h$. Since $\partial_\omega g_r=-2\omega\sum_i g_i^2$ and $\omega g_r$ vanishes at both endpoints, subtracting the integrated total derivative gives

```math
C_h(r)=\int_0^\infty\left[2\omega^2\sum_i(y_i-y_r)g_i^2-\tfrac12g_0g_1\right]d\omega,
\qquad D_h(r)=C_h(r)+h\int_0^\infty g_h^2\,d\omega. \tag{4}
```

The distance weight has disappeared from the bound. Indeed $|y_i-y_r|\le|i-r|$ and $\sum_{j\in\mathbb Z}|j|e^{-2\kappa|j|}=1/(2s^2)$. Thus the absolute integrand of $C_h$ is bounded by

$$
\frac{\omega^2}{4s^4}+\frac{1}{8s^2}
\le\frac{\omega^2}{4\mu^4}+\frac1{8\mu^2},
\qquad |C_h(r)|\le\frac{\pi}{8m}.
$$

For the last link retain only the right wall. Its image solution at $h$ is $e^{-\kappa d}$, $d=h+1-r\ge1$, an upper bound on $g_h$. Hence

$$
h g_h^2\le(1+|r|)d e^{-2\kappa d}
\le\frac{1+|r|}{e^{2\kappa}-1}\le\frac{1+|r|}{\mu^2}.
$$

For fixed $m,r$ this term vanishes in the limit and the Green function tends to the full-line one. Integration gives a bound $\pi(1+|r|)/(2m)$ on the extra term. Summing against $b_r$ proves convergence, $D_\infty=C_\infty$, and a common $O(1/m)$ bound. Together with (3) this proves (1).

**Refining the quadrature.** The convergence above is uniform for $m$ in compact subintervals of $(0,M]$. For (2), polynomial approximation on a common spectral interval gives strong convergence on each fixed vector uniformly there, and the trace-norm majorant uses the smallest $m$. For (4), apply the same approximation to the resolvent at each $\omega$, then the summable bounds above to the uniform errors. Under $m=Mz^2$ the integrands become $2M^2 z^3T_h(Mz^2)$. They are uniformly $O(z)$ at zero, so convergence is uniform on $[0,1]$ after filling in zero. Positive Gauss–Legendre weights on this interval sum to one. The quadrature of the difference is bounded by its sup norm, and the rule converges on the continuous limit by polynomial approximation. Either order of limits and simultaneous refinement therefore agree. A fixed 12-point rule alone converges under wall removal to its own 12-point limit.

## 4. What remains when the walls have gone

For a unit input let $p=|2r-1|$. In (4) the infinite-row sum is $g_0g_1\cosh\kappa/(4s^2)$ by a geometric series, with $g_0g_1=e^{-p\kappa}/(4s^2)$. Integrating the derivative of $\omega e^{-p\kappa}/s^2$ gives

$$
D_\infty(r)=-\frac1{16}\int_0^\infty
\frac{e^{-p\kappa}}{s^2}\left(1+\frac{p\omega^2}{s}\right)d\omega<0. \tag{5}
$$

This is reflection invariant, so one may use the averaged input on both sides of the comparison.

The following identification uses a published input beyond the limit proof. The infinite half-chain quadratic entanglement Hamiltonian for this normalization is given by [Eisler, Di Giulio, Tonni and Peschel, *J. Stat. Mech.* 103102 (2020)](https://doi.org/10.1088/1742-5468/abb4da), [Eqs. 27–29](https://arxiv.org/pdf/2007.01804#page=8). Our $m$ is their rescaled frequency $\omega$. Their site and link weights $2i-1$ and $2i$ are twice our distances, so their coefficients multiply those of the direct observable by

$$
F(m)=\frac{2\sqrt{k}}{\pi}K\big(\sqrt{1-k^2}\big),\qquad
k=e^{-2\mathrm{arsinh}(m/2)},
$$

where $K$ uses the elliptic **modulus**. To check that pairing these coefficients with the covariance derivatives gives precisely the limit of (2), keep the canonical change of §2 fixed at zero. The new covariance derivatives are $-(a+Z^{-1}cZ^{-1})/4$ and $(a+c)/4$. In a mode of $Z$ the quadratic position and momentum coefficients of the negative logarithm of the state are $\eta\sqrt{\lambda}$ and $\eta/\sqrt{\lambda}$, with $\eta=\log((N+1)/N)$. Pairing with the derivatives and taking half the trace gives (2), since $\eta(\sqrt{\lambda}-1/\sqrt{\lambda})/8=\phi(\log\lambda)$.

The trace step can first be taken with spectral cutoff $Z\ge1+\delta$. The cutoff tends strongly to the identity by the strict form argument in §2. At fixed $m>0$ the products of the published quadratic coefficients with the corresponding covariance derivatives are trace class. Indeed the coefficients are banded and grow at most linearly, while $\sum_{i,j}(1+|i|)|G_{ir}G_{rj}|\le C(m)(1+|r|)/s^2$ by the exponential kernel, and $(1+\omega^2)/s^2$ is integrable. The fixed canonical change conjugates these products by bounded invertible operators. Thus the cutoff traces converge, and the combined expression on the right converges by boundedness of $\phi$.

It follows that $S_\infty(m)=F(m)D_\infty(m)$. For $m>0$ the factor $F$ is the mean of $f=\sqrt{k/(\cos^2\theta+k^2\sin^2\theta)}$ on $[0,\pi/2]$. Substituting $\tan\theta$ gives mean square one, so $F<1$ strictly. Also $f$ lies between $\sqrt{k}$ and $1/\sqrt{k}$, giving $f^2+1\le(\sqrt{k}+1/\sqrt{k})f$. Thus $F\ge1/\sqrt{1+m^2/4}$. For every nonzero allowed input,

```math
1<\frac{\int_0^M mD_\infty(m)\,dm}{\int_0^M mS_\infty(m)\,dm}
\le\sqrt{1+M^2/4}.
```

Wall removal alone leaves a lattice correction. Sending the upper mass in lattice units to zero removes it.

## 5. Reproduction and numerical floor

Run `python -B check_limit.py` with NumPy. The [checker](check_limit.py) compares (2) and (4) with direct finite covariance calculations, then integrates (5) against $b_r=\exp[-((r-1/2-20)/4)^2]$ with $M=1/4$. It uses $\rho=\sqrt{m^2+\omega^2}$, $t=\omega/\rho$, so $`m\,dm\,d\omega=\rho^2\,d\rho\,dt`$, and $x=e^{-\kappa/2}$ to compactify the radius. The site sum runs from $-24$ to $65$. Orders 32 and 64 agree to within $10^{-11}$ in both integrals. This compares numerical resolutions without certifying the final digits.

| Infinite-row quantity | Numerical value |
| --- | ---: |
| Integrated direct response | −0.015079084108 |
| Integrated sharp response | −0.015078038280 |
| Direct divided by sharp | 1.0000693610 |

An implementation may replace the squared symplectic eigenvalue $e$ by $\max(e,1/4+\delta)$ in the entropy slope $g'(\sqrt e-1/2)/(2\sqrt e)$. This is a clipped gradient. In exact arithmetic that positive decreasing slope can only be reduced, so the same convergence proof holds. The changed $\phi$ differs by at most $`\tau=\sqrt\delta\,\mathrm{arsinh}(1/(2\sqrt\delta))`$, the value at the clipping threshold, since $\phi$ increases there. Repeating (3) gives $|S_h^{\rm clip}-S_h|\le\tau\sum b_i/(4m)$. The table uses the unclipped limit. The bound covers the floor, including $\delta=10^{-14}$, and excludes roundoff in the matrix algorithms. No estimate here controls the optimized room across a finite gap.
