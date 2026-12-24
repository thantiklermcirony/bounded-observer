# What a nonzero detuning hides

[R97](../README.md) · [Sweep](../Sweep/README.md) · [Original clock](../../R96/Exchange/README.md) · [Finite aliases](../Alias/README.md) · [Code](check.py) · [Results](results.txt)

**At fixed nonzero detuning, two different waiting laws can give exactly the same occupation probability at every coupling and every strength.** Even finiteness of all moments allows this ambiguity. An exponential tail bound restores uniqueness from the four-setting cross ratio along a sequence. A phase-sensitive measurement offers a different way out. For the explicit pair below a single extra binary setting changes by more than one percentage point.

## 1. A sequence suffices with an exponential moment

Use [Sweep](../Sweep/README.md) notation. Fix $\delta>0$, four strengths $`0<x_0<x_1<x_2<x_3`$, one independent waiting law $T\ge0$ with $\Pr(T>0)>0$, and one unmonitored launch per query. Write $\phi(\omega)=\mathbb E\cos(\omega T)$. At $y=sx>0$ twice the population probability is

$$
f_\delta(y)=\frac{y}{\delta^2+y}[1-\phi(\sqrt{\delta^2+y})].
$$

**Theorem.** Suppose $\mathbb E e^{cT}<\infty$ for some $c>0$. If the defined cross ratio of the four values $f_\delta(sx_i)$ equals the cross ratio of the $x_i$ along any positive sequence $s\to0$, the law is an atom at zero mixed with one exponential. The exponential weight is positive and can be one. Conversely every such law passes at every scale. In particular **no bounded nontrivial waiting time** can pass the exact sequence test.

**Proof.** The cosine transform is analytic in $`|\mathrm{Im}\,\omega|<c`$, so $f_\delta$ is real analytic near zero and along the positive axis. Its linear coefficient is $A=[1-\phi(\delta)]/\delta^2$.

If $A=0$, then $\delta T$ is almost surely an integer multiple of $2\pi$. Hence $\phi(\delta+u)=\phi(u)$ and

$$
f_\delta(y)=\frac{\mathbb E T^2}{8\delta^4}y^3+O(y^4).
$$

The limiting cross ratio would be that of the cubed nodes. It differs from the required one. Indeed for $y^3$ on nodes $x_i$ the divided-difference defect $BJ-DE$ of Sweep is $`-\sum_{i<j}x_i x_j<0`$, by direct substitution. Thus $A>0$.

Choose $B$ so $`f_*(y)=Ay/(1+By)`$ agrees through order two. Here $B$ denotes a parameter, distinct from the middle divided difference in Sweep. If the first mismatch is $d y^m$, $m\ge3$, the third divided differences on $sx_i$ differ by

$$
d s^{m-3}\sum_{i_0+\cdots+i_3=m-3}\prod_j x_j^{i_j}+O(s^{m-2}).
$$

The coefficient sum is positive. This is the monomial identity in [Sweep §4](../Sweep/README.md). Yet the recursion there expresses the third difference as the product of the two second differences divided by the middle first difference. The second differences are bounded and differ by $O(s^{m-2})$, while both first differences tend to $A>0$ and differ by $O(s^{m-1})$. This contradicts the displayed leading term even along the assumed sequence.

Analyticity now gives $(1+By)f_\delta(y)=Ay$ locally and then for all $y>0$. A negative $B$ would produce a positive pole, and $B=0$ contradicts boundedness. Thus $B>0$. Substitute $\omega=\sqrt{\delta^2+y}$ and continue the cleared identity from $\omega>\delta$ to the whole real line,

$$
(1-B\delta^2+B\omega^2)[1-\phi(\omega)]=A\omega^2 .
$$

If $1-B\delta^2<0$ there is a positive root of the left factor. Equality to zero would contradict continuity of $\phi$ at zero. Hence $\lambda^2=1/B-\delta^2>0$ and

$$
\phi(\omega)=1-w+w\frac{\lambda^2}{\lambda^2+\omega^2},\qquad w=A/B.
$$

Averaging $\phi$ over $[0,R]$ and taking $R\to\infty$ gives $\Pr(T=0)=1-w$ by bounded convergence of the sinc kernel. Thus $`0<w\le1`$. Uniqueness of the characteristic function of the symmetrized law gives the claimed mixture with exponential rate $\lambda$. Conversely this mixture gives $f_\delta(y)=w y/(\lambda^2+\delta^2+y)$, which preserves cross ratios.

## 2. Exact failure with finite fourth moment

At positive detuning the occupation experiment sees only the cosine transform at frequencies $\omega>\delta$. The following construction changes precisely the missing part. Use $\mathrm{sinc}(t)=\sin(t)/t$ with value one at zero. On $t\ge0$ take

$$
q_0(t)=e^{-t},\qquad q_1(t)=e^{-t}+h(t),\qquad
h(t)=(t^2-a)\mathrm{sinc}^8(t),\qquad a=\frac{105}{302}.
$$

Both densities are strictly positive. Where $h<0$ one has $t<\sqrt a<3/5$ and $e^{-t}\ge1-t>2/5>a\ge |h|$. To verify mass and transform, let $U$ be the sum of eight independent variables uniform on $[-1,1]$. Its characteristic function is $\mathrm{sinc}^8(t)$. Its density is

```math
p(u)=\frac{1}{2^8\,7!}\sum_{j=0}^8(-1)^j\binom8j(u+8-2j)_+^7.
```

Indeed the volume of the simplex of eight nonnegative coordinates with sum at most $u+8$ is $`(u+8)_+^8/8!`$. Inclusion-exclusion for coordinates exceeding two, normalization and differentiation give the formula. Fourier inversion and two derivatives yield

```math
\int_0^\infty h(t)\cos(\omega t)\,dt
=\pi[-p''(\omega)-a p(\omega)] .
```

Here $p(0)=151/630$ and $p''(0)=-1/12$, so $a=-p''(0)/p(0)$ makes the added mass exactly zero. The shift at $\omega=4$ is $-22\pi/755$, whereas at every $|\omega|\ge8$ it is zero by support and continuity. Thus **all population data agree for every detuning at least 8**. The second and fourth moments change by $197\pi/3624$ and $615\pi/4832$, respectively. The tail of $h$ is $O(t^{-6})$, and on repeated subintervals where $|\sin t|\ge1/2$ it is bounded below by a positive multiple of $t^{-6}$. No positive exponential moment exists.

**Any positive frequency floor.** For $d>0$ let $b=d/8$. Replace $h(t)$ by $\epsilon b h(bt)$, where $`0<\epsilon<e^{-\sqrt a/b}/(ba)`$. The possible negative part lies below $\sqrt a/b$ and positivity follows there by this bound. The added mass remains zero and the transform vanishes at $|\omega|\ge d$. This keeps the comparison density $e^{-t}$ unchanged.

**Exact uniqueness can still be unstable.** Draw from $q_1$ and replace $T$ by $\min(T,R)$, $R\ge1$. This bounded law has every exponential moment. For any occupation setting the probability moves by at most the probability of changing the draw,

$$
\Pr(T>R)\le e^{-R}+\frac{1}{5R^5}.
$$

At $R=32$ every occupation probability above the floor is within $6\times10^{-9}$ of the exponential prediction, yet the cosine transform at 4 differs from the exponential by more than $0.09$. The latter follows because the transform moves by at most twice the tail bound. This concerns raw probabilities. Ratios of tiny differences can amplify such errors. The sequence theorem uses exact identities and imposes no common upper bound on the exponential moments across candidate laws.

## 3. Even all moments can be finite

Choose a real nonnegative even smooth probability density supported inside $[-d/2,d/2]$. Let $v(t)$ be its characteristic function. Repeated integration by parts gives decay faster than every power. Replace $\mathrm{sinc}^8(t)$ in $h$ by $v(t)^2$, and set

```math
a=\frac{\int_0^\infty t^2v(t)^2\,dt}{\int_0^\infty v(t)^2\,dt}.
```

The square is nonnegative and is the characteristic function of the sum of two such variables. The same differentiation argument keeps the perturbation invisible at $|\omega|\ge d$. Its negative part is compact, so a sufficiently small positive coefficient preserves strict positivity of the full density. All moments exist. The law differs from the exponential since $h(0)=-a$. A positive exponential moment would force the transforms agreeing on an interval to coincide everywhere, which is impossible.

Conversely, if exact comparisons hold for detunings tending to zero on a **common** small-scale interval and $0<\mathbb E T^2<\infty$, continuity gives the zero-detuning identity there after cross multiplication. The zero-detuning differences are nonzero for sufficiently small scales since $f_0(y)/y\to\mathbb E T^2/2$. [Sweep](../Sweep/README.md) then determines the mixture. The common interval is material to this argument.

## 4. What additional record would separate them?

**Measure a phase on fresh runs.** In the calibrated empty and normalized occupied-image basis, with the common offset removed, the angular-frequency Hamiltonian is

```math
H/\hbar=\begin{pmatrix}0&\sqrt y/2\\\sqrt y/2&\delta\end{pmatrix}.
```

Starting empty, put $\omega=\sqrt{\delta^2+y}$. Up to a common phase the two amplitudes are $\cos(\omega t/2)+i(\delta/\omega)\sin(\omega t/2)$ and $-i(\sqrt y/\omega)\sin(\omega t/2)$. The Pauli $Y$ observable, with upper-right entry $-i$, therefore gives

```math
\langle Y\rangle=-\frac{\sqrt y}{\omega}\,\mathbb E\sin(\omega T).
```

Calibrated occupation and $Y$ probabilities now determine $\mathbb E e^{i\omega T}$ on any open interval of sampled frequencies. This determines **any** nonnegative waiting law. The difference of two such characteristic functions is analytic in the upper half-plane and continuous on its boundary by bounded convergence. If it vanishes on an open real interval, Schwarz reflection across that interval continues it by zero boundary values, and the identity theorem forces equality throughout. Characteristic function uniqueness finishes the argument. This is exact identification, with no stability guarantee for analytic continuation.

**One setting suffices for the explicit pair.** For $\omega>8$ multiply $h$ by $e^{-\epsilon t}$, insert $\mathrm{sinc}^8(t)=\mathbb E e^{-itU}$ and integrate first in $t$. With $z=\epsilon-i(\omega-U)$ the complex integral is $\mathbb E[2/z^3-a/z]$. As $\epsilon\downarrow0$, integrability of $h$ and $\omega-U\ge\omega-8>0$ justify both limits. Taking the imaginary part gives

```math
\int_0^\infty h(t)\sin(\omega t)\,dt
=-\mathbb E\left[\frac{2}{(\omega-U)^3}+\frac{a}{\omega-U}\right]
\le-\frac{2}{\omega^3}-\frac a\omega
```

by convexity and $\mathbb E U=0$. At $\delta=8,\ y=36,\ \omega=10$, the probability of the $+1$ outcome rises by at least

$$
L=\frac3{10}\left(\frac{2}{10^3}+\frac{a}{10}\right)
=\frac{1041}{94375}>0.011.
$$

A threshold halfway between the baseline and baseline plus $L$ has error at most $\exp(-nL^2/2)$ for either law by one-sided Hoeffding. Thus 75,699 independent trials suffice for error below 1% in this ideal binary decision. This requires a trusted phase reference, known coupling and detuning, an accessible coherent probe of the image direction, and the same trigger in both measurement choices. A population bit alone cannot implement it.

## 5. How much phase information is enough?

Suppose the exact cosine transform is already known for **all** $\omega>d>0$. This is stronger than knowing cross ratios. There is a sharp distinction between a finite set of extra records and certain infinite sequences.

**No finite list works for all laws.** Prescribe any $N$ additional bounded real functions $b_j(t)$ whose averages are to be recorded. These include specified phase settings and binary readouts with fixed conditional probabilities given $T=t$. In §3 replace $t^2-a$ by a real polynomial $P(t^2)$ of degree at most $N+1$ in $t^2$. Require

```math
\int_0^\infty P(t^2)v(t)^2 b_j(t)\,dt=0,\qquad 0\le j\le N,\quad b_0=1 .
```

There are $N+2$ coefficients and only $N+1$ homogeneous linear constraints. Take a nonzero solution and choose its leading sign positive. The perturbation has compact negative part and is nonzero since $v(0)=1$. Multiplication by a polynomial differentiates the compactly supported transform and cannot enlarge its support. Adding a small positive multiple to $e^{-t}$ therefore preserves all the prescribed statistics, all population probabilities above the floor and finiteness of every moment. This result concerns fixed one-stop statistics. It does not say that joint measurements on multiple stops obey the same linear constraints.

**A sequence of phase readings tending to infinity works in principle.** Let $\nu$ be the difference of two candidate waiting laws. Its cosine transform $C$ is continuous and supported on $[-d,d]$. By Fourier inversion the symmetrized measure has a density, since $C$ is integrable. Thus $\nu$ has no atom at zero, and on $t>0$ its density is twice the symmetrized density,

```math
\frac1\pi\int_{-d}^d C(u)e^{-iut}\,du .
```

For $`\mathrm{Im}\,z>0`$ integrate this against $e^{izt}$ and use absolute convergence to obtain

```math
\int_0^\infty e^{izt}\,d\nu(t)=\frac{i}{\pi}\int_{-d}^d\frac{C(u)}{z-u}\,du.
```

The identity extends to real $z>d$ by continuity. The right side is analytic in $1/z$ at zero. Equality of the sine data on any sequence $z_n\to+\infty$ makes the whole difference vanish there, so the identity theorem forces equality on an open interval. The uniqueness argument in §4 finishes the proof. This relies on exact agreement and full cosine data outside the missing band. Recovery from finite precision data remains a separate question.

Run **python -B check.py** with the Python standard library. The replay checks rational identities and the lower bound exactly, then compares independent numerical integrals. The transform and all-scale conclusions are analytic arguments.
