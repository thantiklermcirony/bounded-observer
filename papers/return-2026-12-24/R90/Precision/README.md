# How accurately can a finite reference recognize a return?

[Overview](../README.md) · [Return and recovery](../Recovery/README.md) · [Exact-arithmetic check](check.py) · [Results](results.txt)

A clock is launched, then tested against its launch state. The apparatus must say **returned** with certainty at launch. How close can its return curve stay to the ideal if the apparatus itself has only a finite phase reference?

For the depth-16 clock, requiring absolute error at most **0.001 at every phase** gives the following costs in units of one energy step.

| Resource | Necessary | Sufficient |
| --- | ---: | ---: |
| Reference energy variance | Greater than 1517.00125 | 1517.12525 |
| Independent two-level systems with unit energy gap | 6,069 | 6,069 |
| Energy span | Greater than 77.89 steps | 240 steps on a coherent ladder |

The variance interval has width 0.124. The independent count is exact. The minimum span remains open. Each row can use a different preparation. The variance bound already follows at the single phase $\sin^2(\theta/2)=1/16$. The sufficient constructions work everywhere. Counting independent two-level systems is a preparation restriction. A coherent ladder with the same energy probabilities can be much smaller in Hilbert-space dimension than the full product.

These are mathematical limits in a specified measurement model. Predicting one binary return curve differs from testing a single event contrast or reproducing a full histogram. There are no measured data here.

## 1. The return that cannot be removed

Use the [R89 clock](../../R89/Clock/README.md) with $h$ steps. Its energy probabilities are $b_k=2^{-h}\binom hk$ for $k=0,\ldots,h$. The translated pure state multiplies launch amplitudes by $z^k$, where $z=e^{i\theta}$. Set $p=\sin^2(\theta/2)$. A phase-referenced launch projector would return

$$
R_{\rm ideal}(\theta)=|\mathbb E z^K|^2=(1-p)^h,\qquad K\sim\mathrm{Bin}(h,1/2).
$$

Supply an independent, setting-independent reference with finite energy law $M$ in the same units. Coherence between its energy levels is allowed. The phase advances the clock relative to this reference. An unknown common time offset acts on both. The fixed binary effect $E$ must commute with total energy $N=K+M$. Arbitrary control within each total-energy sector is assumed. Controls, source preparation and repeated reuse are outside the cost calculated here.

For a pure reference and sector $N$ of mass $m_N>0$, write $u_N,v_N$ for the normalized joint launch and translated vectors there. They have overlap

$$
\langle u_N,v_N\rangle=\mathbb E[z^K\mid N].
$$

The sectors have the same masses for both inputs. Certainty at launch requires $E_Nu_N=u_N$ on each occupied sector, since $I-E_N$ is positive. Thus $E_N$ dominates the rank-one projector onto $u_N$. Choosing those very projectors in all sectors is a single invariant detector attaining the simultaneous minimum at every phase,

$$
R(\theta)=\sum_N m_N |\mathbb E[z^K\mid N]|^2 .
$$

For a mixed reference, purify with an extra zero-energy register. The original detector tensored with identity is still allowed. Granting access to the purification can only lower the minimum. Thus the same formula is a lower bound for mixed references and is achievable for any prescribed energy law by a coherent pure preparation. A diagonal mixture of energies need not attain it.

**Imperfect launch.** Suppose the launch miss probability is at most $\epsilon_0$ and the actual return probability at the test phase is $q$. Split each overlap using $E_N+(I-E_N)$. Its modulus is at most $\sqrt{\langle v_N,E_Nv_N\rangle}+\sqrt{\langle u_N,(I-E_N)u_N\rangle}$ by Cauchy–Schwarz. The weighted Euclidean triangle inequality yields

$$
\sqrt R\le\sqrt q+\sqrt{\epsilon_0}.
$$

Consequently a measured-curve tolerance $\epsilon$ around the ideal implies the necessary inequality $R-R_{\rm ideal}\le\epsilon+\epsilon_0+2\sqrt{\epsilon_0(R_{\rm ideal}+\epsilon)}$. The exact resource counts above assume $\epsilon_0=0$. Experimental sampling uncertainty would also need separate treatment.

## 2. A variance cost for every reference

By conditional expectation, the excess over the ideal is

$$
\Delta_M(p)=R(\theta)-R_{\rm ideal}(\theta)
=\mathbb E|\mathbb E[z^K\mid N]-\mathbb E z^K|^2.
$$

Projecting the centered conditional mean onto $N-\mathbb E N$ gives

```math
\Delta_M(p)\ge
\frac{|\mathbb E[(N-\mathbb E N)z^K]|^2}{\mathrm{Var}\,N}
=\frac{h^2p(1-p)^{h-1}}{n},\qquad
n=4\mathrm{Var}\,N=h+4\mathrm{Var}\,M .
```

Indeed independence removes $M$ from the numerator, and differentiating $((1+z)/2)^h$ gives the centered moment $h(z-1)(1+z)^{h-1}/2^{h+1}$. Here $n$ can be real. For $h\ge2$ the maximum of the bound occurs at $`p_*=1/h`$. Write

$$
C_h=h(1-1/h)^{h-1}.
$$

A uniform tolerance $\epsilon$ requires $n\ge C_h/\epsilon$. For $h=16$ and $\epsilon=0.001$ this gives $`\mathrm{Var}\,M\ge1515.249623\ldots`$. Since the mean minimizes the mean-square distance to a constant, comparing to the midpoint of the energy range bounds the variance by one quarter of the squared span. The span must therefore be at least $77.8524\ldots$ steps. Section 5 strengthens this estimate.

## 3. Exact finite construction

Take $m$ independent unit-gap two-level systems in equal coherent superpositions of their energy eigenstates. Now $M\sim\mathrm{Bin}(m,1/2)$ and $n=h+m$. The whole return curve is

```math
R(\theta)=\sum_{r=0}^h
\frac{\binom hr^2}{\binom nr}\,p^r(1-p)^{h-r}.
```

To see this, represent the energy law by $n$ independent fair bits $X_i$. Write $K$ for the number of ones in the first $h$ bits. Expand $z^K$ as the product of $h$ factors $(1+z)/2+(1-z)(-1)^{X_i}/2$. Products of the independent signs over distinct subsets form an orthonormal basis. Conditioning on the total number of ones averages over all permutations, so each degree-$`r`$ coefficient becomes

$$
\frac{\binom hr}{\binom nr}
\left(\frac{1-z}2\right)^r\left(\frac{1+z}2\right)^{h-r}
$$

on each of the $\binom nr$ subsets. Summing squared moduli proves the formula. The term $r=0$ is the ideal, $r=1$ is exactly the variance lower bound, and all remaining terms are nonnegative.

**A rational certificate for the whole phase interval.** The excess polynomial in the degree-$`h`$ Bernstein basis has coefficients $c_0=0$ and $c_r=\binom hr/\binom nr$ for $r\ge1$. For $m>0$ these are strictly decreasing from $r=1$ onward. Its derivative divided by $h(1-p)^{h-1}$ equals

$$
\sum_{r=0}^{h-1}\binom{h-1}r(c_{r+1}-c_r)
\left(\frac p{1-p}\right)^r.
$$

There is exactly one interior maximum because the constant coefficient is positive and all higher coefficients are negative. Bracket it by rational bisection. For a bracket $[a,b]$ the value at $a$ bounds the maximum from below, while replacing $p^r(1-p)^{h-r}$ termwise by $b^r(1-a)^{h-r}$ bounds it from above.

| $h=16$ | Enclosing interval for maximum excess |
| --- | --- |
| $m=6068$ | $`[0.001000082413101,\,0.001000082413102]`$ |
| $m=6069$ | $`[0.000999917858076,\,0.000999917858077]`$ |

Every term with $r\ge1$ decreases with $m$ at any interior $p$. Hence 6,069 is the minimum in this binomial family. Section 5 proves that arbitrary independent unit-gap preparations cannot lower the count.

**Spending a fractional variance increment.** A pure coherent reference can have an energy law formed by mixing the law of $1+\mathrm{Bin}(6068,1/2)$ with that of $\mathrm{Bin}(6070,1/2)$, using weight $501/2000$ on the second. Their means coincide, so the variances interpolate exactly. Realize the new law using the square roots of its probabilities as amplitudes. The function $R$ is convex in the energy probabilities because each sector contributes $|a_N|^2/m_N$ with $`a_N=\mathbb E[z^K\mathbf 1_{\{K+M=N\}}]`$ linear in the law, and zero contribution at zero mass. Cauchy–Schwarz proves convexity of this quotient. Energy translation leaves $R$ unchanged. Applying the same maximum certificate to the weighted polynomial gives uniform excess at most $0.000999999984597$ at variance $1517.12525$.

## 4. Sharp small-error law, including the constant term in the variance

For fixed $h\ge2$, let $D_h(n)$ be the infimum over finite energy laws with $`4\mathrm{Var}\,M=n-h`$ of their worst phase excess. The first two terms are universal,

$$
D_h(n)=\frac{C_h}{n}+\frac{C_h(h-1)}{2n^2}+o(n^{-2}).
$$

Equivalently, the infimum reference variance for uniform tolerance $\epsilon$ is

$$
V_h(\epsilon)=\frac{C_h}{4\epsilon}-\frac{h+1}{8}+o(1)
\qquad(\epsilon\downarrow0).
$$

**Upper bound.** For the binomial construction the first two excess terms give, uniformly in $p$ and with the same estimate for the first derivative,

$$
\Delta_M(p)=\frac{h^2p(1-p)^{h-1}}{n}
+\frac{2\binom h2^2 p^2(1-p)^{h-2}}{n^2}+O(n^{-3}).
$$

The leading numerator has its unique maximum at $`p_*`$ with negative second derivative, so the maximum shifts by $O(1/n)$ and evaluating both terms at $`p_*`$ costs only $O(n^{-3})$. This yields the stated coefficients. For real $n$ interpolate equal-mean translated binomial laws whose sizes differ by two and bracket $n-h$. Linear interpolation of the two displayed inverse powers changes their sum by $O(n^{-3})$ and convexity supplies the same upper bound.

**Lower bound.** It suffices to consider sequences with $`\Delta_M(p_*)\le C_h/n+O(n^{-2})`$. A sequence improving the claimed second term would meet this condition. Fix $\theta=2\arcsin(1/\sqrt h)$ and define centered variables

```math
T=K-h/2,\quad W=\mathrm{Var}\,N=n/4,\quad
Y=(M-\mathbb E M)/\sqrt W,\quad X=Y+T/\sqrt W.
```

Thus $X$ has variance one. Write $A=\cos^h(\theta/2)$, $I=\sin(\theta T)$, $G=\cos(\theta T)-A$. From the first two derivatives of $\mathbb E e^{i\theta T}=\cos^h(\theta/2)$,

```math
\lambda=\mathbb E[TI]=\tfrac h2\sqrt{p_*}(1-p_*)^{(h-1)/2},\qquad
\beta=\mathbb E[T^2G]=-\tfrac{h(h-1)}4p_*(1-p_*)^{(h-2)/2}.
```

Split the conditional signal into imaginary and real parts. Removing the linear projection from the imaginary part gives the exact decomposition

```math
\Delta_M(p_*)=\frac{C_h}{n}+\rho^2+\|\mathbb E[G\mid X]\|_2^2,\qquad
\rho=\|\mathbb E[I\mid X]-(\lambda/\sqrt W)X\|_2.
```

Near saturation implies $\rho=O(W^{-1})$. It also determines the limiting cosine transform of $X$. Write $\chi(t)=\mathbb E\cos(tX)$, $\chi_Y(t)=\mathbb E\cos(tY)$. By independence, symmetry of $T$ and boundedness of $T$,

$$
\left|(\lambda/\sqrt W)\chi'(t)+\chi_Y(t)\mathbb E[I\sin(tT/\sqrt W)]\right|\le\rho .
$$

Uniformly on compact $t$ intervals, $\chi_Y-\chi=O(W^{-1})$ and the last expectation equals $t\lambda/\sqrt W+O(W^{-3/2})$. Hence $\chi'+t\chi=O(W^{-1/2})$. Integrating from $\chi(0)=1$ gives $\chi(t),\chi_Y(t)\to e^{-t^2/2}$. No higher moment assumption on the reference was used.

Now test the real part against $\cos(tX)$ for each fixed $t>0$. Independence and symmetry give

$$
W\mathbb E[G\cos(tX)]=W\chi_Y(t)\mathbb E[G\cos(tT/\sqrt W)]
\longrightarrow -\tfrac12 t^2\beta e^{-t^2/2}.
$$

Since $G$ is centered, Cauchy–Schwarz allows the denominator $`\mathrm{Var}\,\cos(tX)=(1+\chi(2t))/2-\chi(t)^2\to(1-e^{-t^2})^2/2`$. Therefore

```math
\liminf W^2\|\mathbb E[G\mid X]\|_2^2
\ \ge\ \frac{\beta^2t^4e^{-t^2}}{2(1-e^{-t^2})^2}.
```

Send $t$ to zero after taking the limit. The bound becomes $\beta^2/2$, giving $8\beta^2=C_h(h-1)/2$ in units of $n^{-2}$. This proves the second coefficient. The covariance bound forces $n\to\infty$ as tolerance vanishes, so the two-sided expansion can be inverted by bracketing $n=C_h/\epsilon+(h-1)/2$ with any fixed positive margin on either side. This gives the variance formula.

## 5. A finite lower bound tight enough to count independent systems

Specialize Section 4 to $h=16$, $`p_*=1/16`$, $A=(15/16)^8$ and $\epsilon=1/1000$. The following certificate uses no asymptotic approximation. Suppose a reference achieves tolerance at $`p_*`$ with $n\le n_0=6084.005$. The variance bound gives $n\ge C_{16}/\epsilon>6076$. Section 4 then implies

```math
\rho^2+\|\mathbb E[G\mid X]\|_2^2\le S:=\epsilon-C_{16}/n_0 .
```

We bound the first term, infer a lower bound on the second, and iterate until the two bounds are inconsistent.

**Controlling the cosine transform.** Let $s=1/\sqrt2$, $0\le u\le 2s$, $y=u/\sqrt n$. The identity $\chi(u)=\chi_Y(u)\cos^{16}y$ holds exactly. Dividing the imaginary-part identity by $\lambda/\sqrt W=\sqrt{C_{16}/n}$ and retaining the factor $`\|\sin(uX)\|_2\le u`$ from Cauchy–Schwarz gives

$$
|\chi'(u)+f(u)\chi(u)|\le\alpha u,\qquad
\alpha\ge\rho\sqrt{n/C_{16}},
$$

```math
f(u)=\sqrt n\tan y
\sum_{\substack{1\le j\le16\\j\ {\rm odd}}}
\frac{\binom{16}j}{16}
\left(\frac{\tan^2 y}{15}\right)^{(j-1)/2}.
```

Indeed the product-to-sum identity for $I\sin(uT/\sqrt W)$ takes half the difference of $\cos^{16}(\theta/2-y)$ and $\cos^{16}(\theta/2+y)$. Expanding gives exactly the odd powers above. In particular $f(u)\ge u$ throughout. For $0\le u\le s$ the upper bound $f(u)\le Lu$ with $L=1.0003$ follows from $y^2\le1/(2\cdot6076)$ and $\tan y/y\le(1-y^2/2)^{-1}$ by substitution into the finite sum.

Use the integrating factor for the differential equation with residual $\chi'+f\chi$. The initial term at $s$ is at least $e^{-Ls^2/2}$, and on any interval $[0,t]$ the residual contributes at most

```math
\alpha\int_0^t u\,\exp(-(t^2-u^2)/2)\,du=\alpha(1-e^{-t^2/2})
```

in modulus. For $0\le\alpha<1$ this gives the rational bounds

$$
\chi(s)\ge e^{-L/4}-\alpha(1-e^{-1/4})
\ge l:=0.77874-\alpha(1-0.77880),
$$

$$
\chi(2s)\le e^{-1}+\alpha(1-e^{-1})
\le U:=0.36788+\alpha(1-0.36788).
$$

Alternating Taylor sums certify the exponential roundings.

**The cost in the real part.** By the corresponding even-power expansion, evaluated at $y=s/\sqrt n$,

$$
\mathbb E[G\cos(sX)]
=A\chi(s)\sum_{j=2,4,\ldots,16}\binom{16}j
\left(\frac{\tan^2 y}{15}\right)^{j/2}
\ge\frac{4Al}{n_0}.
$$

Here the constant cancels and the first surviving term is at least $8s^2/n=4/n$. Also $`\mathrm{Var}\,\cos(sX)\le(1+U)/2-l^2`$. Consequently

```math
\|\mathbb E[G\mid X]\|_2^2
\ge B(\alpha):=\frac{(4Al/n_0)^2}{(1+U)/2-l^2}.
```

Start with $v=S$ as an upper bound on $\rho^2$. Round $\sqrt{vn_0/C_{16}}$ upward to the next multiple of $10^{-5}$ for $\alpha$, then replace $v$ by $S-B(\alpha)$. Each step is valid under the same hypothesis. The fifth forces $v<0$.

| Iteration | Upper $\alpha$ | Lower $B(\alpha)/S$ |
| ---: | ---: | ---: |
| 1 | 0.03396 | 0.79589 |
| 2 | 0.01535 | 0.91684 |
| 3 | 0.00980 | 0.95982 |
| 4 | 0.00681 | 0.98459 |
| 5 | 0.00422 | 1.00704 |

Thus $n>6084.005$, or $`\mathrm{Var}\,M>1517.00125`$. This forces a span greater than $77.89$ steps. Each independent two-level unit-gap contribution has variance at most $1/4$, so any such preparation needs at least 6,069 systems. Section 3 supplies exactly that many. Correlated energies or larger gaps change this counting argument. The variance bound still applies to the total reference energy, provided the reference remains independent of the probe.

## 6. A smaller span if the energy amplitudes are free

The independent construction uses thousands of steps. Instead, take $L=241$ consecutive levels with real reference amplitudes proportional to $(i+1)(L-i)$ at $`0\le i<L`$. This gives a **240-step span**. The following finite certificate bounds its excess uniformly by $0.000997$.

Let $w_i=(i+1)^2(L-i)^2$ inside that range and zero elsewhere. In sector $N$ put $v_{N,k}=\binom hk w_{N-k}$ and $D_N=2^h(\sum_i w_i)(\sum_k v_{N,k})$. Expanding the squared amplitude in Section 1 gives $R=\sum_{d=0}^h a_d\cos(d\theta)$, with

$$
a_d=(2-\mathbf 1_{d=0})\sum_N
\frac{\sum_{k=0}^{h-d} v_{N,k}v_{N,k+d}}{D_N}.
$$

The script rounds each sector contribution to $a_d$ down to a multiple of $10^{-24}$. As each cosine has modulus at most one, the total discarded error is at most $(h+1)(h+L)10^{-24}$. Convert the rounded polynomial to degree-$`h`$ Bernstein coefficients by expanding

$$
\cos(d\theta)=\sum_{j=0}^d(-1)^j\binom{2d}{2j}p^j(1-p)^{d-j},
$$

multiplying by $(p+1-p)^{h-d}$, and subtracting $(1-p)^h$. On each subinterval the maximum Bernstein coefficient bounds the polynomial from above, since the basis functions are nonnegative and sum to one. Repeatedly averaging neighboring coefficients gives the left and right coefficient lists for bisection at the midpoint. This is the binomial identity for changing the argument from $p$ to $p/2$ or $(1+p)/2$. The script subdivides as needed to depth at most 12, adds the discarded error and certifies the bound. This construction trades independent preparation for control of a prescribed coherent energy profile.

## Replay and scope

Run `python -B check.py` with standard Python. The script checks 125 small examples by direct sector summation, certifies the polynomial maxima and the interpolated upper bound, and checks the numerical inequalities of Sections 5 and 6 with integers and fractions. The general identities and asymptotics are analytical proofs above. No Lean verification is claimed for this note.

The optimal detector in Section 1 is allowed to measure the launch support in every total-energy sector. The calculation does not establish how to synthesize it within a particular finite interaction model. A finite reference with nonzero uncertainty is sufficient for approximate returns in this model, while exact agreement away from the exceptional endpoint phases is impossible at finite variance.
