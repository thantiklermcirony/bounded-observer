# How quickly can one fast quantum radiate a slower pair?

**Daniel John Murray · The Bounded Observer · R213 · 26 December 2026 · Analytical draft**

[Guide](README.md) · [Classical pulse](Pulse.md) · [Independent quadrature](radiation.py) · [Results](radiation.txt)

R212 exhibited a quartic interaction with a speed difference along just one axis. Here the fast species is called $X$. At the first nonzero order in the coupling, **any nonzero momentum component along that axis lets a massless $X$ lose energy by emitting two $Y$ quanta**. As the speeds merge the emission rate goes to zero linearly. Conditional on emission, the pair takes on average three quarters of the energy in that limit.

The calculation concerns a single excitation of the free theory prepared in vacuum. The [pulse calculation](Pulse.md) concerns perturbations of a classical background. An exact interacting particle lifetime would require additional spectral control.

## 1 · One physical vertex

Use three spatial coordinates calibrated by the slow field, zero drift, $\hbar=1$, and canonical time derivatives. Take

$$
 L=\tfrac12(\dot X^2-\nabla X^T C\nabla X)
 +\tfrac12(\dot Y^2-|\nabla Y|^2)-\tfrac{\lambda}{2} X^2Y^2 ,
 \qquad \lambda>0 .
$$

Consider $C=c^2 I$ or $C=\mathrm{diag}(1,1,c^2)$, $c>1$. With incoming momentum $\mathbf p$ and outgoing $X$ momentum $\mathbf k$, put $P=|\mathbf p|>0$, $K=|\mathbf k|$, $E=E(\mathbf p)$, $E'=E(\mathbf k)$, where $E(\mathbf k)=\sqrt{\mathbf k^T C\mathbf k}$. Write $q=(E-E',\mathbf p-\mathbf k)$ for the pair momentum and $q^2=(q^0)^2-|\mathbf q|^2$.

Use the connected tree transition $X\to XYY$, equivalently the corresponding first-order matrix element of the normal-ordered interaction. The vertex magnitude is $2!2!\lambda/2=2\lambda$. The final $Y$ particles require a factor $1/2!$. Each mode has measure $d^3k/((2\pi)^3 2E')$ with its own energy because the time kinetic coefficients equal one. Throughout, $\Gamma$ denotes the leading golden-rule rate per laboratory time, including the factor $\lambda^2$.

For $q^0>|\mathbf q|$ the two-$`Y`$ measure including $(2\pi)^4\delta^4(q-k_1-k_2)$ integrates to $1/(8\pi)$. Indeed in the pair rest frame the integral is $`\int_0^\infty d\kappa\,\delta(\sqrt{q^2}-2\kappa)/(4\pi)`$. Only the $Y$ measure is transformed here. The pair direction is uniform in this frame. Its laboratory energies are $(q^0\pm|\mathbf q|\zeta)/2$ with $\zeta$ uniform on $[-1,1]$ for a randomly labeled daughter. Thus

```math
 \Gamma=\frac{4\lambda^2}{2E\,2!}\int\frac{d^3k}{(2\pi)^3\,2E'}\,
 \frac{\mathbf1_{\{E-E'>|\mathbf p-\mathbf k|\}}}{8\pi}
 =\frac{\lambda^2}{128\pi^4 E}\int_{\rm open}\frac{d^3k}{E'} . \tag{1}
```

The collinear boundary carries zero integrated weight. For any differentiable convex incoming dispersion at $\mathbf p$, the strict opening in (1) exists exactly when $|\nabla E(\mathbf p)|>1$. The supporting tangent bounds the released energy above by $\nabla E(\mathbf p)\cdot(\mathbf p-\mathbf k)$. Conversely take a small recoil along the gradient. In particular the reverse massless process $Y\to YXX$ is closed in both models because each $X$ costs at least its momentum magnitude.

These unequal kinetic tensors also occur in [Ageev and Ageeva, equation (3.1)](https://arxiv.org/pdf/2505.07794#page=12), with their mixed coupling $\lambda_3=2\lambda$ in our units. They examine elastic unitarity. [Cohen and Glashow, equations (1)–(3)](https://arxiv.org/pdf/1109.6562#page=3) study vacuum pair emission with a weak neutrino vertex. Their cubic suppression in the squared speed difference cannot be transferred to a constant scalar amplitude.

## 2 · Isotropic speed difference

Let $a=(c-1)/(c+1)$, $x=K/P=E'/E$, and $\mu$ be the cosine of the recoil particle's angle to the incident momentum. After the azimuthal integral,

```math
 d\Gamma=\frac{\lambda^2 P}{64\pi^3c^2}\,x\,dx\,d\mu,\qquad
 0<x<1,\quad 2x(1-\mu)<(c^2-1)(1-x)^2 .
```

All angles occur for $`x<a`$. Integrating over the allowed cosines gives the dimensionless density $\min(2x,(c^2-1)(1-x)^2/2)$. Its integral is $a^2+(c^2-1)(1-a)^3/6=a(2+a)/3$, and its first moment is $a(1+a)^2/6$. Hence

```math
 \boxed{\Gamma_{\rm iso}=\frac{\lambda^2 P}{192\pi^3 c^2}\,a(2+a)},
 \qquad \left\langle E'/E\right\rangle_{\rm iso}
 =\frac{(1+a)^2}{2(2+a)} . \tag{2}
```

As $c\downarrow1$ the conditional density tends to $3(1-x)^2$ on the unit interval. A small speed difference need not imply small recoil in an individual event.

## 3 · Only axis three is faster

Let $p_3\ne0$. Both dispersions preserve boosts in the time and first two spatial coordinates. In particular each on-shell measure is invariant under that subgroup, as seen by using a positive-energy delta function for its quadratic equation. Thus $E\Gamma$ in (1) is invariant. Boost to $\mathbf p_\perp=0$ where the incoming energy is $`E_*=c|p_3|`$. Put $u=k_3/p_3$, $`v=E'_*/E_*`$ and $\alpha=1-c^{-2}$.

In these coordinates $`d^3k/E'_* = 2\pi c p_3^2\,du\,dv`$ after azimuthal integration. The remaining azimuth is uniform. Since

$$
 q^2/p_3^2=c^2(1-2v+u^2)-(1-u)^2,
$$

the complete region up to measure-zero boundaries is

```math
 -a<u<1,\qquad |u|<v<B(u)=u+\tfrac{\alpha}{2}(1-u)^2 .
```

Indeed $v<1$ and the negative endpoint solves $B(-a)=a$. Its area is $\alpha(1+a)^3/6-a^2=a(2-a)/3$. The integral of $v$ is $`\tfrac12\int_{-a}^1(B^2-u^2)\,du=a(1+a)(5-3a)/30`$. Boosting back preserves the mean energy fraction because the transverse momentum averages to zero in the starred frame. Therefore

```math
 \boxed{\Gamma_{\rm axis}=\frac{\lambda^2 c p_3^2}{192\pi^3 E}\,a(2-a)},
 \qquad \left\langle E'/E\right\rangle_{\rm axis}
 =\frac{(1+a)(5-3a)}{10(2-a)} . \tag{3}
```

The rate is zero at $p_3=0$ by (1). The endpoint $-a$ of the signed momentum ratio is unchanged by the transverse boost. In principle its location gives $c=(1+a)/(1-a)$ independently of $\lambda$. Resolving a rare endpoint is a separate statistical problem.

For $c=1+\epsilon$ and fixed incoming direction, to first order in $\epsilon$ both rates reduce to

```math
 \Gamma=\frac{\lambda^2 P}{192\pi^3}\epsilon
 \begin{cases}
 1 & \text{isotropic},\\
 (p_3/P)^2 & \text{axis three}
 \end{cases}
 +O(\lambda^2 P\epsilon^2).
```

Both conditional mean retained fractions tend to $1/4$ along open directions. These are limits of the leading coefficient at given dispersions.

## 4 · Gaps can delay the opening

Give $X,Y$ rest energies $M,m$ by adding their squares under the respective energy radicals. In (1) require $q^0>0$, $q^2>4m^2$ and multiply the integrand by $\sqrt{1-4m^2/q^2}$ from the pair radial integral. Write $P_0=P$ in the isotropic case and $P_0=|p_3|$ in the axial case. The latter again permits a transverse boost except when $M=p_3=0$, where the channel is already closed by the momentum triangle inequality. In either frame the minimum final energy after removing any transverse motion is

$$
 \min_{0\le k\le P_0}
 \left(\sqrt{M^2+c^2k^2}+\sqrt{4m^2+(P_0-k)^2}\right).
$$

Removing transverse final momenta can only help. Convexity permits equal sharing **within the identical pair**. The retained $X$ must be optimized separately as in R196 *Opening*. Emission requires the initial energy strictly above this minimum.

* For $M>0,m=0$ the gradient criterion gives $P_0>M/(c\sqrt{c^2-1})$.
* For $M=0,m>0$ the minimum occurs at $k=0$, giving $P_0>2m/\sqrt{c^2-1}$.
* For both masses positive the outgoing speeds agree at the minimum, in line with [Baccetti, Tate and Visser, §4](https://arxiv.org/abs/1111.6340). At threshold let their common speed be $b$. The momenta are $k=M b/(c\sqrt{c^2-b^2})$ and $P_0-k=2mb/\sqrt{1-b^2}$. Substituting into the incoming mass shell gives

$$
 m(c^2 b^2-1)=\frac{Mc(1-b^2)^{3/2}}{\sqrt{c^2-b^2}} .
$$

The left side increases and the right decreases on $`1/c<b<1`$, with one crossing. The summed momentum increases with $b$. The channel is closed at zero and open at high momentum, so this gives its unique threshold. At $c=2,M=1,m=1/2$ the opening is just above $P_0=1.1044078147$.

## 5 · Finite preparation and finite observation

Return to massless fields. A normalized incident wave packet gives the probability-weighted average of the leading rates whenever that average is finite. Distinct total momenta have orthogonal final states in an inclusive measurement with spatial translation invariance. In unbounded space no nonzero square-integrable packet lies entirely on $p_3=0$. A narrow packet centered there can nevertheless have an arbitrarily small rate by (3).

To quantify energy resolution, consider an explicit modification of the experiment. Weight the connected vertex in time by a real smooth compact window $g(t/T)$ and divide the transition probability by $`T\|g\|_2^2`$. This can exchange energy with the source of the window. Define

```math
 S(R)=\int_{E'+|\mathbf p-\mathbf k|<R}\frac{d^3k}{E'},\qquad
 w(s)=\frac{|\int g(t)e^{ist}dt|^2}{2\pi\|g\|_2^2},\qquad
 M_j=\int |s|^j w(s)\,ds.
```

The weight integrates to one by Parseval. Squaring the time integral replaces the energy delta by $T w(T(R-E))$ for final total energy $R$. Thus the windowed rate $\Gamma_T$ replaces $S(E)$ in (1) by $`\int w(s) S(E+s/T)\,ds`$.

For $\Delta=E-P>0$,

$$
 \frac{|\Gamma_T-\Gamma|}{\Gamma}
 \le\frac{2M_1}{T\Delta}+\frac{M_2}{(T\Delta)^2}. \tag{4}
$$

Indeed the sublevel function $E'+|\mathbf p-\mathbf k|$ is convex and equals $P$ at $\mathbf k=0$. Contract the region at level $E+r$ towards the origin by $\Delta/(\Delta+r)$ for $r>0$ to fit it inside the region at $E$. The measure scales with the square of this factor. Similarly contract the region at $E$ by $1-r/\Delta$ to fit inside the region at $E-r$ for $`0<r<\Delta`$. Monotonicity and the trivial lower bound zero complete (4). At $E=P$, replacing $E'$ by $K$ gives the bound $S(R)\le\pi(R^2-P^2)/2$ for $R\ge P$ by angular integration, and zero below. Thus spectral broadening alone can produce a windowed rate of order at most $1/T$ there.

One needs time to resolve the small surplus $\Delta$, while a single transition approximation requires the predicted probability to remain small. In both massless models the scales separate uniformly at weak coupling. From (2)–(3), on open directions,

```math
 \frac{192\pi^3\Gamma}{\lambda^2\Delta}=
 \begin{cases}
 (3c+1)/(c^2(c+1)^2) & \text{isotropic},\\
 c(c+3)(1+P/E)/(c+1)^3 & \text{axis three}.
 \end{cases}
```

Each is at most one for $c\ge1$, using $P/E\le1$, and tends to one as $c\downarrow1$. Thus for a fixed window shape one can choose $T\Delta$ large while keeping $`T\|g\|_2^2\Gamma`$ small at this order. The required duration diverges when the surplus vanishes.

A positive golden-rule coefficient is evidence for a decay channel in this perturbative model. The limiting propagation front is still a feature of the principal part. No equality of speeds follows from interaction alone. Calibration of the dispersions, radiative corrections, possible dressing and the existence of sharp states in the full theory are additional issues. R196–197 used different assumptions to rule out or exhibit cancellations in exact spectral equations.

## 6 · Independent integration

Run `python -B radiation.py`. The [replay](radiation.txt) checks the pair measure by its laboratory angular Jacobian. It then integrates over outgoing laboratory directions without the transverse boost or the preceding angular caps. For $\mathbf k=K n$, $|n|=1$, write $w_n=E(n)$, $D=E^2-P^2>0$ and $B_n=Ew_n-\mathbf p\cdot n$. The first radial boundary from the energy equation is

```math
 K_*=\frac{D}{B_n+\sqrt{B_n^2-(w_n^2-1)D}}.
```

Integrating $`K\,dK/w_n`$ out to that boundary gives $`K_*^2/(2w_n)`$. Weighting by $E'/E$ gives $`K_*^3/(3E)`$. Two angular resolutions check both formulas, including oblique incidence and $c=1.000001$. This checks phase space and arithmetic under the stated vertex convention.
