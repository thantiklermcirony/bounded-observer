# How far from the origin must an interaction reach?

[R85 overview](../README.md) · [Run the checks](../Checks.md)

[R84 pair rule](../../R84/Pair/README.md) · [R82 crossing convention](../../R82/Cross/README.md) · [Replay](check.py) · [Results](results.txt)

Give the endpoint as many internal levels as desired, while keeping a single free incoming channel, a nonnegative Hamiltonian and the R84 triplet reflection fixed at one. **A contact confined to the origin cannot match both the value and the local slope of the rapidity exchange law at even one positive momentum.** Moving the interaction a finite distance outward changes this conclusion. A single positive barrier suffices for a local match, and the same barrier can fail badly at the next momentum.

The statement concerns the indicated Schrödinger realization. The target comes from different kinematics. Throughout, $E=k^2$ is twice the R84 Schrödinger energy, with the bottom of the open continuum at zero. Derivatives with respect to $k$ are phase slopes. A physical time delay requires the appropriate energy conversion.

## Which contacts does the formula cover?

Take a nonnegative self-adjoint operator on $L^2(0,\infty)\oplus\mathbb C^n$ acting on every smooth compactly supported interior test vector $(v,0)$ as $(-v'',0)$. The second summand has positive Hilbert norm and finite dimension. This is our precise meaning of a stable point contact. In particular **nonnegative relative to the open threshold** is stronger than a finite lower bound. A Robin slope $-b$ with $b>0$ gives a self-adjoint operator bounded below, yet $e^{-br}$ has eigenvalue $-b^2$ and violates the hypothesis.

Except for a fixed Dirichlet endpoint, elimination of the internal coordinates gives $f'(0)=\beta(E)f(0)$ with

$$
\beta(E)=b-dE-\sum_j\frac{c_j E}{t_j-E},\qquad b,d,c_j\ge0,\quad t_j>0.
$$

Here $b=\beta(0)$, sometimes denoted $\beta_0$. The rational boundary-function structure is established mathematics. Compare [Guliyev, §2](https://arxiv.org/pdf/2001.00061#page=5) for a finite-interval formulation. The signs below use the derivative in the direction of increasing $r$. We derive the extra threshold restrictions explicitly.

**Why this covers all operators in the stated class.** Let $Q$ be the associated closed form, using the [nonnegative form representation theorem](https://arxiv.org/pdf/1707.05073#page=1). For any form vector $(f,z)$, Cauchy–Schwarz gives

```math
|\langle f,-v''\rangle|\le \sqrt{Q(f,z)}\,\|v'\|_2.
```

Representing this bounded functional of $v'$ by an $L^2$ function shows that the distributional derivative $f'$ equals an $L^2$ function plus a constant. The constant must vanish. Its integral would grow linearly, while an integral of an $L^2$ function grows at most as the square root of distance and $f$ is square-integrable. Thus $f\in H^1$. The form contains $H^1_0\oplus0$ by closure of the test functions. Its pairing with that subspace is the ordinary derivative pairing by integration by parts and continuity. Consequently the domain restrictions and $`Q-\|f'\|_2^2`$ depend only on the allowed finite-dimensional trace data $(x,z)$ with $x=f(0)$.

If $x$ is always zero the reflection is $-1$. Otherwise the allowed data have $z=wx+y$, where $y$ varies freely in a subspace $W$ and $w\perp W$ by choosing the shortest representative at $x=1$. The internal norm contributes $`d|x|^2+\|y\|^2`$ with $`d=\|w\|^2`$. The remaining energy is a Hermitian form

```math
Q(f,z)=\|f'\|_2^2+
\begin{pmatrix}x\\y\end{pmatrix}^{\!*}
\begin{pmatrix}a&g^*\\g&C\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
```

The matrix is positive semidefinite. Indeed, one can extend any trace $x$ by a linear tail decaying to zero over length $L$ at derivative cost $|x|^2/L$. Sending $L$ to infinity leaves the boundary form nonnegative.

Stationarity of $`Q-E\|\cdot\|^2`$ gives $(C-E)y=-gx$ and $`f'(0)=(a-dE)x+g^*y`$. Positivity forces $C\ge0$ and $g\perp\ker C$. A coupled null direction would give a linear term of arbitrary sign with no quadratic penalty. For the distinct positive eigenvalues $t_j$ with spectral projections $P_j$, set $`c_j=\|P_jg\|^2/t_j`$. Elimination then gives

```math
a-dE-\sum_j\frac{\|P_jg\|^2}{t_j-E}
= b-dE-\sum_j\frac{c_j E}{t_j-E},\qquad b=a-\sum_j c_j\ge0.
```

The last inequality follows by minimizing the boundary form over $y$. Isolated zero modes and any directions orthogonal to the coupled vector at a given eigenvalue are invisible to the lead. At a coupled eigenvalue the internal equation forces $x=0$, so the reflected wave has amplitude $-1$ there. At $b=0$, the constant zero-energy lead solution is outside $L^2$.

**Conversely**, each formula above has a realization. Add $`b|x|^2+\sum_j t_j|y_j+\sqrt{c_j/t_j}\,x|^2`$ to the derivative energy, with norm contributions $\sum_j|y_j|^2$ and, when $d>0$, an attached coordinate constrained to $`\sqrt d\,x`$. This form is closed by continuity of the trace on $H^1$. The trace constraint leaves a dense set in the Hilbert norm because a prescribed boundary value can be added on a segment of arbitrarily small length. The $d$ term can spoil the R84 high-momentum normalization. Allowing it strengthens the exclusion.

## A local slope test

For an incoming wave $e^{-ikr}$ and outgoing wave $q e^{ikr}$, with the other spin channel fixed at one, define

$$
q=\frac{k-i\beta}{k+i\beta}=e^{i\theta},\qquad
p=\frac{|1-q|^2}{4}=\frac{\beta^2}{E+\beta^2}.
$$

Primes on $\beta$ mean energy derivatives. Direct differentiation gives

$$
-\beta'=d+\sum_j\frac{c_j t_j}{(t_j-E)^2}\ge0,\qquad
\beta-E\beta'=b+\sum_j\frac{c_j E^2}{(t_j-E)^2}\ge0 .
$$

Together these imply $\beta-2E\beta'\ge|\beta|$. Thus

$$
\boxed{\quad k\frac{d\theta}{dk}
=\frac{2k(\beta-2E\beta')}{E+\beta^2}
\ge |\sin\theta|,\qquad
E\left|\frac{dp}{dE}\right|\ge p(1-p).\quad}
$$

The second inequality follows from $p=(1-\cos\theta)/2$. At a pole $t_j$ with $c_j>0$, the phase derivative has finite limit $4/c_j$ and $p=1$. At $\beta=0$ one has $p=0$. Neither extreme agrees with the target at a finite positive momentum.

Write $u=2\mathrm{arsinh}(k/\mu)$, $F=cu$ with $c,\mu>0$. The signed target is

```math
q_*=\frac{F+i}{F-i},\qquad p_*=\frac1{1+F^2},\qquad
\frac{d\theta_*}{dk}=-\frac{2F'}{1+F^2}.
```

Here $F'=dF/dk$. The [specified R82 crossing law](../../R82/Cross/README.md) fixes $c=1/\pi$ and this sign, **opposite** the phase of the positive constant Robin model. R84's example $`p_*(1)=4/13`$ at $\mu=4/3$ instead uses the freely fitted $c=3/(2\log4)$. It illustrates a scaling test without imposing that crossing normalization.

For either sign of the phase, $`0<kF'<F`$ by strict concavity of $\mathrm{arsinh}$ on positive arguments and $F(0)=0$. Hence $`|k\,d\theta_*/dk|<|\sin\theta_*|`$ and $`E|dp_*/dE|<p_*(1-p_*)`$. Even discarding the sign and observing only the rate leaves a strict slope gap. Exact equality of values at isolated points alone makes no assertion about slopes.

## A lower bound on the range

Suppose the singlet interaction lies inside $[0,R]$ with a free exterior. Use the same nonnegative form hypothesis, with kinetic energy on the exterior and an energy-independent interior including the boundary. At a regular energy let $Y_E$ be the stationary interior solution with value one at the cut. Write $\beta_R$ for its outgoing logarithmic derivative, including any barrier at the cut. Stationarity gives

```math
\beta_R=Q_{\rm in}(Y_E)-E\|Y_E\|^2,\qquad
\frac{d\beta_R}{dE}=-\|Y_E\|^2.
```

The terms from differentiating $Y_E$ cancel because its variation has zero boundary trace. The long-tail argument gives $Q_{\rm in}\ge0$. This applies when the normalized interior solution exists and varies differentiably. For regular finite intervals isolated poles are covered by continuity of the reflected amplitude. The phase referred to the cut is $\theta+2kR$. Repeating the slope argument yields

```math
k\,d\theta/dk+2kR\ge |\sin(\theta+2kR)|.
```

For historical context see [Wigner's range bound](https://journals.aps.org/pr/abstract/10.1103/PhysRev.98.145). The absolute value here uses nonnegativity relative to threshold in addition to the norm identity.

For the signed target at a chosen $k$, put $a=\arctan(1/F)$, $g=kF'/(1+F^2)$ and $x=kR$. Then

$$
x-g\ge \tfrac12|\sin(2a+2x)|.
$$

Equality has a unique root $x_0$ between $g$ and $\arctan F$. Indeed $`0<g<F/(1+F^2)<\arctan F`$. The left side minus the right side is strictly increasing, since its derivative is nonnegative wherever defined and positive except at isolated points. Its signs at these two endpoints are opposite. A match of amplitude and slope requires $R\ge x_0/k$. Both endpoint bounds divided by $k$ tend to $2c/\mu$ at threshold.

In a class allowing a lead truncated at $R=x_0/k$ the bound is attained. Attach an endpoint mass $d=\tan(a+x_0)/k$ with $\beta_R(E)=-dE$. At the design momentum the phase is $-2x_0+2\arctan(dk)=2a$ and its derivative is $-2R+2d/(1+d^2k^2)=-2g/k$. This example loses the high-momentum limit $q\to1$. The bound need not be sharp with that additional constraint.

## A positive shell with the original high-momentum limit

Keep the whole half-line. Put a Neumann boundary at zero and add $h|f(R)|^2$ to the singlet energy with $h>0$. This is a single repulsive delta shell. Its interior wave is proportional to $\cos(kr)$, with derivative jump $h f(R)$ at the shell. Thus $\beta_R=h-k\tan(kR)$ and

$$
q=e^{-2ix}\frac{k\cos x-i(h\cos x-k\sin x)}{k\cos x+i(h\cos x-k\sin x)},\qquad x=kR.
$$

The leading free factors cancel at large $k$, giving $q\to1$. For the design momentum choose $x\in(\arctan F,\pi/2)$ and $h/k=\tan x-\tan(x+a)>0$. This sets $`q=q_*`$. Differentiating with the **physical** $R,h$ held fixed gives

$$
\frac{k}{2}\frac{d\theta}{dk}
=-x+(x\sec^2x+h/k)\cos^2(x+a).
$$

Across this family the expression varies continuously from $-\arctan F$ to $+\infty$, so it equals $-g$ somewhere. Each design matches the value and slope at one prescribed momentum. The [numerical replay](results.txt) solves for the shell by bisection and independently differentiates its complex amplitude. Here $k=1$ and $\mu=4/3$.

| Target | Lower bound on $R$ | Shell $R$ | Shell $h$ | Shell $p(2.5)$ | Target $`p_*(2.5)`$ |
|---|---:|---:|---:|---:|---:|
| Crossing scale | 0.367607 | 0.658126 | 4.814719 | 0.000087 | 0.562151 |
| R84 free scale | 0.682269 | 1.205762 | 7.027064 | 0.806729 | 0.100000 |

## Even the probability curve rules out a finite regular interaction

A finite stack of free segments and energy-independent delta shells has transfer matrices entire in $k$, using the removable value of $\sin(kL)/k$ at zero. Their reflection ratios are meromorphic in $k$. The same conclusion holds for a bounded potential on a finite interval by iterating its first-order initial-value integral equation. On compact sets of $k$, the order-$`n`$ contribution is bounded by $(C R)^n/n!$ for a uniform matrix bound $C$. A finite rational endpoint adds only meromorphic factors.

Here both elastic spin channels may vary. Let $q$ be their meromorphic ratio with $|q|=1$ on the positive real axis. The observed probability there has a meromorphic extension $p=(2-q-1/q)/4$. If it equalled $`p_*`$ throughout any open positive interval, analytic continuation would give

$$
1/p-1=4c^2\mathrm{arsinh}^2(k/\mu).
$$

Approach $k=i\mu$ from below along the imaginary axis, where $\mathrm{arsinh}(iy/\mu)=i\arcsin(y/\mu)$ for $`0<y<\mu`$. The right side has finite limit $-\pi^2c^2$ but its derivative diverges. A meromorphic function at $i\mu$ with that finite limit would be regular with finite derivative. This proves the exclusion even for **unsigned** data on an open interval. A finite list of readings cannot establish the hypothesis.

**Two checks beyond compact support.** Consider a real integrable potential $V$ on the whole half-line with a finite Robin constant. Compare the [half-line high-energy analysis of Aktosun and Weder](https://arxiv.org/abs/1206.2986). For an outgoing solution $e^{ikr}m(k,r)$ the integral equation reads

```math
m(k,r)=1+\int_r^\infty
\frac{e^{2ik(s-r)}-1}{2ik}V(s)m(k,s)\,ds.
```

* If $`\int_0^\infty e^{A s}|V(s)|\,ds<\infty`$ for some $A>2\mu$, then both incoming and outgoing solutions at the boundary and their spatial derivatives are analytic for $`|\mathrm{Im}\,k|<A/2`$. On compact subsets, the kernel and its $r$ derivative are bounded by $C e^{A s}$, with the singularity at $k=0$ removable. The ordered iterates converge by the exponential series with the weighted integral in its exponent. The reflected ratio obtained from the two boundary values is meromorphic in this strip. The same branch obstruction applies.
* On the real axis for an arbitrary integrable $V$, the kernel is bounded by $1/k$ for $k>0$. Iteration gives $m(\pm k,0)=1+O(1/k)$ and $\partial_r m(\pm k,0)=O(1)$ by differentiating the kernel. Thus a fixed Robin boundary gives reflection $1+O(1/k)$. With two such channels, or one and a constant unit reference, the ratio tends to one at this rate and $p=O(1/k^2)$. The target probability falls as $1/[4c^2\log^2(2k/\mu)]$, precluding a match at **all** large momenta.

These restrictions concern exact curves in the stated operator classes. They leave open finite-precision approximations, singular interactions, continua of internal modes and relativistic field dynamics.

Run **python -B check.py** with ordinary Python 3 and assertions enabled. The rational checks are exact. The range examples use floating-point arithmetic. The form reduction, analytic continuation and existence arguments above are written proofs. No observed scattering data enter the calculation.
