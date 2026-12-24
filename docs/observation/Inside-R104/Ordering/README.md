[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Ordering/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When does a change of clock scatter a wave?

[R104](../README.md) · [R101 constraint](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Choice/README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R104/Ordering/check.py) · [Numerical results](../../../../papers/observation-2026-12-24/Inside-R104/Ordering/results.txt)

Two observers can agree on **every elapsed interval** and still propose different wave equations. The difference appears in whether a wave can return in the opposite branch. Within a specified class of quadratic constraints there is exactly one scalar correction that keeps all frequencies transparent and excludes negative eigenvalues. Omitting it creates a testable effect in a wave analogue. The effect is extremely small for the tested profiles in the frequency band of the R103 reader.

**The joint result in section 4** connects this wave test back to the discrete volume boundaries of R101. With both tests imposed, a density-dependent tick rate cannot disguise a different hopping tail. Only zero tail and a constant rate survive in this class.

## 1. Hold the clock records fixed

Use the entire real line through the bounce. The sign of $z$ labels the side, since the density label $y=\mathrm{sech}^2 z$ alone loses that information. Keep the R101 family before its second cut condition. Set

```math
c=\frac{4q}{(1+q)^2}<1,\qquad -1<q<1,\qquad
u=1-cy,\quad x=x_c(z)=\int_0^z\frac{dv}{u(v)}.
```

Absorb the common asymptotic apparatus scale into the positive generator $K$. Let $s(0)=0$ and write $ds/dx=g(x)>0$. Assume $g$ is smooth, bounded away from zero, and $g-1$ and its derivatives decay exponentially at both ends. At a fixed spectral value $k>0$ of $K$, the reduced equation $i\partial_x a=gka$ gives $a=e^{-iks}$ for unit initial amplitude. Every candidate with

$$
F(z)=\frac{ds}{dz},\qquad g_c(x_c(z))=u(z)F(z)
$$

has the same reduced evolution at the same $z$ when $F$ is held fixed. For a coupling depending on $y$ alone take $F$ even. We assume the density label remains available as a calibrated marker. A variable matter coefficient $D=\gamma g^2 K^2$ changes the original constant-$`D`$ stiff-fluid hypothesis. Neither the marker nor the original volume history follows from this substitution.

## 2. Two extensions of the same classical constraint

Write $P_x=-i\partial_x$ and use $\hbar=1$. Compare equations $C_B\psi=0$ where

$$
C_B=g^2 k^2-P_x^2+B(x).
$$

Here $B$ is a smooth real bounded short-range scalar independent of $k$, taken exponentially decaying. Each fixed-$`k`$ operator has domain $H^2(\mathbb R,dx)$. The scattering modes are generalized solutions. The **bare** choice $B=0$ inserts the varying matter coefficient directly into the R101 quadratic equation. The phase $e^{-iks}$ by itself leaves residual $-ikg'e^{-iks}$.

Instead transport the constant-rate momentum. The unitary map $`U\chi(x)=\sqrt{g(x)}\,\chi(s(x))`$ from $L^2(ds)$ to $L^2(dx)$ gives

```math
A=UP_sU^\dagger=-i\left(g^{-1}\partial_x-\frac{g'}{2g^2}\right),\qquad
g(k^2-A^2)g=C_{S/2},\qquad S=\{s,x\}=\frac{g''}{g}-\frac32\left(\frac{g'}{g}\right)^2 .
```

Primes here mean $x$ derivatives. Multiplication by $g$ on both sides is an additional choice of constraint normalization. It maps kernels by an invertible multiplier and need not preserve a kinematic norm. The transported solutions are $g^{-1/2}e^{\pm iks}$. Their Wronskian is constant. The reduced state at a given clock reading uses $a$, without the current normalization factor. The distinction matters when comparing probabilities.

For general $B$ put $\psi=g^{-1/2}\chi(s)$. Direct differentiation gives

$$
-\partial_s^2\chi+V_B\chi=k^2\chi,\qquad
V_B=\frac{S/2-B}{g^2},\qquad
V_0=\frac{\partial_s^2\sqrt g}{\sqrt g}=\partial_s r+r^2,\qquad
r=\partial_s\log\sqrt g.
$$

This is the acoustic Liouville transformation. The Schwarzian contribution is established mathematics. [Beals, Sattinger and Szmigielski, eq. 3.3](https://arxiv.org/pdf/solv-int/9901007#page=8)

## 3. An exact test over all frequencies

Normalize the solution at $x\to-\infty$ to $e^{-ikx}$. At $+\infty$ write $\alpha e^{-ikx}+\beta e^{ikx}$. Current conservation gives $|\alpha|^2-|\beta|^2=1$. A **stationary** experiment incident from the right measures $R=\beta/\alpha$ and transmitted amplitude $1/\alpha$. Translating the asymptotic origins from $x$ to $s$ changes phases only. In a **time** interpretation $\beta$ is a frequency mixing amplitude. Its square modulus alone is not a probability for the observer to turn around.

**Uniqueness.** Assume the transformed operator $-\partial_s^2+V_B$ is nonnegative. Under this extra spectral requirement $R(k)=0$ at every $k>0$ if and only if $B=S/2$.

*Proof.* With no negative eigenvalues, the first trace formula for a real integrable potential gives

```math
\int_{\mathbb R} V_B\,ds=\frac{2}{\pi}\int_0^\infty \log\frac{1}{1-|R(k)|^2}\,dk.
```

The factor two uses the equal moduli at opposite frequencies. [Hryniv and Mykytyuk, eq. 1.1 and Theorem 1.1](https://arxiv.org/pdf/2006.12206#page=2)

If all reflection vanishes then $\int V_B=0$. Take smooth cutoffs $f_L(s)=f(s/L)$ with $f=1$ near zero and compact support. Their quadratic form tends to zero because the derivative energy is $O(1/L)$ and the potential integral tends to zero. Form Cauchy–Schwarz against any smooth compact test $v$ gives $\int V_B v=0$ in the limit. Hence $V_B=0$. Conversely $B=S/2$ is free in $s$. This proves uniqueness within the stated class. Allowing bound states invalidates the trace argument.

**Frequency coverage.** For the exponential tails assumed here, exact transparency on an open positive-frequency interval suffices. In the Volterra equation for each Jost solution divide out its outgoing plane wave. For $k$ near any positive real point the resulting kernel is bounded by $`C\exp(2|\mathrm{Im}\,k||s-t|)`$. At fixed $s$, choose the neighborhood so twice the imaginary width is less than the potential decay rate. The ordered integrals of the iterated kernel are then dominated by an integrable exponential weight to the $`m`$th power divided by $m!$ at iteration $m$. The same reasoning applies to the first spatial derivative. The Jost solutions and their Wronskians are real analytic in $k>0$. The reflection numerator vanishes identically if it vanishes on that interval. This exact continuation gives no stable inference from a finite precision upper bound in one band.

**Strength of the effect.** For $B=\mu S/2$, $0\le\mu\le1$, nonnegativity follows directly. The transformed form on a test function $v$ is

```math
(1-\mu)\|(\partial_s-r)v\|^2+\mu\|\partial_s v\|^2.
```

Therefore the same spectral integral equals

```math
(1-\mu)\int_{\mathbb R}r^2\,ds
=\frac{1-\mu}{4}\int_{\mathbb R}\frac{(\partial_z\log[uF])^2}{F}\,dz .
```

For every nonconstant $g$ and $\mu<1$ there must be mixing somewhere in the continuous spectrum. The statement concerns a family of possible probe frequencies. A fixed physical apparatus may sample none of the useful ones.

There is even a singular low-frequency limit. At $\mu=0$ the bounded zero solution is $\sqrt g$. At $\mu=1$ it is constant. For $0<\mu<1$ and nonconstant $g$ there is no nonzero bounded zero solution. Its derivative would tend to zero on both ends by the equation and exponential decay. Integrating by parts then forces both terms of the form to vanish, which would make the solution constant and annihilated by $r$.

Consequently $R(k)\to-1$ for each such intermediate ordering as $k\downarrow0$. To see this, write $f_\pm$ for solutions asymptotic to $e^{\pm iks}$ at their respective ends. Both and their derivatives are continuous at $k=0$ at fixed $s$, by iteration of their Volterra equations with kernel bounded by $|s-t|$ and exponentially decaying potential. At zero their Wronskian is nonzero since a common solution would be bounded. In $s$ coordinates the right reflection amplitude is $-W(f_-,\overline{f_+})/W(f_-,f_+)$ by eliminating the transmitted wave. At zero the solutions are real, and the origin shifts contribute phase tending to one. The limit differs from either endpoint ordering.

## 4. Combining the wave test with the R101 cut test

**Conditional selection theorem.** In the class above, restrict the rate to a function of density alone and impose three requirements.

1. The transformed spectral operator is nonnegative.
2. No incoming branch mixes into its opposite at any positive frequency.
3. In the original R101 phase basis the **whole** quadratic constraint has crossing rank at most one across two consecutive cuts $n,n+1$ with $n\ge1$, separately at each of at least three distinct positive frequencies. Use the same cuts at each frequency. All columns beyond each cut count.

Then **$q=0$, $g=1$ and $B=0$**, with the constant rate normalized as in section 1. Conversely this pair with $B=0$ has all three properties. The result concerns the R101 one-channel density family, the specified constraint normalization and a fixed basis. These requirements do real work. Positive volume corresponds to $P_x<0$ in R101, which motivates testing opposite branches. Keeping a single orientation throughout is an extra physical demand.

*Proof.* Sections 2 and 3 fix $B=S/2$. Put $t=k^2$, $w=g^2$, and denote the positive geometric scale called $B$ in R101 by $b_0$. In the phase representation multiply $C_B$ by $-b_0/4$. Its entries for row $i$ and column $j>i$ are

```math
i j\,y_{j-i}+v_{j-i}(t),\qquad
v_r(t)=U_r-\frac{b_0}{4}(B_r+t w_r).
```

Subscripts on functions indicate Fourier coefficients in the original angle $\theta$ with the sign convention for the upper triangle. Here $U$ is the scalar potential of the R101 transport square. The coordinate change and half-density factor in R101 leave multiplication operators as multiplication. Every two-by-two minor is a polynomial of degree at most two in $t$. Three frequencies make its vanishing an identity.

**If $q\ne0$**, divide each entry by $y_{j-i}=Yq^{j-i-1}$, $Y=-(1-q^2)/4$. These are separate row and column rescalings. Write $a_r=v_r/y_r=A_r+tD_r$. The determinant in rows $n,n-1$ and columns $n+1,n+2$ becomes

$$
n(n+1)(a_1+a_3-2a_2)-2a_1+a_2+a_1a_3-a_2^2.
$$

Subtracting the neighboring determinant forces $a_1+a_3=2a_2$. Hence $a_1a_3-a_2^2=-(a_1-a_2)^2$. The quadratic coefficient forces $D_1=D_2=D_3$. The linear coefficient is now $-D_1$, so all three vanish. In particular $w_1=0$.

The quadratic coefficient of every original minor is proportional to the corresponding minor of the multiplication matrix of $w$. If $w_j$ were its first nonzero positive harmonic, $j\ge2$, rows $n,n-1$ and columns $n+j-1,n+j$ would give determinant $-w_j^2$. Thus $w$ is constant, $g=1$ and $B=0$. But the R101 transport square has $U_r/y_r=7r^2/32+\text{affine}(r)$. Its second difference $7/16$ contradicts the required zero. This excludes every nonzero tail.

**If $q=0$**, $y=\sin^2(\theta/2)$, $y_1=-1/4$, and all $y_r$ with $r\ge2$ vanish. The adjacent minor becomes

$$
[n(n+1)y_1+v_1]v_3-v_2^2.
$$

The neighboring cut forces $v_3=0$, then $v_2=0$. The preceding first-nonzero-harmonic argument applied at each $t$ to indices $j\ge3$ gives $v_j=0$ for all $j\ge2$. Since $U$ already has only constant and first harmonics, both $w$ and $S$ must have only those harmonics. A density-dependent rate makes $w$ even in $\theta$. The common asymptotic value fixes $w=1+\lambda y$ with $\lambda>-1$. For $x=z$ this gives

$$
S=\frac{\lambda(2y-3y^2)}{1+\lambda y}
-\frac{5\lambda^2y^2(1-y)}{2(1+\lambda y)^2}.
$$

For nonzero $\lambda$ this rational function has a genuine double pole at $y=-1/\lambda$, since $\lambda=-1$ is excluded. It cannot equal an affine function of $y$ even on the physical interval. Thus $\lambda=0$. The converse follows from the tridiagonal R101 matrix and free propagation.

**Rates that distinguish the two sides.** The density-only restriction can also be dropped. At $q=0$ any surviving $w$ has the form $a+b\cos\theta+d\sin\theta$, with $a>\sqrt{b^2+d^2}$ by strict positivity. Since $`\partial_x=-2\sqrt{y}\,\partial_\theta`$, the Schwarzian in angle derivatives is

$$
S=\frac{2y w_{\theta\theta}+y_\theta w_\theta}{w}
-\frac{5y(w_\theta)^2}{2w^2}.
$$

For a nonconstant first harmonic, multiplying $w$ by $\xi=e^{i\theta}$ gives a quadratic with nonzero constant and discriminant $a^2-b^2-d^2>0$. Its two simple roots lie away from $\xi=0,1$ since $w$ tends to one at $\theta=0$. At either root $w_\theta\ne0$ and $y\ne0$. Thus $S$ has a double pole away from zero and infinity, impossible for a first harmonic. For $q\ne0$ the previous proof already applied to complex Fourier coefficients.

**Counterchecks.** Without transparency the bare choice at $q=0$ with $g^2=1+\lambda y$ satisfies both cut tests for every $\lambda>-1$ and has a nonnegative transformed operator. Without the cuts the transported ordering is transparent for every $q$ and every admissible $g$. The combined result therefore uses both branches of the argument. It does not derive either physical requirement from bounded observation.

The spectral requirement also has a concrete role. Take $q=0$, $g=1$ and $B=2y=2\mathrm{sech}^2 x$. Both cuts still pass. With $`D_*=\partial_x-\tanh x`$, the free operator is $`D_*^\dagger D_*-1`$ and the transformed operator is $`D_*D_*^\dagger-1`$. Thus $`D_* e^{-ikx}`$ gives a pure traveling asymptote on both ends for every $k>0$. Yet $`\mathrm{sech}\, x`$ is a bound state at $-1$. If negative levels are allowed one can keep transparency and the cuts while losing the conclusion that the scalar correction is the transported one.

## 5. A signed measurement that separates the bare models

Suppose the profile $F$ is calibrated independently. With $B=0$ the low-frequency phase of the reflected wave determines $c$ uniquely even when all reduced clock intervals coincide. Fix right incidence and free $x$ phases as above. Put $h=g^2-1$. The outgoing Green function gives the normalized scattering state

```math
w(x)=e^{-ikx}+\frac{ik}{2}\int e^{ik|x-v|}h(v)w(v)\,dv,\qquad
R(k)=\frac{ik}{2}\int e^{-ikv}h(v)w(v)\,dv.
```

For $`a_*=k\|h\|_1/2<1`$ contraction bounds $`\|w-e^{-ikx}\|_\infty\le a_* /(1-a_*)`$. Taking the real part of the integral and using $1-\cos(2kv)\le2k^2v^2$ gives

```math
\left|\frac{2\mathrm{Im}\,R(k)}{k}-M(c)\right|
\le \|h\|_1\frac{a_*}{1-a_*}+2k^2\int v^2|h(v)|\,dv,
\qquad M(c)=\int h\,dx=\int (uF^2-1/u)\,dz.
```

In particular the signed limit is $M(c)$. At fixed $F$,

```math
M'(c)=-\int y(F^2+u^{-2})\,dz\le-2(\inf F)^2<0.
```

Thus a bound $\epsilon$ on error in the inferred $M$ gives an inverse error at most $\epsilon/[2(\inf F)^2]$ when the estimated value is in range. A power detector alone discards the sign. An unknown phase offset of the apparatus must be calibrated. A finite translation of the origin multiplies $R$ by a phase tending to one and leaves this limit intact.

## 6. A finite test and its limitation

Choose $F=1$, so $s=z$ for **all** rows. Now $h$ has one sign and

$$
M(c)=-c\left[2+\int_{-1}^1\frac{dt}{1-c+ct^2}\right],\qquad t=\tanh z .
$$

With $L=\max(1,(1-c)^{-1})$, $|x|\le L|z|$ and $`|h|\,dx\le |c|(1+L)y\,dz`$. Thus $`\int x^2|h|\,dx\le 2L^2|c|(1+L)`$ by $y\le4e^{-2|z|}$. At $k=0.01$ the analytic errors in $`2\mathrm{Im}\,R/k`$ are below 0.361 and 0.159 for the two nonzero rows. This separates the three bare predictions at finite frequency before any numerical integration.

| $q$ | $c$ | $M$ bare | Bare $`2\mathrm{Im}\,R/k`$ at 0.01 | Bare reflected power at 0.25 | Power at 0.01 for $\mu=1/2$ |
|---:|---:|---:|---:|---:|---:|
| $-1/3$ | $-3$ | 8.28104 | 8.26505 | 0.44957 | 0.98571 |
| 0 | 0 | 0 | 0 | 0 | 0 |
| $1/3$ | 0.75 | −5.12760 | −5.12357 | 0.25983 | 0.96976 |

The transported control $\mu=1$ gives zero reflected power throughout. A stationary wave analogue could launch from the right through an independently characterized profile and read the reflected quadrature against the incoming reference. This tests the chosen wave equation. Applying it to the cosmological model would also require a physical way to prepare and compare both branches. The R103 latch supplies no such comparison.

**High-frequency check.** Even if the same coupling profile were available, the R103 dressed packet has asymptotic $k=\sqrt{D/\gamma}>10^{10}$ after absorbing its constant scale. For $F=1$ let $`W=\int |V_B|\,ds`$. Since $r=cy\tanh z/u$, $|\partial_s r|\le 2|c|Ly+2r^2$ and $`\int r^2\,ds\le4c^2L^2/15`$. For the three rows and $0\le\mu\le1$ this gives $W\le4|c|L+4c^2L^2/5\le19.2$. The initial unit wave obeys a Volterra equation with kernel $\sin(k(s-t))/k$, giving amplitude at most $\exp(W/k)$. Extracting its opposite exponential bounds $|\beta|\le W\exp(W/k)/(2k)$. Hence $|\beta|^2<10^{-18}$ throughout that band. The large effects in the table require a different probe.

Run **python check.py** with NumPy 2 or later. It checks the cut determinant on integer inputs and samples the Fourier tails of the counterexample. The code integrates the direct and transformed equations separately by fourth-order Runge–Kutta, compares two step sizes and domains, checks current conservation and the transparent phase, and integrates the bare trace numerically up to $k=8$. All tabulated wave values are simulations. The selection proof and bounds are analytic arguments here. They have not been formalized in Lean. No result selects a physical ordering from clock readings alone or proves that this homogeneous model extends to the local gravitational constraint.
