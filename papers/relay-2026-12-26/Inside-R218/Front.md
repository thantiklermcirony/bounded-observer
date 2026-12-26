# Two wave speeds from one field

**Daniel John Murray · The Bounded Observer · R218 · Analytical draft for review**

A source pushes the slower field. A receiver measures only that same field. Can any record arrive sooner than a wave crossing the distance at its usual speed? In this pair of coupled equations the answer is yes. The first response is weak. Its onset is cubic in the time since the faster front arrived. In ideal data its shape even discloses the mass term of the field that nobody directly reads.

## 1 · A finite lower bound between the fronts

Work in a fixed lab chart with three spatial coordinates, constant isotropic speeds $`0<a<b`$ and the linear equation

```math
 \partial_t^2\phi-C^2\Delta\phi+M\phi=J,\qquad
 C=\mathrm{diag}(a,b),\qquad
 M=\begin{pmatrix}\mu_s&-g\\-g&\mu_f\end{pmatrix}>0 .
```

Write $G_{ss}$ for the retarded slow output from a unit slow impulse at the origin, with no prior field. Put $r=|x|>0$, $Q=b^2-a^2$, $\mu=\max(\mu_s,\mu_f)$. The test requires $g\ne0$. For $`r/b<t<r/a`$ define

$$
 d=t^2-r^2/b^2,\qquad
 L=\frac{g^2 b^2 (t-r/b)^3}{24\pi Q^2r}.
$$

**Theorem.** Before $r/b$ the response vanishes. Between the fronts whenever $\mu d<8$,

$$
 \boxed{\quad (1-\mu d/8)L\ \le\ G_{ss}(t,r)\ \le\ L .\quad} \tag{1}
$$

For the specific speeds one and two, diagonal coefficients two and $g=1$, put $v=r/t$. Then $L=t^2(2-v)^3/(432\pi v)$. For $`0<t\le1`$ and $`1<v<2`$ the lower factor is at least $13/16$. On the closed range $`1<v_0\le v\le v_1<2`$ and $`0<t_0\le t\le1`$ this supplies the uniform lower bound

```math
 m_*=\frac{13 t_0^2 (2-v_1)^3}{6912\pi v_1}>0 .
```

Take nonnegative smooth source and receiver weights $j,w$, both of integral one, with **all** receiver-minus-source event differences in that range. This holds for small finite supports around any strictly interior pair. The averaged response to $J=(\pm q j,0)$ differs by at least $`2q m_*`$ for $q>0$, by integrating (1) against $j$ and $w$. The source can be switched off before readout. Each such fixed source has finite energy cost. In fact, for total field energy $E=\frac12\int(|\partial_t\phi|^2+|C\nabla\phi|^2+\phi^TM\phi)$, multiplication by $\partial_t\phi$ gives $`\sqrt{2E(t)}\le q\int_{-\infty}^t\|j(s,\cdot)\|_2\,ds`$. One can regularize the square root at zero to integrate the inequality. Approaching a point impulse with fixed integral can destroy this uniform cost bound.

## 2 · How the conversions enter

Take the Laplace transform in time with real parameter $p$ large and the spatial Fourier transform with derivative $ik$. Put

$$
 A=p^2+a^2|k|^2+\mu_s,\qquad B=p^2+b^2|k|^2+\mu_f .
$$

The slow diagonal entry of the inverse is

$$
 \frac{B}{AB-g^2}
 =\frac{1}{A}+\sum_{m\ge1}\frac{g^{2m}}{A^{m+1}B^m}.
$$

The first term has support in $r\le at$. The term indexed by $m$ visits the faster field $m$ times and returns each time. The two factors of $g$ in the first visit are forced by having a slow input and a slow output.

Here is an explicit inversion. For $c>0$ the massless retarded wave kernel is $W_c=\delta(t-r/c)/(4\pi c^2 r)$. Spatial Fourier transformation on the sphere gives $\sin(c|k|t)/(c|k|)$ for $t>0$, zero for $t<0$. Thus it transforms to $(p^2+c^2|k|^2)^{-1}$. Integer powers $n\ge2$ invert to

$$
 R_{n,c}=\frac{\mathbf1_{t>r/c}(t^2-r^2/c^2)^{n-2}}
 {2^{2n-1}\pi c^3(n-1)!(n-2)!}.
$$

Indeed the wave operator sends $R_{2,c}$ to $W_c$ by differentiating the step. For $D=t^2-r^2/c^2$ and integer $j\ge1$ it sends the retarded $D^j$ inside the cone, extended by zero, to $4j(j+1)D^{j-1}$ with the same support restriction. This follows by radial differentiation, including the vanishing boundary factor $D\delta(D)=0$. No term at the vertex occurs since the initial spatial integrals against smooth tests are $O(t^{2j+3})$ with first derivatives $O(t^{2j+2})$, also for $j=0$. These recurrences prove the power formula.

Adding a mass coefficient $\eta$ inside the denominator to power $n\ge2$ multiplies this kernel by

```math
 H_n(D,\eta)=\sum_{\ell=0}^\infty
 \frac{(-\eta D/4)^\ell}{\ell!\,(n-1)_\ell},
 \qquad (z)_\ell=z(z+1)\cdots(z+\ell-1),\quad (z)_0=1 ,
```

by expanding in $\eta$ and using $R_{n+\ell,c}$. The $n=1$ massive kernel follows from the same expansion starting at $W_c$. Every term retains the original cone support.

For each $m\ge1$ the product $A^{-m-1}B^{-m}$ is the average of $[(1-u)A+uB]^{-2m-1}$ with density

```math
 \frac{(2m)!}{m!(m-1)!}(1-u)^m u^{m-1},\qquad 0<u<1 .
```

This follows by multiplying the integrals of $s^m e^{-As}/m!$ and $z^{m-1}e^{-Bz}/(m-1)!$, then integrating over $s+z$ at fixed $u=z/(s+z)$. Define

$$
 c^2=a^2+Qu,\qquad \eta=(1-u)\mu_s+u\mu_f,\qquad D=t^2-r^2/c^2 .
$$

Consequently the exact contribution of all visits to $G_{ss}$ is the sum over $m\ge1$ of

```math
 \int_{0<u<1,\ t>r/c}
 \underbrace{\frac{g^{2m}(1-u)^m u^{m-1}D^{2m-1}}
 {2^{4m+1}\pi m!(m-1)!(2m-1)!\,c^3}}_{P_m}
 H_{2m+1}(D,\eta)\,du . \tag{2}
```

All the inversions can first be performed with $p^2>\mu+|g|$. The massless kernels are positive and their integrals over space and time weighted by $e^{-pt}$ are $p^{-2n}$. Summing absolute mass expansions at power $n$ costs at most $(p^2-\mu)^{-n}$. The remaining sum over visits is geometric after integration against the probability densities. This justifies the transform operations and inversion by uniqueness. At bounded times (2) converges locally uniformly since $D\le t^2$, the factorials in $P_m$ dominate fixed exponential growth and $|H_{2m+1}|\le \exp(\mu t^2/8)$. In particular every visit contributes a continuous function across both fronts for $r>0$.

In the range of (1), $`0<D\le d`$ on the integration domain. Write $\lambda=\min(\mu_s,\mu_f)>0$. The alternating terms in $H_{2m+1}$ decrease in magnitude from the start, so

$$
 1-\mu d/(8m)\le H_{2m+1}\le1,\qquad
 H_3\le1-\eta D/8+(\eta D)^2/192\le1-\lambda D/12 .
$$

The extra visits cost less than this last decrease. Indeed

$$
 \frac{P_{m+1}}{P_m}
 =\frac{g^2u(1-u)D^2}{16m(m+1)(2m)(2m+1)}
 \le R_D=\frac{g^2 D^2}{768}.
$$

Positive definiteness implies $g^2<\lambda\mu\le\mu^2$, so $R_D<1/12$ and $R_D/(1-R_D)\le\lambda D/88$. Thus (2), summed over all visits, lies between $`(1-\mu d/8)\int P_1\,du`$ and $`\int P_1\,du`$. With $v=r/t$ and $u=(c^2-a^2)/Q$,

```math
 \int P_1\,du
 =\frac{g^2t^2}{16\pi Q^2}
 \int_v^b (b^2-c^2)(1-v^2/c^2)\frac{dc}{c^2}
 =\frac{g^2 t^2(b-v)^3}{24\pi Q^2 b v}=L .
```

The antiderivative inside the constant factor is $-(b^2+v^2)/c-c+b^2v^2/(3c^3)$. This proves (1).

## 3 · A second inversion at a fixed distance

The first method shows that the early signal survives finite averaging. A second method shows what information an ideal trace contains at a known fixed $r>0$. Write $z=1/p$ and

```math
 N(z)=C^{-1}(I+z^2M)C^{-1}=\begin{pmatrix}X&Z\\ Z&Y\end{pmatrix}.
```

Factor $C$ on both sides of the transformed operator to obtain $|k|^2 I+p^2 N(z)$ between them. For a scalar $\omega>0$ the inverse spatial transform of $(|k|^2+\omega^2)^{-1}$ is $e^{-\omega r}/(4\pi r)$. Direct radial differentiation gives the homogeneous equation off the origin and integrating the inward derivative on a shrinking sphere gives unit source strength. Diagonalizing $N$ therefore gives the exact time Laplace transform

$$
 \widetilde G_{ss}(p,r)=
 \frac{1}{4\pi a^2r}
 \sum_{j=s,f} W_j(z)\exp(-pr\sqrt{\lambda_j(z)}).
$$

Here $\lambda_{s,f}=(X+Y\pm\sqrt{(X-Y)^2+4Z^2})/2$ in that order, $W_f=(\lambda_s-X)/(\lambda_s-\lambda_f)$, $W_s=1-W_f$. These weights are the slow diagonal entries of the spectral projectors. They differ from the retarded wave kernels $W_c$ above. The eigenvalues start at $1/a^2$ and $1/b^2$ respectively. Each eigenvalue, positive square root and projector entry has an even analytic expansion near $z=0$ because the eigenvalues there are distinct and positive.

Write $c_s=a,c_f=b$, $\tau_j=t-r/c_j$. Define the coefficients $h_{j,n}$ by

```math
 W_j(z)\exp\!\left[-r\,\frac{\sqrt{\lambda_j(z)}-1/c_j}{z}\right]
 =\sum_{n=0}^\infty h_{j,n} z^n.
```

The exponent has a removable singularity at zero. Factoring out $\exp(-pr/c_j)$ in the Laplace transform now gives the exact time trace

$$
 G_{ss}(t,r)=\frac{1}{4\pi a^2r}
 \sum_{j=s,f}\left[
 h_{j,0}\delta(\tau_j)+
 \mathbf1_{\tau_j>0}\sum_{n\ge1}
 \frac{h_{j,n}\tau_j^{n-1}}{(n-1)!}\right]. \tag{3}
$$

Indeed the analytic coefficients have at most geometric growth for fixed $r$. Each regular part defines an entire function of elapsed time, bounded on the positive axis by a fixed exponential. Termwise transformation for large real $p$ recovers the resolvent. This proves (3) by uniqueness and justifies taking one-sided limits.

Since $Z=-gz^2/(ab)$ and $X-Y=Q/(a^2b^2)+O(z^2)$,

$$
 W_f(z)=\frac{g^2a^2b^2}{Q^2}z^4+O(z^6),\qquad
 \sqrt{\lambda_j(z)}=\frac{1}{c_j}+\frac{\mu_j z^2}{2c_j}+O(z^4).
$$

The fast atom vanishes. Its first two regular coefficients arise at $n=4,5$ with $h_{f,5}/h_{f,4}=-r\mu_f/(2b)$. Hence, at fixed $r$, as $\tau_f\downarrow0$,

$$
 \boxed{\quad G_{ss}=L\left(1-\frac{r\mu_f}{8b}\tau_f+O(\tau_f^2)\right)
 =L\left(1-\frac{\mu_f d}{16}+O(d^2)\right) .\quad} \tag{4}
$$

For the slow component $h_{s,0}=1$ and $h_{s,1}=-r\mu_s/(2a)$. Removing the atom, the regular trace jumps at $t=r/a$ by $-\mu_s/(8\pi a^3)$. The fast contribution is analytic through this second arrival.

## 4 · What a single ideal trace identifies

**Inverse theorem.** In the stated positive definite class with distinct ordered speeds and nonzero coupling, an exact calibrated slow impulse response at one known distance, with known emission time, identifies $(a,b,\mu_s,\mu_f,|g|)$.

| Feature of the trace | Parameter determined |
| --- | --- |
| First support at $t_f$ | $b=r/t_f$ by (1) |
| Unique atom at $t_s$ | $a=r/t_s$ by (3) |
| Cubic onset coefficient $K=\lim_{\tau_f\downarrow0}G_{ss}/\tau_f^3$ | $g^2=24\pi Q^2rK/b^2$ |
| Next coefficient | $\mu_f=16\lim_{d\downarrow0}(1-G_{ss}/L)/d$ |
| Jump $`J_*`$ of regular part at $t_s$ | $`\mu_s=-8\pi a^3 J_*`$ |

Reversing the orientation of the hidden component sends $g$ to $-g$ and leaves the observed trace unchanged. This is the entire ambiguity within this class. If $g=0$, both the speed and mass of the other field disappear from the observed channel. If $a=b$, the two onsets coincide and the argument is inapplicable.

## 5 · Replacing the ideal impulse by one finite pulse

One can go beyond an ideal distributional trace if a compact range of possible models is specified in advance. Take $\theta=(a,b,\mu_s,\mu_f,|g|)$ in a nonempty compact subset $K$ of the open class in §4. In particular $b-a$ and $|g|$ have strictly positive lower bounds. Fix units for these parameters. Fix any receiving point $`x_*`$ with $`r_*=|x_*|>0`$, any small open ball around it disjoint from the origin, and a bounded open time interval containing both arrivals for every $\theta\in K$ with positive margin and separated from emission time zero.

**Finite observation theorem.** There exists a single smooth nonnegative slow source pulse $j$ of integral one in a small neighbourhood of emission and a finite list of smooth nonnegative averaging weights $w_i$ of integral one in the specified receiver region. With $`y_i(\theta)=\int w_i(G_{ss,\theta}*j)`$, there are constants $`0<c_0\le C_0<\infty`$ such that

```math
 c_0\|\theta-\theta'\|\le \max_i|y_i(\theta)-y_i(\theta')|
 \le C_0\|\theta-\theta'\|\quad(\theta,\theta'\in K). \tag{5}
```

The pulse and weights are fixed before the unknown parameters are supplied. The weights represent calibrated linear measurements of the same field history.

**Proof.** First consider the ideal trace at $`r_*`$. Its dependence on the parameters is continuously differentiable against smooth compactly supported time tests. In (3) one can integrate against the test shifted by $`r_*/c_j`$ on fixed elapsed times. The coefficient series and their first parameter derivatives converge locally uniformly after division by the factorials. Indeed the analytic expansions in $z$ admit a common positive radius on a small closed parameter neighbourhood with $r$ also varying near $`r_*`$. A smaller circle bounds the coefficients and their parameter derivatives geometrically by the power series coefficient formula.

The differential is injective. Suppose a parameter variation leaves zero distributional first variation.

1. At $`r_*/a`$ the coefficient of the differentiated delta forces the variation of $a$ to vanish. No shifted regular term produces a differentiated delta.
2. Just after $`r_*/b`$, variation of the cubic onset with moving arrival produces an order-two term with coefficient $`3K_*r_*\delta b/b^2`$, where $`K_*>0`$ is the onset coefficient. This forces $\delta b=0$.
3. With both speeds fixed, the cubic and quartic terms successively force $\delta |g|=0$ and $\delta\mu_f=0$ by (4).
4. The jump of the remaining variation at the slow arrival forces $\delta\mu_s=0$.

The same injectivity holds in the stated open receiver ball for space-time distributions. Pairing first against a time test gives a continuous function of the receiving position. A nonzero value at $`x_*`$ persists in a neighbourhood. This observation also carries the global injectivity of §4 to that ball.

Now form the compact set of triples $(\theta,e,h)$ with $\theta\in K$, $`\|e\|=1`$, $`0\le h\le\mathrm{diam}\, K`$, and $\theta+he\in K$. For $h>0$ use the secant distribution

$$
 S=\big(G_{ss,\theta+he}-G_{ss,\theta}\big)/h
$$

and at $h=0$ use the directional derivative along $e$. Against each smooth test the result is continuous in the triple, including at zero by continuous differentiability on the open parameter class. Every such distribution is nonzero on the receiver region by the two injectivity statements. Therefore some smooth nonnegative normalized test $w$ there gives a nonzero pairing. Such tests suffice since every real test is a difference of two nonnegative ones after adding a large bump on its support.

Take a smooth nonnegative approximate identity $j_\epsilon$ of unit integral around the source event, with $j_0$ the ideal impulse. The numbers $`\int w(S*j_\epsilon)`$ are jointly continuous in the triple and $\epsilon$ near zero. Indeed one averages pairings with small translates of $w$, and the shifted test argument above gives joint continuity in the translation as well. Each selected pairing thus stays bounded away from zero on some neighbourhood of its triple for all sufficiently small $\epsilon$. A finite subcover supplies finitely many weights, one common positive $\epsilon$ and a positive minimum of the bounds. Their maximum absolute pairing is bounded above by continuity on the same compact set of triples. This proves (5). The chosen pulse costs finite field energy by §1. A common time translation can place it wholly after the start of the trial.

If each reading has error at most $\eta_0$, two admissible fits differ in parameter norm by at most $2\eta_0/c_0$. The proof gives existence without an efficient design, a useful value of $c_0$ or an energy estimate uniform over widening model classes. The cubic and quartic terms can be arbitrarily hard to resolve as $g$ approaches zero. The field count, kinetic normalization and form of mixing are assumed. A requirement that each field report through its own bare cone remains an additional operational restriction.

[Reproducible check](front.py) evaluates (2) by numerical integration and (3) by a separate power series calculation. It checks the identifying coefficients with rational arithmetic. The numerical comparisons are diagnostics for the formulas.
