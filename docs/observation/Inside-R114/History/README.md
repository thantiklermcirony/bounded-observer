[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/History/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A single material can record the expansion history

[R114](../README.md) · [Five-derivative replay](../Replay/README.md) · [R113 material](../../Inside-R113/Material/README.md) · [Earlier split](../../Inside-R113/Material/Resources.md) · [Clock readout](../../Inside-R113/Read/README.md) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R114/History/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R114/History/results.txt)

**Changing the number of recorded times need not change the mean gravitational solution.** One register can be split into finitely many registers whose energies and pressures add to the original ones in expectation. A 92-cell example reconstructs the scalar expansion rate throughout the observed interval to relative error below 0.278%. A more expensive construction recovers the first five proper-time derivatives at launch. The latter requires an explicit bound on the wave numbers. Both constructions use supplied material laws and calibrated levels.

## 1. A clock for each interval of density

Use $s=\log(V/6)$, $\theta=ds/dt>0$, $w_1=1/20$ and $W=w_2=23/200$. Here $t$ is proper time. Keep the first register with rate $`f_1=(1-s/w_1)_+^2`$. For $`0=u_0<u_1<\cdots<u_m=W`$, replace the second by $m$ independent registers with rates

```math
b_i(s)=(u_i-s)_+^2,\qquad
g_i=(b_i-b_{i-1})/W^2,\qquad b_0\equiv0.
```

The convention for $b_0$ matters in compression. On expansion it agrees with $`(-s)_+^2=0`$. Extending the first rate as $`(u_1-s)_+^2/W^2`$ for negative $s$ preserves the total there too.

Each rate is nonnegative, nonincreasing and convex. For $i>1$ it is linear below the preceding threshold, quadratic between thresholds and zero above its stop. First derivatives match. For all $s$,
$$
\sum_i g_i=f_2,\qquad \sum_i g_i'=f_2',\qquad \sum_i g_i''=f_2''
$$
with one-sided second derivatives. Give each ladder the same dimension $D$ and symmetric occupations of levels $0,\ldots,D-1$. Keep the **total** rest offset $m_0$ per element, shared across the ladders. Each number operator has mean $(D-1)/2$. The Hamiltonian $m_0I+2\pi(f_1 N_0+\sum g_i N_i)$ therefore has exactly the original mean and density derivative. The original comoving pressure and Einstein equations hold at the same active fraction $\lambda$. This is the sense in which the measurement is passive. The medium still gravitates, and its fluctuations and memory requirements depend on the split. An active element requires $\lambda>0$.

For arbitrary fixed occupations the [material bounds](../../Inside-R113/Material/README.md) on expansion still hold by summing the nonnegative $g_i,-g_i',g_i''$ with normalized coefficients between zero and two. For compression, at most one split piece is quadratic and linear pieces have total absolute slope at most $2/W$. Write $A=1-2B$, $B=1/4096$, $J=w_1^{-2}+W^{-2}$ and $u$ for the active material energy per coordinate volume. Applying the same square completions to the quadratic pieces and bounding the linear pieces gives
$$
(u+u')/\mu\ge A-2B(J+2/W)>0,\qquad
(3u+2u'-5u'')/\mu\ge3A-2B(34J/3+4/W)>0.
$$
Thus the material retains the dominant energy bound and the one-sided sound speed bound $0\le c_s^2<3/5$. The expectation identity requires symmetric means. It does not assign the same stress to different individual outcomes.

## 2. What the readings determine

Put $r(s)=1/\theta(s)$ and use $`dt=r\,ds`$. Once all rates have stopped, let $`Q_i=\int g_i\,dt`$. Then

```math
H(w)=\int_0^w(w-s)^2r(s)\,ds,\qquad
H(u_i)=W^2\sum_{j=1}^iQ_j .
```

The unsplit first register gives $H(w_1)/w_1^2$. All individual durations fit the original unambiguous phase interval because the split rates are nonnegative and their total is $f_2$. Differentiation gives
$$
H''(w)=2t(w),\qquad H'''(w)=2r(w),\qquad
\theta(w)=2/H'''(w).
$$
Here $t(0)=0$. Exact values on a dense family of marks uniquely determine a continuous expansion history. This is a limit over designs. A finite element holds only finitely many values. The recovered volume history alone contains no direct measurement of the three individual stretches.

### A finite, noisy mesh

Suppose every $Q_i$ has absolute error at most $\delta$. For equal cells of width $h=W/m$, the third forward difference of $H$ divided by $2h^3$ can be computed using only three consecutive readings,
$$
\widehat r_i=\frac{W^2}{2h^3}(\widehat Q_{i+3}-2\widehat Q_{i+2}+\widehat Q_{i+1}).
$$
In the absence of error this is the average of $r(ih+h(U_1+U_2+U_3))$ over independent uniform variables on $[0,1]$, by three integrations of the derivative. The sampling noise contributes at most $2W^2\delta/h^3$. Likewise a second difference recovers a local average of elapsed proper time with error at most $W^2\delta/h^2$. No accumulated prefix error appears in these differences.

In the expanding model, $\dot\theta\le-\theta^2/3$ and $(V\theta)^{\displaystyle\cdot}\ge0$ imply $r/3\le r'\le r$. Since $0.482<\theta_0<0.484$, one has $1/0.484\le r\le e^W/0.482<2.33$. For a requested point in the interval select the nearest available centre $ih+3h/2$. The mean distance of the sampled points from the requested point is at most $3h/2$. Indeed inside that three-cell window the mean absolute distance is convex as a function of the requested point and largest at an endpoint. Clip the estimate to the known range. Thus
$$
|\widehat r-r|\le 2.33(3h/2)+2W^2\delta/h^3,\qquad
|\widehat\theta/\theta-1|\le0.484|\widehat r-r|.
$$
For $m=92$, $h=1/800$ and $\delta=10^{-10}$ the two bounds are below $0.00573$ and $0.00278$. The [R113 shaped packet](../../Inside-R113/Read/README.md) uses 36 binary degrees of freedom per register. A union bound for all 93 registers gives failure below $1.4\cdot10^{-9}$. This covers all requested points simultaneously.

## 3. Five early marks and the cost of differentiation

Choose $h>0$ with $`5h<w_1`$. Place the first five thresholds at $h,2h,\ldots,5h$. Define

```math
L(w)=3H(w)/w^3=3\int_0^1(1-t)^2 r(tw)\,dt,\qquad
A_k=\binom{k+3}{3}.
```

For $0\le k\le4$, $r^{(k)}(0)=A_kL^{(k)}(0)$. Estimate this by $A_k\Delta_h^k\widehat L(h)/h^k$, using only $k+1$ positive marks. For $M_{k+1}=\sup_{[0,5h]}|r^{(k+1)}|$ the error is bounded by
$$
b_k M_{k+1}h+C_kW^2\delta/h^{k+3}.
$$

| $k$ | $b_k$ | $C_k$ |
|---:|---:|---:|
| 0 | $1/4$ | $3$ |
| 1 | $3/5$ | $12$ |
| 2 | $1$ | $280/9$ |
| 3 | $10/7$ | $200/3$ |
| 4 | $15/8$ | $9688/75$ |

To verify the bias, the normalized derivative average has weight $3A_k t^k(1-t)^2$ with mean $(k+1)/(k+4)$. The forward difference averages $L^{(k)}$ at arguments of mean $(1+k/2)h$. Multiplication gives $b_k h$. For the noise, substitute the prefixes and collect the coefficient of each independent reading,
$$
C_k=3A_k\sum_{i=1}^{k+1}\left|\sum_{j=i}^{k+1}
\frac{(-1)^{k+1-j}}{j^3}\binom{k}{j-1}\right|.
$$
The last row estimates $H^{(7)}(0)/2$. With $h=0.009$ the worst-case noise term alone exceeds 35,716 at R113 resolution. Therefore a guarantee for two ordinary durations does not justify treating high derivatives as measured.

## 4. A finite route to all five derivatives under a spectral cutoff

Here is one sufficient construction for the [launch family](../Replay/README.md), assuming **all excited wave numbers have magnitude at most 107**. Set $R=1/1712$. On the analytic launch branch the following local bound holds in the complex $s$ disk of radius $R$,
$$
|r(s)|<2.23.
$$
A verification follows below. The split thresholds do not interrupt this continuation of the mean geometry because the total rates reduce algebraically to the two original quadratics near launch.

Place $n=24$ marks at $s_i=Ri/(100n)$, then a final mark at $W$. Keep the first clock, giving 26 registers. Interpolate $L(Rz)$ at $z_i=i/(100n)$ by a polynomial of degree at most 23. On $|z|=b=1/200$ the combined error is at most
$$
E=\frac{2.23}{1-b}\left(\frac{a+b}{1-a}\right)^n+
3W^2\delta\left(\frac{n}{aR}\right)^3
\frac{(3n)^{n-1}}{(n-1)!},\qquad a=1/100 .
$$
For the first term integrate the analytic interpolation remainder on the unit circle, or approach it from inside. With $\omega(z)=\prod(z-z_i)$ the integrand is $L(R\zeta)\omega(z)/[(\zeta-z)\omega(\zeta)]$ with the usual $1/(2\pi i)$ factor. Residues give the remainder and the displayed ratio bounds the products. For the second term the $`i`$th sample error is at most $3W^2i\delta/s_i^3$. The sum of the absolute Lagrange basis values is bounded by summing $(a+b)^{n-1}(n/a)^{n-1}/[(i-1)!(n-i)!]$. Cauchy's coefficient bound now gives
$$
|\Delta r^{(k)}(0)|\le A_k k! E/(bR)^k,\qquad 0\le k\le4 .
$$

Use the scaled R113 packet with $D=2^{288}$, so $\delta=10^{-10}/2^{252}$. In the [packet construction](../../Inside-R113/Read/README.md) scale $D,m$ by $2^{252}$, divide the statistical radius, systematic displacement allowance and hyperbolic parameter by that factor, and divide the excess of the Chebyshev parameter above one by its square. The check redoes the rational tail inequalities. All 26 durations jointly meet the error allowance except with probability below $3.9\cdot10^{-10}$. Every displayed derivative error is then below $6\cdot10^{-19}$.

For proper-time derivatives use $s'(t)=1/r$ and apply $r^{-1}d/ds$ successively. The script evaluates the resulting Laurent polynomials with a mean-value error bound. It takes $r\ge2$ along the error segment and $`|r^{(i)}|\le2.23\,i!/R^i+1`$ for $i>0$. The errors in $s^{(1)}(0)$ through $s^{(5)}(0)$ are below $10^{-18}$. This does **not** imply a uniform tolerance for the coupling obtained from these derivatives. The inverse can be arbitrarily ill-conditioned when the spatial excitation or another identifying factor tends to zero.

### Why the local analytic bound holds

Use the [R113 evolution](../../../../papers/observation-2026-12-24/Inside-R114/Source/Inside-R113/Trigger/model.py) with normalized mode velocities. Write $A=a_{\rm metric}^{-2}$, $B_y=b_{\rm metric}^{-2}$, $z=1/V$, $F=e^{-\phi}$, $m_P=(1+D_{\rm w})P$ and $P=\dot\phi$. Divide each nonzero initial mode velocity out of its evolution. Write $x_j=k_j u_j/v_j(0)$ and $y_j=\dot u_j/v_j(0)$, so $(x_j,y_j)=(0,1)$ initially. If $K_0=\sum v_j(0)^2>0$, let $d_j=v_j(0)^2/K_0$. Then
$$
K=K_0\sum d_jy_j^2,\qquad G=B_yK_0\sum d_jx_j^2,\qquad
D_{\rm w}=\eta AG .
$$
The launch constraint gives $K_0<0.083$ and $|P_0|<0.167$. In the complex continuation take radii $0.01$ around each launch $H_i$, $0.02$ around $A,B_y,z,F,m_P$, and $0.30$ around each $x_j,y_j$. These give $|\theta|>0.45$, $|F|>0.313$ and $|D_{\rm w}|<0.009$. There are no denominator zeros. Primes below are $s$ derivatives,
$$
x_j'=k_jy_j/\theta,\qquad
y_j'=(P/\theta-1)y_j-(1-\eta AP^2/F)B_y k_j x_j/\theta .
$$
The remaining equations are the same analytic launch equations divided by $\theta$. The material term obeys $`|u+u_s|\le\mu(1+B[2+\sum_{w\in\{w_1,W\}}((1+R/w)^2+2(1+R/w)/w)])`$, allowing all load fractions between zero and one. The rational box check bounds $R$ times the absolute right sides by $0.000299$ for the expansion rates, $0.000301$ for the other ordinary variables and $0.181$ for the wave variables. These are strictly inside the chosen radii. The integral iteration from the initial point along radial segments thus stays inside the box. Bounded derivatives of the analytic right sides there give the usual factorial convergence of successive Picard differences. The solution remains analytic in the disk and $|1/\theta|<1/0.45<2.23$.

## 5. A limit even with arbitrarily many thresholds

On a broader class of expanding histories consider $\psi(x)=x^7(1-x)^9$ on $[0,1]$, zero above one. For small $`\ell<w_1`$ perturb $`r_*=(640/309)e^{s/2}`$ by

```math
r_\ell(s)-r_*(s)=c\ell^p\psi'''(s/\ell),\qquad c=10^{-9}.
```

For $p=1$ or $5$ both histories satisfy $r/3\le r'\le r$ by the derivative bounds on the bump. Three integrations using the zero initial values give

```math
H_\ell(w)-H_*(w)=2c\ell^{p+3}\psi(w/\ell).
```

Thus all marks beyond $\ell$ agree exactly, including the first unsplit clock. The fourth launch derivative changes by $7!c\ell^{p-4}$. With $p=1$ any finite mesh can miss an arbitrarily large change by taking $\ell$ below the first mark. With $p=5$ the fifth derivatives are uniformly bounded, but every split reading on **every mesh** changes by at most $2c\ell^8/W^2$. At error $\delta=c\ell^8/W^2$ the midpoint data fit both histories. The worst-case derivative error is at least half their separation, proportional to $\delta^{1/8}$. This matches the exponent obtained by balancing the two fourth-derivative terms in section 3. The example concerns a regularity class of histories. It does not construct a second solution of the specified Einstein equations.

## Costs and replay

The high-precision example needs 7,488 binary degrees of freedom in the clock states and phase calibration of order $10^{-87}$ cycles. The rest offset scales as $D$ and the coordinate element density as $1/(D-1)$ at fixed load. These are formal costs. Nothing here realizes a laboratory instrument or a microscopic sampling density. The continuous medium and isolation through later inspection are supplied assumptions.

Run **python -B check.py** with assertions enabled. The transcript checks the algebraic and numerical bounds. The field equations, observer coupling, analytic argument and error model remain explicit mathematical assumptions or written derivations.
