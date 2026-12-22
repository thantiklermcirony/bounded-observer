[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Noise.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much of the clock noise comes from the initial geometry?

[Guide](README.md) · [Reduced Hamiltonian](Reduction.md) · [Classical response](Response.md) · [Quantum limit](Quantization.md) · [Visibility](Visibility.md)

In material time the active clock's initial velocity depends on the geometry through the solved constraints. Independent Gaussian initial data with the widths below give a smeared clock variance of order **$\eta/H^2$**. The leading term comes from the spatial curvature variation. Preparing a particular correlation between the momenta and the geometry changes the variance to **order $\eta$**. The distinction matters when the signal being resolved is of order $x^2H^3$.

These are calculations of the incoming linear fluctuation at the homogeneous solution. All state constructions below are at finite spatial cutoff. The sums that survive removal of the cutoff concern smooth smears.

## 1. The initial clock velocity

Use the [material gauge](Reduction.md) $`S=\sqrt2\,s,\ \mathbf R=y`$ on a cube of period 48, with $8\pi G=H^2$ and $s$ the time parameter. The clock difference is $Y=T-s$. The background has $T=s$, $P_T=1$, $P_S=\sqrt2$, and initial spatial metric and gravitational momentum $\gamma=I$, $\pi=-I/H$. Write a dot for the $s$ derivative.

Divide the initial canonical perturbations by $\sqrt\eta$ and denote the resulting variables by $q_T,p_T,q,p$ for $T,P_T,\gamma,\pi$. Thus the normalized pairs have commutator $i$ per real orthonormal component. Write $y_1$ for the linear perturbation of $Y$ in these same units. At the initial surface,

```math
 y_1=q_T,\qquad
 \dot y_1=\tfrac32p_T+H\mathrm{tr}\,p-\tfrac12\mathrm{tr}\,q
             -\frac{\delta\mathcal R[q]}{4H^2},\qquad
 \delta\mathcal R[q]=\partial_i\partial_j q_{ij}-\Delta\mathrm{tr}\,q .
 \tag{1}
```

One check uses $\dot T=\sqrt2 P_T/P_S$ up to a shift term whose first variation vanishes here. In the scalar constraint multiplied by $\sqrt{\det\gamma}$, the kinetic expression $`2H^2(\mathrm{tr}[(\pi\gamma)^2]-(\mathrm{tr}\,\pi\gamma)^2/2)`$ varies by $`2H\mathrm{tr}\,p-2\mathrm{tr}\,q`$. The rod gradient energy contributes $`+\mathrm{tr}\,q`$. The curvature term contributes $-\delta\mathcal R/(2H^2)$ and the clock momenta contribute $`p_T+\sqrt2\,\delta P_S`$ in normalized units. The rod momentum term has zero first variation. Eliminating $\delta P_S$ gives (1).

Use real orthonormal Fourier functions $e_j$ with $`|n|_\infty\le N`$, one constant and the sine and cosine for each nonzero pair $\pm n$. Write $\xi=2\pi n/48$, $\kappa=|\xi|$ and $\omega=\sqrt{1+\kappa^2}$ for the mode under discussion. Use a Frobenius-orthonormal basis for the six symmetric tensor components, with contraction $a:q=\mathrm{tr}(a^\top q)$. In this basis the off-diagonal unit tensors have entries $1/\sqrt2$ in the two symmetric positions. In a single mode set
$$
 K=\kappa^2 I-\xi\xi^\top,\qquad
 a=-\tfrac12 I-\frac{K}{4H^2},\qquad b=H I,\qquad
 L=a:q+b:p .
$$
Then $\dot y_1(0)=3p_T/2+L$. In particular $K:K=2\kappa^4$ and $`\mathrm{tr}\,K=2\kappa^2`$. The homogeneous mode has $K=0$.

## 2. Propagate the noise and smear it

At zero signal the difference $T-S/\sqrt2$ vanishes identically. The variation of the wave operator on that background difference is zero, and the switch force begins at quadratic order in the signal and probes. Thus the linear difference is a free wave on the common background. In each retained mode its two propagating coefficients $C_j(s),D_j(s)$ solve
$$
 \ddot u + A(s)^4\kappa^2u=0,\qquad
 (C_j,\dot C_j)(0)=(1,0),\quad (D_j,\dot D_j)(0)=(0,1).
$$
Here $A(0)=1$ and $\partial_s\log A=H\sqrt{(1+A^4)/2}$. The translation-invariant block commutes with projection, so these equations hold without a spatial approximation error in each retained mode.

Fix nonnegative smooth weights $h(y)$ supported at radius at most $0.1$ and $k(s)$ symmetric about seven and supported in $`6.9<s<7.1`$, each of integral one. Use label volume. Define

```math
 h_j=\int h e_j\,d^3y,\qquad
 c_j=\int k C_j\,ds,\qquad d_j=\int k D_j\,ds .
```

The normalized incoming contribution to the smeared clock observable is
$$
 L_{N,H}=\sum_j h_j\left[c_j q_{T,j}+d_j\left(\tfrac32 p_{T,j}+L_j\right)\right].
 \tag{2}
$$
Its variance $V_{N,H}$ uses symmetrized covariances. The clock contribution in physical field units is $`\sqrt\eta\,L_{N,H}`$. In particular, it is the **integrated coefficients** $c_j,d_j$ that must be squared. The readings at different times share the same initial data.

## 3. Independent preparations give a nonzero inverse-square coefficient

Give all modes independent centred pure Gaussian factors. In each mode use the variances

| Pair | Position | Momentum |
|---|---:|---:|
| Active clock | $1/(2\omega)$ | $\omega/2$ |
| Each metric component | $H^2/(2\omega)$ | $\omega/(2H^2)$ |

All symmetrized cross covariances vanish. This is a choice of widths, with no assertion about a ground state of the reduced generator. Since
$$
 a:a=\tfrac34+\frac{\kappa^2}{2H^2}+\frac{\kappa^4}{8H^4},
 \qquad b:b=3H^2 ,
$$
we have $`\mathrm{Var}\, L=H^2(a:a)/(2\omega)+\omega(b:b)/(2H^2)`$. Substitution in (2) gives
$$
 \boxed{\displaystyle
 V_{N,H}=\sum_{j\ \mathrm{retained}}h_j^2
 \left[\frac{c_j^2}{2\omega_j}
 +d_j^2\left(\frac{21\omega_j}{8}+\frac{3H^2}{8\omega_j}
 +\frac{\kappa_j^2}{4\omega_j}+\frac{\kappa_j^4}{16H^2\omega_j}\right)\right].}
 \tag{3}
$$
The coefficient $21/8$ contains $9/8$ from the active clock momentum and $3/2$ from the trace of the gravitational momentum.

For fixed small $H>0$ the sums converge to $V_H$. More precisely,

```math
 V_H=\frac{\mathcal C}{H^2}+O(H^{-1}),\qquad
 \boxed{\displaystyle
 \mathcal C=\sum_{\kappa_j>0}
 \frac{h_j^2\kappa_j^2}{16\omega_j}
 \left(\int k(s)\sin(\kappa_j s)\,ds\right)^2>0 .}
 \tag{4}
```

The same expansion holds at fixed cutoff with its partial sum, which is positive for $N\ge1$. For example the three fundamental cosine modes alone give, with $u=\pi/24$,

```math
 \mathcal C\ \ge\
 \frac{6}{48^3}\frac{u^2}{16\sqrt{1+u^2}}
 \cos^2(0.1u)\,\sin^2(6.9u).
```

This uses only the supports and positive normalization of the weights. The cosine is positive throughout the spatial support and the sine is increasing and positive throughout the pulse for this frequency.

To justify the limit, for $\kappa>0$ the mode energy $\dot u^2+A^4\kappa^2u^2$ grows at rate at most $4\dot A/A$ times itself. Hence $|C_j|\le1$, $|D_j|\le1/\kappa$ on the slab. At zero frequency the solutions are $1,s$. Since $\sup|A^4-1|=O(H)$, the flat Duhamel formula bounds $D_j-\sin(\kappa s)/\kappa$ by $O(H)$ uniformly in positive frequency. In fact the integral of the perturbation is bounded by $`\int_0^s\kappa|A^4-1|\,|D_j|\,ds'`$. The rapid decay of the smooth $h_j$ now gives (4), with the error bound uniform in partial sums. This also proves that the zero mode by itself would miss the leading noise.

## 4. Preparing the velocity directly

One might set the incoming metric force $L$ to cancel against part of $p_T$. Quantum mechanically, shifting only $p_T$ by a metric observable would spoil its commutation with the metric variables. A simultaneous shear fixes this. For each mode put $\alpha=2/3$ and define
$$
 q_T'=q_T,\qquad p_T'=p_T+\alpha L,\qquad
 q'=q-\alpha b q_T,\qquad p'=p+\alpha a q_T .
 \tag{5}
$$
This is canonical. The shift in $q'$ cancels its new bracket with $p_T'$ and the shift in $p'$ does the same. The other canonical brackets are unchanged and $a:q'+b:p'=L$. Equivalently (5) is the unit-time canonical transformation generated by $-\alpha q_T L$. At finite cutoff it is a linear symplectic transformation and has a unitary implementation. Prepare the independent widths of section 3 in the **primed** variables. The reduced variables in the original chart are now correlated.

Equation (1) becomes $\dot y_1(0)=3p_T'/2$. Thus

```math
 \boxed{\displaystyle
 V^{\rm corr}_{N,H}=
 \sum_{j\ \mathrm{retained}}h_j^2
 \left(\frac{c_j^2}{2\omega_j}+\frac{9\omega_j d_j^2}{8}\right).}
 \tag{6}
```

The infinite sum is bounded as $H\downarrow0$ by the same energy estimate. Its limit uses $C_j=\cos(\kappa_j s)$ and $D_j=\sin(\kappa_j s)/\kappa_j$ with the continuous zero-frequency value. It is strictly positive, already from the constant mode $h_0=48^{-3/2}$. The shear removes the dependence of this particular initial velocity on the primed metric variables. It does not eliminate quantum clock fluctuations.

### Where the cost appears

Let $V_L$ be the original $`\mathrm{Var}\, L`$ from section 3. In the correlated state the original $p_T$ variance increases by $\alpha^2 V_L$. The original metric position and momentum covariance matrices increase respectively by $\alpha^2 b\otimes b/(2\omega)$ and $\alpha^2 a\otimes a/(2\omega)$. The anticorrelation of $p_T$ with $L$ is essential.

For an explicit comparison define a reference oscillator occupation by the seven unprimed widths in a mode,
$$
 N_{\rm ref}=\tfrac12\left(
 \omega q_T^2+p_T^2/\omega+
 \omega|q|^2/H^2+H^2|p|^2/\omega-7\right).
$$
Its expectation in the primed product is $\alpha^2 V_L/\omega$. At fixed nonzero frequency this grows as $H^{-2}$. At fixed $H$ and large $\kappa$ it grows as $\alpha^2\kappa^2/(16H^2)$. Thus even this reference occupation, summed over modes, diverges as the spatial cutoff is removed. It measures preparation relative to the chosen oscillator basis. Computing a physical ADM energy would require a separate argument. Existence of the smeared variance limit gives no uniform preparation budget or unitary implementation of an infinite product.

## 5. Can separate metric squeezing do the same job?

Keep the active clock independent with its original widths. If the metric position and momentum blocks have zero symmetrized cross covariance, let $U=a:q$ and $W=b:p$. Since $[U,W]=i(a:b)$,

```math
 \mathrm{Var}\,L=\mathrm{Var}\,U+\mathrm{Var}\,W
 \ge |a:b|=\frac{3H}{2}+\frac{\kappa^2}{2H}.
```

This minimum is attainable mode by mode. Use a tensor basis with one axis along the wave vector, so both $a$ and $b$ are diagonal. On each of the three diagonal pairs take position variance $H/(2|a_{ii}|)$ and reciprocal momentum variance $|a_{ii}|/(2H)$. The off-diagonal pairs are absent from $L$. With independent modes the optimized metric contribution to the smeared variance then grows as $H^{-1}$, since the fundamental cosines still contribute. Width changes alone within this class improve the power of $H$ without reaching (6).

If metric position–momentum correlations are allowed, clock–metric entanglement is **optional** for a bounded variance. For instance use $p'=p+Cq$ with $C=C^\top$ acting on the six tensor components and $Cb=a$. One choice is
$$
 C=\frac{a\otimes b+b\otimes a}{b:b}
    -\frac{(a:b)b\otimes b}{(b:b)^2}.
$$
The transformation is canonical, and $L=b:p'$. Independent widths for $q,p'$ give $`\mathrm{Var}\, L=3\omega/2`$. This version retains the corresponding term in (3) but removes the divergent curvature contribution. It too trades variance in the observed combination for large fluctuations elsewhere.

## 6. Implication for visibility

Use the signed scale $`D=x^2d_*`$ of [Pointer](Pointer.md), with $`d_*=H^3d_m(7)/(8\pi)`$ and $d_m(7)\ne0$ by [Response](Response.md). The incoming linear clock variance in these units is $`\eta V_H/(x^4d_*^2)`$. It is of order $\eta/(x^4H^8)$ for (3) and $\eta/(x^4H^6)$ for (6). For $\eta=\rho^2D^2$, the centred Gaussian characteristic function gives
$$
 \left\langle e^{2i(\sqrt\eta/D)L_{N,H}}\right\rangle
 =\exp(-2\rho^2 V_{N,H}).
$$
For the independent preparation, after sending $N$ to infinity this factor vanishes as $H\downarrow0$ at fixed $\rho>0$. Taking $\rho=\rho_0 H$ instead gives $\exp(-2\rho_0^2\mathcal C)$ in that limit. The correlated preparation (6) retains a nonzero factor at fixed $\rho$. See [Visibility](Visibility.md) for the measurement consequences.

The two powers use the order of limits of [Quantization](Quantization.md). At each fixed $H,N$ all the widths are finite and physical displacements shrink with $\sqrt\eta$. No estimate here permits reversing the limits while leaving the high-frequency momenta uncontrolled. The results compare specified preparations and supply no state-independent lower bound for a single chosen smear.
