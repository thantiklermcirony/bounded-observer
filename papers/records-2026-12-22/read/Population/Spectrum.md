[All studies](../../ORDER.md) · [Original source](../../collection/Population/Spectrum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the density spectrum reveal the spectrum of the markers?

[Chapter guide](README.md) · [Linear separation](../Structure/Split.md) · [Second-order source](../Structure/Twice.md) · [Forced evolution](../Structure/Forced.md) · [Exact checks](../../collection/Population/spectrum.py) · [Output](../../collection/Population/spectrum.txt)

**Yes, for the specified preparation and ideal ensemble data.** A standing wave of the spatial markers leaves no linear phase contrast. At second order pairs of waves create other spatial degrees. On the chosen closed background, at $1+z=1060$, the complete ensemble spectrum of that quadratic contrast determines every initial marker variance in the band studied here. If the highest input degree is $M$, just the output degrees $M+2$ through $2M$ suffice once $M$ is known.

Two facts make the inversion possible. Each pair contributes a nonnegative term to the output variance, and its response cannot vanish at the chosen epoch on any allowed nonconstant degree. The latter needs a time evolution bound even for pairs of **different** frequencies. The proof is in §§4–5. A consequence is that the output has a spatial dipole exactly when two adjacent input degrees are populated.

The assumptions include a finite isotropic Gaussian spectrum and a particular choice of initial velocities, phase and expansion. An ensemble covariance is more information than one observed realization supplies. These spatial degrees describe a three-sphere. Their relation to a measured angular sky, the accuracy of any inverse reconstruction and the physical preparation of the waves are separate questions.

## 1. What is random?

Use the unit round three-sphere with probability measure $`d\mu=d\mathrm{vol}_\gamma/(2\pi^2)`$. Let $\Pi_n$ be the orthogonal projection onto the scalar eigenspace of $-\Delta_\gamma$ of eigenvalue $\ell_n=n(n+2)$. Write $d_n=(n+1)^2$ and let $\xi$ be the geodesic angle between two points. Define

$$
 Z_n(\xi)=\frac{\sin((n+1)\xi)}{(n+1)\sin\xi}
$$

by continuity at the ends. For any real orthonormal basis the addition rule is

$$
 \sum_{s=1}^{d_n}Y_{ns}(x)Y_{ns}(x')=d_n Z_n(\xi).
$$

Indeed the left side is invariant under simultaneous rotations. Its value on the diagonal is constant and integrates to the dimension $d_n=\sum_{i=0}^n(2i+1)$. The smooth radial solution of $`Z''+2\cot\xi\,Z'+\ell_n Z=0`$ with $Z(0)=1$ follows by multiplying by $\sin\xi$. For the eigenspaces see [Lindblom, Taylor and Zhang, §2](https://arxiv.org/pdf/1709.08020).

Take $c_m=2$ and the parameters of [Repair](../Return-Field/Repair.md). Use $Y=10600$, $y=a_0/a=1+z$, $N=\log(Y/y)$ and

$$
 b_n=k_{n,0}=\sqrt{10^{-7}\ell_n},\qquad k_n=b_n y,\qquad
 2\le n\le47433 \quad (b_n\le15).
$$

Let $J_n$ be the degree-$`n`$ contribution to the **first variation of the initial log marker volume density** on the preparation slice. The independent real Gaussian coefficients have mean zero and variance $p_n/d_n$. Equivalently,

$$
 \mathbb E[J_n(x)J_m(x')]=\delta_{nm}p_n Z_n(\xi),\qquad
 p_n=\mathbb E[J_n(x)^2].
$$

The point variance of the full input is $\sum p_n$. It need not equal one. The data have no independent phase disturbance. Make the standing-wave preparation of [Forced §1](../Structure/Forced.md) with the sum of the first variations. The same implicit function argument applies because the linear constraints are additive. It works separately for every finite draw in a sufficiently small neighborhood of zero perturbation parameter. Gaussian draws are unbounded. We take moments of the **Taylor coefficients** of the solutions. No uniform interval in amplitude for all draws is assumed.

Let $r_n(t)$ solve $\ddot r_n+3H\dot r_n+k_n^2r_n=0$, with $r_n=1,\dot r_n=0$ at $N=0$. A dot denotes cosmic time. The longitudinal displacement potential in [Split §3](../Structure/Split.md) before changing coordinates is $-r_n J_n/(\ell_n-3)$, since the initial log-volume change is $-(\ell_n-3)$ times that potential. Put $z_n=\dot r_n/k_n$. We study $D$, the coefficient of the squared perturbation parameter in the [calibrated phase contrast](../Structure/Forced.md), after **subtracting its spatial mean in each realization**. At a common dimensionless amplitude $\lambda$ the variance of the quadratic term is $\lambda^4$ times the variance of $D$.

## 2. From a pair to one output degree

For $n,m$ define the allowed degrees and weights

```math
 \mathcal J_{nm}=\{|n-m|,|n-m|+2,\ldots,n+m\},\qquad
 w_{nmj}=\frac{j+1}{(n+1)(m+1)}\quad(j\in\mathcal J_{nm}),
```

with zero weight elsewhere. Summing sines in arithmetic progression gives

$$
 Z_n Z_m=\sum_{j\in\mathcal J_{nm}}w_{nmj}Z_j,\qquad \sum_j w_{nmj}=1.
$$

This also proves the product selection rule for arbitrary harmonics. Multiply the two addition rules and project both arguments onto degree $j$. Integrating on the diagonal gives a sum of squared norms of projected basis products equal to $d_n d_m w_{nmj}$. Hence every forbidden projection vanishes.

For an ordered pair put $g=(\ell_n+\ell_m-\ell_j)/2$. The projected spatial multipliers for the gradient and trace-free Hessian contractions of $J_n,J_m$ are respectively

$$
 g,\qquad g(g-2)-\ell_n \ell_m/3
$$

times $\Pi_j(J_nJ_m)$. The gradient identity follows by differentiating the product. For the Hessian, take the Laplacian of the gradient contraction, commute the two derivatives using $`\mathrm{Ric}_\gamma=2\gamma`$, and subtract the trace product. This polarizes [Twice §2](../Structure/Twice.md).

In these input units the two first variations that enter $Q_2$ are the shear and the normal marker velocity. For each degree they are

```math
 \frac{3\dot r_n}{\ell_n(\ell_n-3)}(D^2J_n)_{\rm TF},\qquad
 -\frac{\dot r_n}{\ell_n}D J_n .
```

Here $D J_n$ denotes a sphere derivative. Squaring the sums with relative factor two for the velocity yields

$$
 \Pi_j Q_2=a^{-2}\sum_{n,m} B_{nmj}z_nz_m\Pi_j(J_nJ_m),\qquad
 B_{nmj}=\frac{2g+9[g(g-2)-\ell_n\ell_m/3]/[(\ell_n-3)(\ell_m-3)]}{\sqrt{\ell_n\ell_m}}. \tag{1}
$$

All sums use **ordered** pairs. For $j\ge1$ define $\mathcal P_j[F]$ as the first component $P$ of [Forced (2)](../Structure/Forced.md) with zero initial data, prescribed drive $S=F$, and output wavenumber $k_j$. More explicitly, if $U_j(N,s)$ propagates the homogeneous two-component equation [Scalar (3)](../Structure/Scalar.md) at zero marker displacement, then

```math
 \mathcal P_j[F]\,(N)=
 \int_0^N (U_j(N,s))_{12}(1+3g_{\rm ph}(s)\eta(s))F(s)\,ds .
```

Here $`g_{\rm ph}=v\,m_{\rm ph}\sin\alpha/(v^2+m_{\rm ph}^2\sin^2\alpha)`$ and $\eta=H/(m_{\rm ph}\cos\alpha)$ refer to the phase of mass $m_{\rm ph}=10^{11}$. The synchronous equations in Forced §2 apply to every nonconstant output projection, since the second-order source is $-\Pi_j Q_2$ and the initially adjusted expansion is spatially constant. Their drive is $S=-\Pi_j Q_2/k_j^2$. With $e$ the background phase energy per $\kappa$, the conversion to contrast is $-k_j^2P/e$. The signs and eigenvalue factors cancel to give

```math
 \boxed{\Pi_j D=\sum_{n,m} H_{nmj}\Pi_j(J_nJ_m),\qquad
 H_{nmj}=\frac{B_{nmj}}{a^2 e}\,\mathcal P_j[z_n z_m].} \tag{2}
```

The letters $H_{nmj}$ denote response coefficients. The unindexed $H$ is the expansion rate.

**Dipole.** An independent degree-one marker input has no log-volume normalization of this type. A degree-one *output* from a pair is allowed. Only adjacent inputs contribute. The derivation uses $k_1^2=3/a^2>0$ and no inverse of a trace-free dipole Hessian. Equivalently evolve the synchronous system [Forced (1)](../Structure/Forced.md) with source $-\Pi_1 Q_2$ and define $P$ algebraically. This does not infer either metric potential from a vanishing trace-free Hessian. The calibrated scalar is read with the corrected energy clock. Its first-order contrast vanishes, so changing spatial labels at first order cannot generate this second-order dipole.

**Monopole.** At $j=0$ only $n=m$ occurs and $B_{nn0}=2\ell_n/(\ell_n-3)$. Equation (1) applies. Equation (2) divides by a nonzero eigenvalue in its derivation, so the homogeneous solution must be treated separately. A mean-zero input can generate a random constant, and centering by the ensemble mean alone would retain its variance. Removing the realization mean projects it out even when the initial common expansion correction is random.

## 3. The covariance and its inverse

The [Gaussian fourth moment formula of Isserlis](https://doi.org/10.1093/biomet/12.1-2.134) leaves two pairings between the two points after removing the constant contribution. The contractions with ordered indices $(n,m)$ and $(m,n)$ have equal weights. For equal degrees both pairings still count. Apply both spatial projections to the product formula above. This gives

$$
 \boxed{\mathbb E[D(x)D(x')]=\sum_{j\ge1} q_j Z_j(\xi),\qquad
 q_j=2\sum_{n,m}p_n p_m w_{nmj}H_{nmj}^2 .} \tag{3}
$$

Thus the per-basis-coefficient variance is $q_j/d_j$. Distinct output degrees are uncorrelated, with no implication of independence. Replacing the square by the product of responses at two epochs gives the unequal-time covariance. The Gaussian third moments vanish, so every linear input has zero cross-covariance with $D$. A mixed moment retains the sign lost in (3),

$$
 \mathbb E[(\Pi_j D)(x)J_n(x)J_m(x)]
 =2 p_n p_m w_{nmj} H_{nmj}.
$$

This last relation requires access to the input as well as the response.

For a useful normalization check, $\sum_j w_{nmj} B_{nmj}^2=4/3+36/[5(\ell_n-3)(\ell_m-3)]$, including $j=0$. Indeed use independent unit-point-variance harmonics for the two factors even when $n=m$. In (1) the scaled gradient has total variance 2 across its three components. The scaled trace-free Hessian has total variance $6/(\ell_n-3)$ across five components by integration by parts. Isotropy makes each block proportional to the identity, and the gradient and Hessian have zero cross-covariance. Contracting the two independent sets gives the stated sum.

At $y=1060$ §§4–5 show that every allowed $j\ge1$ has $H_{nmj}\ne0$. Therefore the support of (3) consists of the union of the allowed degrees from the active pairs with zero discarded. For a nonempty input the largest output degree is $2M$, where $`M=\max\{n:p_n>0\}`$. Let $A_{nmj}=w_{nmj} H_{nmj}^2$ on allowed degrees and zero elsewhere. Then

$$
 p_M=\sqrt{\frac{q_{2M}}{2 A_{MM,2M}}},\qquad
 p_i=\frac{q_{M+i}-2\sum_{n,m>i}p_np_m A_{nm,M+i}}
 {4p_M A_{Mi,M+i}},\quad i=M-1,\ldots,2. \tag{4}
$$

The degree $M+i$ cannot come from a pair with smaller index below $i$. If the smaller index equals $i$, the other one must be $M$. This proves the descending reconstruction including missing input degrees. A zero spectrum implies zero input. Negative reconstructed variances or inconsistent unused degrees reject these assumptions for ideal data. Normalizing away the overall output variance loses the input scale. The inverse also requires known temporal response, and small denominators can make noisy data uninformative. Neither signs of individual realizations nor a unique physical mechanism follow from a covariance.

## 4. Why no allowed interior degree disappears

Write $a=\ell_n,b=\ell_m$ just in this paragraph. Multiplying (1)'s $B$ by a positive denominator leaves

$$
 L(g)=9g^2+2(ab-3a-3b)g-3ab .
$$

The selection rule makes $g$ an integer with $g\ge-nm$. At $g=-nm$, $L=2nm(n-1)(m-1)[3-(n+3)(m+3)]<0$. Also $L(1)=9-ab-6(a+b)<0$. Convexity proves negativity between these endpoints. The polynomial increases for $g\ge1$ and $L(4)>0$ for $a,b\ge8$. The two remaining cases are as follows.

* $L(3)=3[(a-6)(b-6)-9]$ cannot vanish. Each factor is 2 or at least 9.
* $L(2)=(a-12)(b-12)-108$ cannot vanish if either eigenvalue is 8 or both are at least 24. The remaining possibility requires 15 and 48, hence $\ell_j=59$, absent from the sphere spectrum.

In particular the highest degree for each pair has negative $B$, and $B_{n,n+1,1}=2[n(n+3)+3]/\sqrt{\ell_n\ell_{n+1}}>0$. It remains to show that temporal cancellations do not erase these or any other allowed outputs at the stated endpoint.

## 5. A uniform bound on the overlap of two different waves

**Theorem.** Use the exact background in [Repair](../Return-Field/Repair.md), the initial data above and $N_f=\log 10$. For all pairs with $`0<b_n,b_m\le15`$ and every output $`0<k_{j,0}\le30`$,

```math
 \boxed{\frac{\mathcal P_j[z_nz_m]\,(N_f)}{b_n b_m}>0.00012.} \tag{5}
```

All allowed nonconstant outputs meet this condition by $\sqrt{\ell_{n+m}}<\sqrt{\ell_n}+\sqrt{\ell_m}$. The bound does not assert that a product of velocities has a fixed sign throughout the evolution. It concerns the integrated response. The proof combines an analytic error estimate with exact integer bounds for a polynomial on a square.

### A. Replace the evolution with controlled error

Put $x=e^{N/2}$, $R=\sqrt{10}$, $C=0.00034124$, $A=0.00080594$, $h=2/\sqrt{CY}$. For a present wavenumber $b$ write $U_b=(r_b,z_b)^t$ and $w_b=z_b/b$. Its evolution in $x$ is

```math
 \frac{dU_b}{dx}=
 \left[-\frac4x\begin{pmatrix}0&0\\0&1\end{pmatrix}
 +b f(x)\begin{pmatrix}0&1\\-1&0\end{pmatrix}\right]U_b,\qquad
 f(x)=h[1+\delta(x)+A/(Cy^3)]^{-1/2},
```

where $\delta=2e/(3Cy^3)-1$. The homogeneous propagator has norm at most one in the ordinary two-component norm, since only its symmetric part changes the squared norm. Use a star for the auxiliary solution with $f=h$. By [Bound §1](../Structure/Bound.md), $|\delta|\le8(4.4\cdot10^{-7})$ and $A/(Cy^3)<2\cdot10^{-9}$. The inverse square root derivative gives $|f-h|<2\cdot10^{-6}$. Comparing the two equations and integrating gives

```math
 |w_b-w_{b*}|\le2\cdot10^{-6}(x-1),\qquad
 \|w_b-w_{b*}\|_{L^2(dN)}<3.5\cdot10^{-6}.
```

Here $\int_0^{N_f}(x-1)^2 dN=9-4(R-1)+\log 10<3$. The integrating-factor estimate of [Forced §5](../Structure/Forced.md) gives $`\|w_b\|_2^2,\|w_{b*}\|_2^2<0.374`$ for both drives, since $k/H\le0.54 b e^{N/2}$ in both.

Compare the left side of (5) to the following function of two wavenumbers $b,c$,

```math
 G(b,c)=\int_0^{N_f}\frac35[1-(x/R)^5]w_{b*}w_{c*}\,dN . \tag{6}
```

Three estimates give a uniform error.

1. By [Forced §3](../Structure/Forced.md) the exact pressure and fast oscillations cost at most $`0.00009\int|w_b w_c|\,dN`$ against the cold evolution with the same drive. The proof there uses a nonnegative drive. Its norm inequalities hold unchanged with absolute values, or apply it separately to the positive and negative parts and use linearity. Cauchy–Schwarz bounds the integral by $0.374$.
2. A unit impulse in the second cold component leaves the sum of the components equal to one. The first component $p$ satisfies $p'=\rho-(1+\rho)p$ from zero, with $\rho=3Cy^3/[2(A+Cy^3)]$. Replacing $\rho$ by $3/2$ gives the weight in (6). The impulse error is below $10^{-8}$ since $0\le p\le1$, $|\rho-3/2|<3\cdot10^{-9}$ and $N_f<3$.
3. The change of the two $w$ factors in the remaining integral costs less than $0.6(2)(0.612)(3.5\cdot10^{-6})<2.6\cdot10^{-6}$ by Cauchy–Schwarz.

### B. Certify positivity on the whole square

The rest of the argument concerns (6) alone. Let $s=x-1$ and $\nu=hb$. The regular solution gives

```math
 w_{b*}=-h x^{-4} F,\qquad
 F''-4F'/x+\nu^2 F=0,\qquad F(1)=0,\quad F'(1)=1
```

with derivatives in $x$, directly from the equation for $U_b$. Its Taylor polynomial in $\nu$ through degree 128 is

```math
 \sum_{i=0}^{64}(-\nu^2)^i
 \frac{s^{2i+1}}{(2i+1)!}\,P_i(s),\qquad
 P_i(s)=1+2s+\left(1+\frac3{2i+3}\right)s^2+
 \frac{3s^3}{2i+3}+\frac{3s^4}{(2i+3)(2i+5)}.
```

Substitution gives $x F_i''-4 F_i'=x F_{i-1}$ for the coefficients of $(-\nu^2)^i$, starting with $F_{-1}=0$. The script checks this recursion exactly. For the error, differentiate the first-order system for $`U_{b*}`$ in $b$. The contraction and induction give $`\|\partial_b^j U_{b*}\|\le[h(x-1)]^j`$, by integrating $j h[h(x-1)]^{j-1}$. Since $`z_{b*}`$ is odd in $b$, Taylor's theorem through order 130 followed by division by $b$ bounds the error in $`w_{b*}`$ by $3\cdot35^{130}/131!<10^{-20}$. We used $h(R-1)<3$ and $15h(R-1)<35$. This also defines the continuous result at $b=0$. The error in (6) is below $10^{-18}$ by the same norm estimates.

With $u=(b/15)^2,v=(c/15)^2$ the resulting polynomial has degrees at most 64 in each argument. Its power coefficient of $u^i v^j$ is

```math
 \frac{6h^2(-225 h^2)^{i+j}}{5(2i+1)!(2j+1)!}
 \int_1^R s^{2i+2j+2}P_i(s)P_j(s)
 \big(x^{-9}-R^{-5}x^{-4}\big)\,dx . \tag{7}
```

All integrals reduce to powers of $R$ and $\log R$. The script encloses $R$ by integer square root at scale $10^{240}$ and $\log R$ by the series for $\mathrm{arctanh}(9/11)$ with a geometric tail. Forward differences of the integrals against $x^k$ give the integrals against $(x-1)^k$. Every coefficient of $P_i$ is positive, so it suffices to choose the appropriate endpoint of each integral according to the sign of (7).

For degree $d=64$, expand each power in the Bernstein basis $\binom{d}{k}u^k(1-u)^{d-k}$. The coefficient at $k$ of the expansion of $u^i$ is $\binom{k}{i}/\binom{d}{i}$ for $k\ge i$ and zero otherwise, by the binomial theorem. Transform both variables using only these nonnegative weights. Rounding downward at every step preserves lower bounds. The resulting basis functions are nonnegative and sum to one on the square. [The exact check](../../collection/Population/spectrum.txt) bounds **every one of the 4,225 coefficients** below by $0.0001586$. Thus (5) follows from

$$
 0.0001586-10^{-18}-0.374(0.00009+10^{-8})-2.6\cdot10^{-6}
 >0.00012 .
$$

This proof uses the expansion envelope and the specified interval. It gives no such inversion guarantee at other epochs, for arbitrary initial velocities, or beyond the wavenumber band.

## 6. How to reproduce the checks

Run `python spectrum.py` with Python 3.9 or later. It requires only the standard library. In addition to (5) the script checks a small example without numerical time integration. At the preparation time $t_i$,

$$
 \dot r_n=-\frac{\ell_n}{a_i^2}(t-t_i)+O((t-t_i)^2).
$$

In the synchronous forced system, a source $Q_2$ starting quadratically in elapsed time first affects expansion at cubic order, then the phase speed at quartic order. The coefficient of $(t-t_i)^4$ in $H_{nmj}$ is

```math
 \frac{v_i^2}{12e_i a_i^4}\sqrt{\ell_n\ell_m}\,B_{nmj},
```

where $v_i$ is the initial phase speed. This coefficient vanishes if the phase happens to turn at that instant. The script tests the rational spatial factor with the common prefactor removed. Its listed variances concern this test factor alone.

For $p_2=1/3,p_3=2/5$ the check constructs all nine and sixteen orthogonal real basis polynomials respectively in four embedding coordinates. It projects their products at one pole by direct integration against $d_j Z_j$. Odd monomials integrate to zero. For even exponents the numerator is the product of the odd double factorials of the exponents minus one, and the denominator runs $4\cdot6\cdots(2+\text{total degree})$. This moment rule follows by normalizing a rotationally invariant four-dimensional Gaussian and dividing its moments by the radial moment. Summing the Gaussian contractions gives the same variance at every nonconstant degree as (3), including the dipole from the two distinct inputs. The script checks (4) on this example and on a spectrum with gaps. It also verifies the spatial normalization and special multipliers over a range of small integer pairs. These arithmetic checks supplement the derivation. They use no observed density data.
