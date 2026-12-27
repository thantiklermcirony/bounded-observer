# A distance law and a waiting-time law at the same threshold

**R262 · First arrivals in the critical window**

[Guide](README.md) · [Transform and notation](Spectrum.md) · [Multiple launch sites](Source.md) · [Calculation](timecurve.py) · [Log](timecurve.txt)

The first possible arrival is linear in distance. Near the group-speed threshold a receiver needs a time proportional to the **cube** of distance to obtain a fixed fraction of the available worst-case transfer. We derive that scale and the limiting receipt curve for both sides of the threshold.

## 1 · Statement

Keep $\sigma$ fixed as $L$ grows. Set $c=1/2+\sigma/L^2$, and consider all integer ticks through $T=\lfloor2XL^3\rfloor$, $`0<X\le\infty`$. Denote the maximum and minimum collection probabilities over one-site unit inputs by $p_+(L,T)$ and $p_-(L,T)$. Use the Airy function $\mathrm{Ai}$ and define for $x>0$

```math
f_a(x)=\frac{2a}{3^{1/3}x^{4/3}}
\mathrm{Ai}\left(\frac{2(a-2\sigma x)}{(3x)^{1/3}}\right),
\quad f=f_1,\quad g=-\partial_a f_a\big|_{a=1}.
```

Write $A,B,D$ for the integrals of $f^2,fg,g^2$ respectively from zero through $X$. Then

$$
\boxed{\quad L^3 p_+(L,T)\to \frac83 A,\qquad
L^5 p_-(L,T)\to\frac12(D-B^2/A).\quad}
$$

Each criterion optimizes the input at its own deadline. The second expression accounts for the small adjustment in the least visible direction as distance and deadline change. Using just $D/2$ would give the wrong coefficient.

## 2 · The selected cubic

In [the generating function](Spectrum.md) take $q=e^{-i\theta}$ on the half-circle $|\theta|\le\pi/2$ and $u=\log z$ on its continuous branch near zero. The remaining half-circle contributes an identical squared response because $y_j=0$ unless $j\equiv L$ modulo two. At the critical point the polynomial for $\alpha=1/z$ at $q=1$ reduces to $(1-\alpha)^4/4$. The selected $u$ therefore tends to zero uniformly as $(c,\theta)\to(1/2,0)$. Let

$$
H_c(u)=2\mathrm{asinh}(c\sinh u)-u
=(2c-1)u+\frac{c(1-c^2)}3 u^3+O(u^5).
$$

Since $H_c(u)=i\theta$, the scaling $\tau=L^3\theta$ gives $Lu\to U$ with

$$
P(U)=U^3/8+2\sigma U=i\tau .
$$

Use continuation from $\Re P>0$, where exactly one root has positive real part. Indeed none can cross the imaginary axis in that half-plane, and large positive real $P$ has one such root. The selected root is simple there. The assertion on the boundary also follows explicitly from the real parametrization in [Spectrum](Spectrum.md). For $\tau\ge0$, put $V=4\sqrt{\max(\sigma,0)/3}$.

* If $\sigma>0$ and $0\le\tau\le 16\sigma^{3/2}/(3\sqrt3)$, use $U=iy$ with $0\le y\le V$, $\tau=2\sigma y-y^3/8$. This is the limit of the interval where the group velocity exceeds the cut speed.
* Otherwise $U=\sqrt{3y^2-16\sigma}+iy$, $y\ge V$, $\tau=y^3-4\sigma y$. At the joining point the formulas agree.
* Negative $\tau$ uses conjugation. For $\sigma=0$, $`U=(\sqrt3+i\,\mathrm{sgn}\tau)|\tau|^{1/3}`$.

For detail, the propagating endpoint $LK$ tends to $V$ when $\sigma>0$. Outside that interval divide $\Re H_c(u)=0$ by $\Re u>0$ to get

$$
4(\Re u)^2=3|u|^2-\frac{2c-1}{c(1-c^2)/3}+O(|u|^4).
$$

Equivalently $(\Re u)^2=3(\Im u)^2-(2c-1)/(c(1-c^2)/3)+O(|u|^4)$. The Taylor series has real coefficients, so the divided remainder estimate is uniform. The complex equation implies $|u|\le C(\sqrt{|2c-1|}+|\theta|^{1/3})$ by isolating the cubic when the linear term is small. Thus every scaled subsequential limit lies on the specified arcs and solves the cubic. The displayed functions of $y$ increase on their respective intervals, giving uniqueness.

## 3 · Arrival amplitudes and all observation windows

Put $w_0=1/\sqrt3$. Near the critical point $w=w_0(1+u)+O(|u|^2+|2c-1|)$. Consider two transforms evaluated at $\theta=\tau/L^3$, extended by zero outside the scaled half-circle,

$$
B_L=e^{-Lu},\qquad D_L=L(w/w_0-1)e^{-Lu}.
$$

Their limits are $e^{-U}$ and $Ue^{-U}$. They converge in both integrable and square-integrable norm. To see domination, for $|\theta|$ larger than a sufficiently large multiple of $|2c-1|^{3/2}$ and still small, the cubic equation forces $|u|\ge b|\theta|^{1/3}$ and $|u|^2$ dominates $|2c-1|$. The real-part identity gives $\Re u\ge b'|\theta|^{1/3}$. Inside the omitted interval $\tau$ stays bounded. Away from zero the damping has a uniform gap by the real branch formula. Consequently a common bound is

$$
C_\sigma(1+|\tau|^{1/3})\exp(-b_\sigma|\tau|^{1/3})
$$

with positive constants for all sufficiently large $L$. The same argument tolerates any fixed extra power of $L u$.

With inverse Fourier convention $e^{ix\tau}d\tau/(2\pi)$ the limiting functions are $f$ and $g$. To derive this, invert $\exp(-a U)$ by moving the vertical contour into $\Re P=\gamma>0$. The root at infinity there has positive real part growing as a positive multiple of $|\Im P|^{1/3}$, which controls the horizontal ends. Substitute $P=P(U)$ and integrate by parts to get

$$
f_a(x)=\frac{a}{2\pi i x}\int e^{xP(U)-aU}dU .
$$

The contour ends approach the angles $\pm\pi/6$. Deform to Airy rays $\pm\pi/3$. On joining arcs of large radius, start at the actual ends on $\Re P=\gamma$. The real part of the cubic exponent decreases out to absolute angle $\pi/4$ for large radius, then the negative cubic dominates the linear part. This works even if $a-2\sigma x<0$. Setting the integration variable to $(3x)^{1/3}U/2$ gives the formula in section 1 by [NIST DLMF 9.5.4](https://dlmf.nist.gov/9.5#E4). Differentiating in $a$ is justified by the same integrable decay. Both transforms are causal since the discrete coefficients vanish for negative times.

To track normalization take coefficients of the original two amplitude sequences for $B_L,D_L$, before the change of angular variable. For allowed indices $j\equiv L$ modulo two multiply by $L^3/2$ and extend as steps on $[j/L^3,(j+2)/L^3)$. The two equal half-circle contributions give precisely the inverse Fourier normalization above. Integrable convergence gives local uniform convergence of these steps. Parseval gives convergence of their squared norms on the entire real line because the squared step norm is $L^3/2$ times the squared sequence norm. Together these imply strong square-integrable convergence. Products converge in integrable norm, so integrals up to any cutoff converge uniformly, including infinity.

The output columns for the original two polarizations are the first sequence and $w_0$ times the first plus $w_0/L$ times the second. Thus after removing the factor $2/L^3$, their Gram matrix has trace tending to $(1+w_0^2)A$ and determinant asymptotic to $w_0^2(AD-B^2)/L^2$. Analyticity on positive times and independence of the two transforms give strict positivity on every nonempty interval starting at zero. Dividing the determinant by the larger eigenvalue proves the statement. These are fixed-$`X`$ equivalents. Uniform relative accuracy is not asserted for a cutoff shrinking to zero.

## 4 · Constants and times a receiver can check

At $\sigma=0$, integrate the two limiting transforms using $\tau=y^3$ on the positive half-line and conjugation on the negative one. For $X=\infty$,

```math
2\begin{pmatrix}A&B\\B&D\end{pmatrix}
=\frac{1}{2\pi\sqrt3}\begin{pmatrix}1&3/2\\3/2&4\end{pmatrix}.
```

Thus $L^3 p_+\to2/(3\pi\sqrt3)$ and $L^5 p_-\to7/(32\pi\sqrt3)$. The following tick counts are fractions of the corresponding lifetime eigenvalue, with the input extremized at each deadline. The least eigenvalue is the guarantee for unknown inputs. It is not the detection-time distribution of one fixed launch.

| Fraction | Hardest input, ticks divided by $L^3$ | Easiest input, ticks divided by $L^3$ |
|---|---|---|
| 50% | 2.04938 | 1.25878 |
| 90% | 13.40765 | 7.06253 |
| 95% | 24.58105 | 12.55113 |

Numerical values use the [Airy integral and root finder](timecurve.py). The coefficients rise strictly by positive definiteness of the Gram increment on any nonempty interval. The [replay](timecurve.txt) compares all-time quadrature with direct propagation and finite-depth Fourier coefficients. At depth nine the leading finite-window estimates have relative discrepancies reaching 18.54% in the sampled settings. Use exact propagation for short experiments.

Finally, if $c=1/2+\epsilon$ with $\epsilon>0$, take the lifetime limit at large depth first. Substitute $`k=\sqrt{\epsilon}\,p`$ on the surviving arc. Then $K/\sqrt{\epsilon}\to4/\sqrt3$, $J/\epsilon\to2-3p^2/8$ and $`w=w_0(1+i\sqrt{\epsilon}\,p)+O(\epsilon)`$. The two signs of $k$ cancel the imaginary cross term. Integrating the weight and its second moment gives

$$
p_+(\infty)\sim\frac{128}{9\pi\sqrt3}\epsilon^{3/2},
\qquad
p_-(\infty)\sim\frac{128}{45\pi\sqrt3}\epsilon^{5/2}.
$$

This onset concerns the limiting collection probability as the velocity advantage tends to zero. The fixed-offset window and the infinite-depth limit are distinguished throughout.
