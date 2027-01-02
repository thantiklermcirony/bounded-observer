# A third free response from the same five operations

**R566 · Written theorem for review**  
[Paper and notation](paper/SharedPole.pdf) · [Clifford identity](Curvature.md) · [Reflection at finite spacing](VectorWall.md) · [Actual equilibrium fluctuations](Fluctuations.md) · [Checks](gauge.py) · [Output](gauge.txt)

The scalar and spinor in the paper have the same long-wave denominator. The curvature of the energy in the [original ensemble](../Draft-R560/Microscopic.md) supplies a third response. Only after a choice of time and restriction to conserved probes does it give the two free transverse polarizations. The result is conditional on the specified model. No separate Maxwell lattice, gauge group selection or physical coupling to a charge enters the calculation.

## 1. Finite identity

Take the five doors before fixing the fifth. Differentiate along $U_i(s)=e^{isY_i}U_i$ in Hermitian matrices, with real metric $`\sum_i\mathrm{tr}\,Y_i^2`$. Let $H$ be the Hessian of the ring cost $S$ in these coordinates, complexified. The tangent index uses the common left frame. Always form the phases from the relative doors $U_iU_5^\dagger$, which leave the action unchanged. In a commuting relative tuple, take one ordered color pair with phase ratios $z_i$ and tangent components $y_i$. Set

```math
 O=\sqrt{4/5}\,[r_1\ \cdots\ r_5],\quad
 v=\sqrt5\,Oz,\quad K=25-|\sum z_i|^2=\|v\|^2 .
```

Then $OO^T=I_4$ and $O^TO$ projects off the common direction. In this sector the compressed Hessian is exactly

$$
 H_c=O H O^T= K I_4-vv^\dagger .
$$

Indeed the difference $U_iU_j^\dagger U_k-U_kU_j^\dagger U_i$ vanishes at the commuting point. Its derivative times the adjoint common word is

```math
 i\bar z_j\{(z_j-z_k)y_i+(z_k-z_i)y_j+(z_i-z_j)y_k\}.
```

Sum the squared norms. By Cauchy–Binet this is the Gram determinant of $\mathbf 1,z,y$, or $K$ times the squared component off $\mathbf1,z$ when $K>0$. For $K=0$ all derivatives vanish. This is the [earlier ring calculation](../Draft-R560/Crossover.md) in compressed coordinates. It identifies a common motion, a longitudinal direction and three transverse directions at nonzero Euclidean momentum. The absence of a restoring force along common motion holds for the five-door formulation. Deleting the fifth tangent before taking the orthogonal quotient would use a different metric.

At an arbitrary nearby tuple the Hessian changes in operator norm by $O(\epsilon)$ if all relative doors change by at most $\epsilon$ in operator norm. Differentiate the six-letter traces twice. In each difference term two factors are tangent matrices, each measured in Frobenius norm, and all other factors have bounded operator norm with one difference factor. Apply trace Cauchy–Schwarz and polarize. The constant is independent of $q$.

## 2. A regularized inverse, including the full weight

For the ring alone assume the hypotheses and scales of Theorem 1 in the paper. The following also holds with $H$ replaced by the Hessian of

$$
 S_{\rm eff}=S-\beta^{-1}\log|\det\mathcal W_L|
$$

provided $\beta^{-1}Lq^2 b^{-2L}$ vanishes faster than any inverse power of $m$. Here $\mathcal W_L$ is the open matrix of the paper, and the reference measure is product Haar. This extra condition holds in the examples of [Window](Window.md) and [Polynomial](Polynomial.md). Indeed the first and second derivatives of the matrix along a unit tangent have bounded operator norms. Differentiating the log determinant twice and using the paper's inverse bound gives a correction $O(\beta^{-1} L q^2 b^{-2L})$ in the Hessian. For $\beta=q^{96}$ and $\alpha=3/16$ it is $O(L q^{-58})$. This observation controls local curvature. A claim about fluctuating observables requires a further argument.

Set $\xi=1/t$, $A_\xi=H_c+\xi I$ and $V_\xi=4(A_\xi^{-1}-\xi A_\xi^{-2})$. These are defined for sufficiently large sizes on the good event. With $P(p)=I-pp^T/|p|^2$ the normalized partial trace satisfies

```math
 J_A a^{-2}\tau(\Phi_a V_\xi)\ \longrightarrow\
 \int \phi(p)\,\frac{P(p)}{|p|^2}\,\frac{d^4p}{(2\pi)^4}.
```

The same limit holds for the purely polynomial readout $V_t=C_t H_c C_t/4$, using the paper's $C_t$ on each component.

**Proof.** In a commuting sector the two symbols are respectively

$$
 \frac{4K}{(K+\xi)^2}\left(I-\frac{vv^\dagger}{K}\right),\qquad
 \frac{4(1-\lambda^t)^2}{K}\left(I-\frac{vv^\dagger}{K}\right),
$$

extended by zero. Both have norm at most $C\min(t,1/K)$ and first derivatives at most $Ct^2$. For the first this follows by differentiating the inverses. For the second write $V_t=C_t H_c C_t/4$, use $C_t K\le 4$, $`\|C_t\|\le Ct`$ and $`\|\nabla C_t\|\le Ct^2`$. Near zero $v=2ik+O(|k|^2)$ and $K=4|k|^2+O(|k|^4)$. Thus for $k=ap\ne0$, multiplication by $a^2$ gives the claimed symbol since $ta^2\to\infty$. The rescaled bound is $C/|p|^2$ on the fixed test support. The empirical and truncation errors obey the scalar estimate on page 5 of the paper. Under perturbation by the total error $\delta$ in doors and Hessian, $A_\xi^{-1}$ stays bounded by $2t$, so the first response changes by $O(t^2\delta)$. The second changes by at most $O(t^3\delta)$. Both errors vanish even after rescaling.

**The literal inverse on conserved probes.** Use two smooth compact momentum tests $f,g$ satisfying $p^T f=p^T g=0$ and contract the tensor with the component tests $\bar f_i g_j$. The same limit holds for $4A_\xi^{-1}$. Its transverse term is $4/(K+\xi)$ times the projector, with the same domination. Its extra longitudinal term at $k=ap$ contributes at most $Ct a^4|p|^2$ after rescaling because each conserved probe overlaps the unit longitudinal vector by $O(a|p|)$. This tends to zero for the exact exponents in the paper. For the empirical error apply the derivative bound to the entire regulated inverse before decomposing it.

**Why a cutoff matters.** Take two copies of the four-angle grid of side length $\ell$, shifting the second by $e^{-q}$ in the first angle, $q=2\ell^4$. All tested low Fourier sums vanish for $2m<\ell$. Choose for instance $m=\lfloor\ell/3\rfloor$, $L=\ell$. Yet there are $q$ ordered pairs at separation $e^{-q}$ with $K\sim4 e^{-2q}$. The unregulated transverse pseudoinverse consequently has normalized trace at least of order $e^{2q}/q$ even against a smooth nonnegative test equal to one near zero. For this counterexample one may take the exact angular test or a nonnegative squared Fourier truncation of its smooth square root. The Fourier hypotheses alone cannot justify taking the mass to zero first.

## 3. What a conserved probe sees

In the limiting distribution choose a mirror normal as time as in the paper. For conserved sources the longitudinal term in the quadratic form vanishes, including after reflecting one source and reversing its time component. For a smooth source supported strictly at positive times and $\omega=|\mathbf p|>0$, put $`\mathcal J=\int e^{-\omega s}J(s,\mathbf p)\,ds`$. Integrating the divergence equation gives $\omega\mathcal J_0+i\mathbf p\cdot\boldsymbol{\mathcal J}=0$. By the scalar time transform the reflected integrand is

```math
 \frac{|\boldsymbol{\mathcal J}|^2-|\mathcal J_0|^2}{2\omega}
 =\frac{\|(I-\hat{\mathbf p}\hat{\mathbf p}^T)\boldsymbol{\mathcal J}\|^2}{2\omega}.
```

Both spatial transverse directions can be tested by divergence-free spatial currents with vanishing charge density. This gives a positive form of rank two per nonzero spatial momentum and the same $E=\omega$ as in the paper. The calculation applies to the limiting free distribution, which extends to rapidly decreasing test functions. It makes no claim of reflection positivity for the finite random tuple. [VectorWall](VectorWall.md) tests a different, exact question at finite spacing.

The vector and scalar share their denominator for a concrete reason. The same Gram determinant measures the loss of an averaged return and the price of a transverse change to a loop. The spinor takes the first-order Clifford form of that quadratic expression. This relation assumes the choice of five operations, the metric on their tangents, the action and the couplings. It does not determine why nature would use these inputs or whether the free responses interact.
