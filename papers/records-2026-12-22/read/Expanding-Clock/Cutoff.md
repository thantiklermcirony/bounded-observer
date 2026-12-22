[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Cutoff.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which wavelengths can sustain a prescribed expansion?

[Chapter guide](README.md) · [Earlier interval construction](../Quantum-Initial/Interval.md) · [Certified finite tests](../../collection/Expanding-Clock/cutoff.py) · [Bounds](../../collection/Expanding-Clock/cutoff.txt)

**Research argument for review.** In one exactly solvable expanding space, the semiclassical Einstein equation demands a particular kind of information in the quantum field. If only finitely many wavelengths differ from a natural reference, the law fails on every open time interval. There is even a sharp boundary among preparations that change *infinitely* many modes. The changes can shrink almost exponentially, yet a small change in the rate separates possible from impossible. The boundary concerns the **source state**. A limit on what a detector can resolve does not switch off the other modes.

## 1. The result

Use precisely the isotropic scale factor from [Interval §8](../Quantum-Initial/Interval.md), a three-torus of coordinate periods $2\pi$, and one real massless minimally coupled scalar. Optical time $s$ and proper time $t$ satisfy

```math
 ds/dt=\sqrt2/a,\qquad a(s)=\cosh(s/2)+\sqrt2\sinh(s/2),\qquad
 g=-dt^2+a^2\,d\mathbf x^2.
```

Fix $\Lambda=0$ and a finite positive coupling $\kappa$. Use the massless conserved Hadamard point-splitting prescription with fixed subtraction length. Allow fixed curvature-squared renormalizations. Absorb terms proportional to the metric or Einstein tensor in the stated values of $\Lambda,\kappa$. We spell out the local dependence used below.

For nonzero wavevector $k\in\mathbb Z^3$, put $m=|k|^2$ and $y=a\phi_k$. Use as reference the stationary covariance of $y$ for the oscillator in §2. Retain all the reference modes. For a centered homogeneous Gaussian preparation with inversion symmetry let $\Delta_k$ be the change at zero of the symmetrized two-by-two covariance of $(y,y')$ from that reference. A prime means $d/ds$. For $p\ge0$ consider the condition

```math
 \|\Delta_k\|\le C\exp\!\left[-\frac{c|k|}{\log^p(e+|k|)}\right],
 \qquad c,C>0. \tag{1}
```

The constants can depend on the state. Polynomial changes of normalization do not affect the class since $c$ can be decreased.

* **$0\le p\le1$.** No such Hadamard state can satisfy $G=\kappa\langle T\rangle$ for this geometry on any open interval. Finite modifications and exponential decay are included. The argument needs only the stated second moments.
* **$p>1$.** For every sufficiently small positive $\kappa$ there is a pure homogeneous Gaussian Hadamard state obeying (1) that satisfies the equation on a short open interval around zero. Any preassigned finite list of initial modes can be kept fixed as in [Interval §1](../Quantum-Initial/Interval.md). This direction uses the local inverse construction of that paper and the regularity estimate in §3. No common positive duration as $p\downarrow1$ is claimed.

This conclusion concerns one smooth FLRW metric and a free field. It gives no universal physical short-distance cutoff. Section 4 turns the obstruction into finite bounds that allow a nonzero tail and measurement error.

## 2. Why fast decay makes local matching impossible

**Spatial equation.** Write $`\mathcal R T=T-\tfrac12 g\,\mathrm{tr}_g T`$. Fix a spatial index $i$, without summation. The target for $`W(s)=\kappa a^2(\mathcal R\langle T\rangle)_{ii}`$ is

```math
 g_*(s)=a^2\mathrm{Ric}_{ii}=2aa''+2(a')^2=a^2+\tfrac12 .
```

Here $a''=a/4$ and $(a')^2-a^2/4=1/4$. In conformal time $s/\sqrt2$, the rescaled field satisfies the flat wave equation with mass squared $-1/2$. Thus $y''+(m/2-1/4)y=0$. For $m\ge1$ choose the positive-frequency Gaussian in conformal time, with frequency $\sqrt{m-1/2}$. Give the spatial zero mode any pure Gaussian initial data. Its spatial gradient vanishes.

This reference is Hadamard. One quick justification uses the [wavefront characterization in Khavkine and Moretti, Theorem 9](https://arxiv.org/pdf/1412.5945#page=48). In the two-point function the nonzero modes have phases $`k\cdot(x-x')-\sqrt{m-1/2}\,(\eta-\eta')`$, with $\eta=s/\sqrt2$, and polynomially bounded coefficients. After localization, the Fourier transform is rapidly decreasing away from the limiting directions of these phase covectors. Indeed away from that closed cone each high-frequency translate of the smooth cutoff transform decays faster than any power of the sum of the tested frequency and $|k|$. The possible singularities have future frequency in the first variable and past in the second. Multiplying by the smooth factors $1/a$ preserves that restriction. Subtract any existing Hadamard two-point function for this field as in [Fields §8](../Quantum-Initial/Fields.md). The difference is symmetric because the canonical commutators agree, and has the same frequency orientation restriction. Symmetry forces its wavefront set to be empty.

**Form of the signal.** State differences of the trace-reversed spatial stress are differences of $\langle(\partial_i\phi)^2\rangle$. After multiplying by $a^2$, each nonzero mode therefore contributes only a constant and harmonics of frequency $\nu_m=\sqrt{2m-1}$. Homogeneity removes cross terms between different wavevectors apart from opposite partners. Consequently, with $u=a'/a$,
$$
 W(s)=P(u)+Q(u)\log a+\sum_{m\ge1}\left[A_m\cos(\nu_m s)+B_m\sin(\nu_m s)\right]. \tag{2}
$$
The constant has been included in $P$. The polynomials $P,Q$ have degree at most four. A shell absent from the lattice has zero amplitudes. The multiplicity per shell and all gradient and oscillator factors grow at most polynomially in $\sqrt m$.

**Subtraction in (2).** Here is a derivation so the unknown reference stress is not silently discarded. Use the local subtraction $U/\sigma+V\log(\sigma/\ell^2)$ up to its conventional factor, with the local correction for conservation as in [Hack and Moretti §§3.1–3.2](https://arxiv.org/pdf/1202.5107#page=7). For this coupling, trace reversal at coincidence leaves the mixed spatial derivative of the smooth difference, plus the state-independent local term proportional to the Hadamard coefficient $[v_1]$ and the allowed geometric terms. A field-equation term acts only on the subtraction because the two-point function solves the field equation. At equal times, after multiplying by $a^2$, the reference's mixed spatial derivative before subtraction is independent of $s$ at every nonzero small spatial separation. The zero mode drops out.

Freeze an event $s_0$ and divide the metric by $a(s_0)^2$. Its normalized scale factor near that event is
$$
 \frac{a(s_0+v)}{a(s_0)}=\cosh(v/2)+2u(s_0)\sinh(v/2).
$$
The metric at the event is fixed. Under the constant rescaling back to the physical metric, $\sigma$ gains $a(s_0)^2$, $U$ is unchanged and the massless logarithmic coefficient $V$ gains $a(s_0)^{-2}$ to the needed orders. The factor $a^2$ in $W$ cancels the overall scaling, leaving at most one extra factor of $\log a$ from the logarithm. The local conservation and curvature-squared terms also have this canceled overall scaling.

For detail on polynomial degree, let a spatial endpoint separation be $d$. In normalized coordinates the finite $d^2$ and $d^2\log|d|$ terms of the parametrix before the two spatial derivatives require $\sigma$ through order six, $U$ through four, $v_0$ through two and $v_1$ at coincidence. Count a metric derivative of order $j$ with weight $j$. At order $j$ in separation the respective coefficient weights are $j-2,j,j+2,j+4$. This follows by replacing the normalized metric components $g(x)$ in centered coordinates with $g(\lambda x)$, under which $\sigma$ transforms as $\lambda^{-2}\sigma(\lambda x,\lambda y)$, $U$ with weight zero, and the massless $v_0,v_1$ with weights two and four, by the transport recursions. These Taylor coefficients are polynomials in the metric derivatives with only the fixed inverse metric at the base point needed. The geodesic and transport recursions successively use products, derivatives and division by numerical constants. In the reciprocal and logarithm expansions the leading coefficient of $\sigma/d^2$ is also fixed. Hence the finite part has weight at most four. Translation invariance lets one take the two spatial derivatives on the separation alone. Each metric derivative of order $j$ is a polynomial in $u(s_0)$ of degree at most $j$ by the normalized scale factor above. The local dimension-four tensors satisfy the same bound. This proves (2) for the specified prescription. Allowing all ten coefficients of $P,Q$ to float in the numerical test enlarges the allowed class.

**Uniqueness argument.** Put $M_0=1$, $\mu_j=j\log^p(e+j)$, $M_j=\prod_{r=1}^j\mu_r$. Under (1) the derivatives of the oscillatory sum are bounded by $C_1 A^j M_j$. To see this, reserve half the exponential for summation, including polynomial factors. For $j\ge1$ put $x=|k|$, $b=x/(j\log^p(e+j))$. Since $\log(e+x)\le(1+p+\log^+ b)\log(e+j)$, the remaining factor $x^j\exp[-cx/(2\log^p(e+x))]$ is at most $(C_2 j\log^p(e+j))^j$ by maximizing $b\exp[-cb/(2(1+p+\log^+b)^p)]$. Concavity gives $\log(e+r)/\log(e+j)\ge r/j$ for $r\le j$, so $(j\log^p(e+j))^j\le e^{(1+p)j} M_j$.

The analytic geometric terms obey the same derivative bounds on compact intervals with $a>0$. For $p\le1$, $\sum 1/\mu_j$ diverges. By the [Denjoy–Carleman theorem](https://arxiv.org/pdf/1509.05565#page=4) this class is quasianalytic, meaning its derivatives at one point determine the function on a connected interval. Thus $`W=g_*`$ on any open subinterval would imply equality at every positive $s$ by continuation of the explicit formulas. No assumption of a physical evolution continuing for all time is needed. But $W=O(1+s)$ since $u$ stays bounded, $\log a=O(1+s)$ and the trigonometric sum converges absolutely, whereas $`g_*`$ grows as $e^s$. This contradiction proves the first claim.

## 3. Why a slightly slower decay suffices

For $p>1$ the series $\sum 1/\mu_j$ converges. Use the same six rays and the single control per ray of [Interval §§2–6](../Quantum-Initial/Interval.md), starting with the reference above and any finitely many protected replacements. In that paper's notation the target $X_n/\rho^2$ on each ray is analytic by (2) for the reference with finitely many modifications. The finite control is analytic in $s$ at each fixed choice of its parameters. These assertions use $1/\rho^2=a^2$.

Choose both the moment-canceling bump and the time cutoff in the interval proof with derivative bounds $C B^j M_j$. Such cutoffs can be made by convolving an interval indicator with probability boxes of successive widths $b/\mu_j$ for sufficiently small $b>0$. Their total width is finite and can be smaller than the required transition. The infinite convolution exists as the law of the absolutely convergent sum of bounded independent displacements. Differentiating the first $j$ boxes gives total variation at most $(2/b)^j M_j$, and an additional box ensures continuity. Rescaling to the final small interval changes only $B$. Products have the same type of bound because $\binom nj M_j M_{n-j}\le M_n$.

For clarity we check that the nonlinear correction in the earlier proof preserves these bounds. Use one ray. Let $v$ be the smooth periodic fixed point found there, $Z=Pv$ its corrected extension and $z_L$ the sine and cosine coefficients of $Z$. The correction is a finite combination of the chosen bump times fixed harmonics, so

```math
 \|Z^{(j)}\|_2\le\|v^{(j)}\|_2+C B^j M_j .
```

Use a whole period for norms of periodic functions and the fixed patch $I$ for local expressions. The normalized high spatial response is $v+R(v)$ on $I$. For $j\ge2$ we have the uniform estimate

```math
 \|R(v)^{(j)}\|_{L^2(I)}
 \le C\left(\|Z^{(j-1)}\|_2+j\|Z^{(j-2)}\|_2\right). \tag{3}
```

Indeed the oscillator row is $(\cos(\omega_Ls),L\sin(\omega_Ls)/\omega_L)$ with $\omega_L=\sqrt{L^2-1/4}$. In the covariance change $D(z_L)+\lambda_L I$ of Interval §3 one has $|\lambda_L|\le C|z_L|/L$. Squaring the row against that matrix gives a constant and harmonics of frequency $2\omega_L$ with coefficient vector $z_L+O(|z_L|/L^2)$, since $L/\omega_L=1+O(L^{-2})$. The constant disappears on differentiation. Synthesis from square-summable coefficients into $L^2(I)$ is bounded for each of the families
$$
 e^{2iLs},\qquad e^{2i\omega_Ls},\qquad
 L(e^{2i\omega_Ls}-e^{2iLs})
$$
and their conjugates. For the first use orthogonality on a period. The second differs termwise by $O(1/L)$. For the third subtract $`2iL(\omega_L-L)s\,e^{2iLs}`$ to leave another $O(1/L)$ remainder, summable against the coefficients by Cauchy–Schwarz. Finally $|(2\omega_L)^j-(2L)^j|\le Cj(2L)^{j-2}$. Combining the coefficient, phase and derivative-factor errors proves (3) with $C$ independent of $j$.

Write the fixed point as $v=-\chi(F_0+R(v))$ on $I$ and zero outside, where $F_0$ is analytic once the initial control has been fixed. For derivatives of order $j\ge2$, (3) bounds $F_0+R(v)$ by

```math
 C B^j M_j+C\left(\|v^{(j-1)}\|_2+j\|v^{(j-2)}\|_2\right).
```

Enlarge the first constant for orders zero and one and omit the second term at those orders. Induct on $n$ to bound $`\|v^{(n)}\|_2`$ by $H A^n M_n$. For $j\le n$, the second term above costs at most $C H A^j M_j(A^{-1}+A^{-2})$ from the induction hypothesis, since $\mu_j\ge j$. After Leibniz multiplication by $\chi$ and division by $A^n M_n$, the sum is bounded by
$$
 C'(n+1)(B/A)^n+
 C'H(A^{-1}+A^{-2})\sum_{r=0}^n(B/A)^r.
$$
Choose $A>2B$ large enough to make the second part at most $H/2$, then $H$ large for the first. This proves the induction and the corresponding estimate for $Z$.

Fourier extraction now gives $|z_L|\le C A^j M_j/(2L)^j$. Choose $j$ the integer part of $b_0 L/\log^p(e+L)$ with $b_0>0$ sufficiently small. Since $M_j\le(j\log^p(e+j))^j$, the bound is at most $C2^{-j}$. Undoing the scaled covariance coordinates costs at most powers of $L$. The result is (1), with all other modes unchanged except the finite controls and protected list. The earlier construction supplies positivity, purity, the normal equation and an interval of positive duration. The threshold is exact for this family of decay classes. It asserts neither a uniform decay constant nor a finite preparation protocol.

**Finite approximation.** Fix one such state and a closed subinterval of the proven collar containing zero. Restore the reference at $|k|>K$ for large $K$. On this subinterval the omitted stress contributions are bounded by
$
 C'\exp[-c' K/\log^p(e+K)]\qquad (0<c'<c).
$
Indeed the mode propagators and their first derivatives cost at most polynomial factors, and the lattice multiplicities do too. Extract the displayed bound using eventual monotonicity and sum the tail with the remaining exponent $c-c'$. Supply the omitted initial spatial and normal changes on each of the six rays by shifting its finite control parameters $A,B$ as in [Interval §2](../Quantum-Initial/Interval.md). The initial fit remains exact. The strict radicand margin makes the control response Lipschitz in those shifts, so the bound persists with a new constant throughout the subinterval. Thus for any fixed $p>1$, a cutoff of order $\log(1/\epsilon)[\log\log(1/\epsilon)]^p$ suffices asymptotically for residual $\epsilon$ on that subinterval. Only $O(K)$ pairs change, since the construction uses six rays and finitely many earlier replacements. This controls equation error on a fixed geometry. It gives no stability theorem for nearby self-consistent geometries.

## 4. How much error must a finite record expose?

Assume the oscillatory terms of (2) stop at $m=M$. This allows infinitely many stationary occupations. The tested discrepancy is the magnitude of the trace-reversed spatial equation error divided by $`\mathrm{Ric}_{ii}`$, equivalently $`|1-W/g_*|`$. At $d=11+2M$ equally spaced samples including both endpoints of $[0,S]$, at least one sample has discrepancy at least the corresponding entry below.

| Maximum $\lvert k\rvert^2$ | Samples | $S=0.06$ | $S=4$ | $S=8$ | $S=12$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 11 | $`4.708\,10^{-21}`$ | $`4.817\,10^{-4}`$ | $0.03536$ | $0.1723$ |
| 1 | 13 | $`1.401\,10^{-26}`$ | $`6.613\,10^{-6}`$ | $0.003027$ | $0.04435$ |
| 2 | 15 | $`7.901\,10^{-32}`$ | $`1.192\,10^{-7}`$ | $0.0003231$ | $0.01546$ |
| 4 | 19 | $`6.926\,10^{-42}`$ | $`4.666\,10^{-11}`$ | $`3.451\,10^{-6}`$ | $0.001840$ |
| 9 | 29 | $`3.142\,10^{-67}`$ | $`2.261\,10^{-19}`$ | $`1.257\,10^{-11}`$ | $`1.428\,10^{-6}`$ |
| 16 | 43 | $`2.895\,10^{-103}`$ | $`1.931\,10^{-31}`$ | $`4.475\,10^{-20}`$ | $`1.822\,10^{-12}`$ |

The forward duration in proper units is $\sqrt2\sinh(S/2)+2(\cosh(S/2)-1)$. These longer windows test proposed histories. The existence argument guarantees only a local interval, with no claim it reaches any tabulated duration.

If omitted oscillations contribute at most $\tau$ in relative units, subtract $\tau$ from the bound. One sufficient choice is $\tau=\tfrac23\sum_{m>M}\sqrt{A_m^2+B_m^2}$ since $`g_*\ge3/2`$. Thus exact evolution through $S=12$ requires a combined oscillatory amplitude of at least $0.00276$ beyond $|k|^2=4$. For a readout of the signed relative residual with maximum absolute error $\epsilon$, the largest observed magnitude must reach at least $0.001840-\tau-\epsilon$ under that cap and tail assumption. Separating it from an exactly zero residual recorded with the same precision requires $\tau+2\epsilon<0.001840$. This is a conditional precision budget. It assumes access to calibrated ensemble stress and geometry at the prescribed times. There is no claim of such an apparatus or of a measurement in nature.

**Certificate.** Form a square matrix $D$ with one row per time, containing $1,u,\ldots,u^4$ and those five entries times $\log a$, then all cosines and sines through $M$. Divide all these columns by $`g_*`$ pointwise and append a last column of ones. All coefficient choices are allowed, even values violating covariance positivity and missing lattice shells. If $w$ is the last row of $D^{-1}$ and $r$ the sampled signed residual, then $wr=1$. Thus $`\|r\|_\infty\ge1/\|w\|_1`$. In the enlarged linear problem equality is attained by choosing the signs of $r$ to match $w$ and solving for the coefficients. Positivity and prescribed subtractions can only increase the error.

[The calculation](../../collection/Expanding-Clock/cutoff.py) uses outward integer intervals of unit $10^{-205}$. Exponential and trigonometric series are computed through degree 419 for arguments at most 12, with the next absolute Taylor bound enlarged by $3^{12}$. Trigonometric addition propagates the first angle across the grid. Four square roots reduce the logarithm to $`32\mathrm{atanh}\,z`$ with $|z|\le1/2$. After 360 terms the omitted magnitude is at most $64/2^{721}$. A decimal inverse is only a candidate $B$. Integer interval products certify $`e_*=\|I-BD\|_\infty<10^{-20}`$ using the maximum absolute row-sum norm. The bound used for $`\|w\|_1`$ is the last absolute row sum of $B$ plus $`\|B\|_\infty e_* /(1-e_*)`$ by the geometric series. [The output](../../collection/Expanding-Clock/cutoff.txt) rounds the reciprocal downward. These finite checks establish the matrix inequalities. The physical reduction and both infinite-dimensional arguments above are written proofs for independent review.

