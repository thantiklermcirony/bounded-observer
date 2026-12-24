[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Weak/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Five pairs of stretch readings per window

[R111](../README.md)

**A finite reading rule.** Record transverse area $A$ and longitudinal stretch $\ell=L/L_0$ at five clock marks in each of two windows. The two sets of readings suffice to recover a sign in either of the specified homogeneous solutions, including the version with two balanced beams. The calculation uses no measured rates, curvature sensor, stored duration prediction or value of the unperturbed signal. Its cost is high precision in the underlying stretches and relative timing. The extra sampling equipment is treated as a test instrument.

## What the readings integrate

Use the stationary material frame of R110 Through and normalized proper time $j=\tau/L_0$, so $`dj=\ell\,dT`$. A prime denotes $d/dT$, a dot $d/dj$. Set $B=\log L$, $R=A'$, $\kappa=3/2$, and take $\beta=0$ for the original solution or $\beta=1/1024$ for the balanced beams. In the two pressureless windows the longitudinal equation is
$$
V=AB'-R/2,\qquad V'=\kappa A H+\beta,\qquad
Q=H+\frac{\beta}{\kappa A}.
$$
This uses spatial homogeneity, the unit material gradient and the specified mean stress. The extra term is the longitudinal minus transverse pressure of the beams in the scaled equation.

Define three functions of measured stretches and a new integration coordinate

```math
F=\ell/\sqrt A,\qquad p=A^{-3/2},\qquad q=A/\ell,\qquad ds=p\,dj .
```

Then $dF/ds=A\dot\ell-\ell\dot A/2=V$ and $\dot V=\kappa q Q$. On two adjacent time panels let $S_1,S_2$ be the respective increments of $F$ divided by the corresponding increments of $s$. Define $W$ to rise linearly **in $s$** from zero to one on the first panel and fall to zero on the second. Integration by parts gives

```math
S_2-S_1=\int W\,dV=\kappa\int W q Q\,dj,\qquad
M=\frac{S_2-S_1}{D},\qquad D=\kappa\int W q\,dj .
```

Thus $M$ is an exact positive weighted average of $Q$. A secant here is an integral of $V$, so no assumption about the value of a derivative at a selected instant is needed.

The input from the two interval integrations in **Source/Next-observation** and **Meter** is as follows. On $[4.75,4.77]$ and $[4.91,4.93]$ the plus case has $H=1/5$ throughout. The minus case has $0.0004<1/5-H<0.0011$ throughout the early window and $H=1/5$ throughout the late one. For any positive weights the beam contribution to late minus early lies between $-0.0000051$ and zero, since
$$
\frac{1}{1024\kappa}\left(\frac1{4.75}-\frac1{4.93}\right)<0.0000051 .
$$
Consequently the true difference is nonpositive for plus and greater than $0.0003949$ for minus. No subtraction of a beam template is required.

## Sampling rule

1. Start each schedule when the nominal area lies $0.0005$ to $0.0015$ above the lower window edge. One finite trigger is to poll area every $0.001$ in $j$ and use the first report at least $0.0006$ above the edge. Allow $0.00005$ total coarse area error at each nominal poll. With $1/3\le\dot A\le0.75$ on the windows, the first crossing obeys the start condition. Indeed it can overshoot by at most $0.00005+0.00075$ above the trigger, and an earlier poll below the window cannot skip this band. The scan from area 4 through both windows takes at most 3001 polls by $\dot A\ge1/3$.
2. Use the five offsets $0,\ 0.0044,\ 0.011,\ 0.0158,\ 0.023$ in $j$ from the nominal start. Allow an absolute error of $2\cdot10^{-10}$ in each sampled $A$ and $\ell$ and a displacement at most $2\cdot10^{-10}$ in each sampling time relative to the schedule. The first pair can be captured at each poll and kept only at the trigger. Even the last pair is inside the window because $0.0015+0.75(0.023+2\cdot10^{-10})<0.02$.
3. The panels have lengths $0.011$ and $0.012$. On each, interpolate $p$ quadratically at the three local nodes $0,2/5,1$ in unit panel coordinates. Interpolate $q$ by two straight segments. Form $\widehat W$ using cumulative integrals of the interpolated $p$, normalized separately on each panel. Use the measured endpoint $F$ values, the same integrated $p$ for each secant denominator and $`\widehat D=\kappa\int\widehat W\widehat q\,dj`$. All integrals are of piecewise polynomials. The function **estimate** in **check.py** implements the quotient using rational arithmetic and rounds $A^{-1/2}$ down to 18 decimal places.
4. Compare the late estimate to the early estimate. **Report minus if late minus early exceeds $0.00015$, otherwise plus.** The difference can be obtained by comparing cross products of positive denominators. The threshold is twice the allowed final error per reading. It uses no prediction of the midpoint of two clock durations.

## Error certificate

Here are bounds from the model that control interpolation, independently of higher derivatives of the activation switch. Write $\lambda=1/64$ and $s_0\in[0,1]$ for the pressure switch. On $4\le A\le5$,
$$
R'=\lambda\ell s_0,\qquad
B'=\frac{3AE/4+\lambda(1-s_0+s_0\ell)+\beta}{R}-\frac{R}{4A}.
$$
The map energy satisfies $E(4)=21/80$ and $E'=-2(R/A)(E-H)$ by the field equations, with $`0<H\le E`$. Hence $E(4)(4/A)^2\le E\le E(4)$. Up to a possible first hit of $\ell=3$, $1\le R\le1+3\lambda<1.05$ since $T-4\le1$. Substitution gives $`0.53<B'<1.04`$. As $\ell(4)=1$ and $e^{1.04}<3$, that hit is impossible. Already at $A=4.75$ one has $\ell\ge\exp(0.53\cdot0.75/1.05)>1.4$.

In the windows $\dot R=\lambda$, $\dot A=R/\ell$, $\dot\ell=B'$ and
$$
\ddot\ell=\frac{\kappa H+\beta/A+R'/(2A)-RB'/A}{\ell}.
$$
Differentiating $R/\ell$ twice now gives bounds
$$
|\dot A|\le0.75,\quad |\ddot A|<0.57,\quad |\dddot A|<1,\quad
|\dot\ell|\le1.04,\quad |\ddot\ell|<0.22,\quad |V|<5.
$$
These imply $`0.089<p<0.097`$, $q>1.58$, $|\dddot p|<0.06$, $|\ddot q|<6$ by ordinary differentiation. The script checks all rounded inequalities with fractions. In particular $D\ge\kappa(1.58)(0.089/0.097)(0.023)/2>0.025$ by bounding the mass of the triangle on each panel.

Timing displacement and measurement errors combine into at most $e=4.2\cdot10^{-10}$ absolute error in either stretch at a nominal node. On the enlarged rectangle $4.74\le A\le5.01$, $1.39\le\ell\le3.01$ the sums of absolute partial derivatives for $F,p,q$ are below $0.62,0.032,4$ respectively. Including inverse-root rounding gives $|\widehat F-F|<2.61\cdot10^{-10}$ at each endpoint.

For the three quadratic nodes the sum of absolute basis weights is below two. Only one can be negative, with magnitude at most $\max((1-u)^2/(4u),u^2/(4(1-u)))$ for $u=2/5$. Also $x(1-x)|x-u|\le1/20+1/40$ on $[0,1]$ by splitting at $1/2$ in the absolute difference. The polynomial interpolation remainder therefore gives relative errors
$$
r_p\le\frac{2(0.032e+10^{-18})+0.06(0.012)^3/80}{0.089}<1.5\cdot10^{-8},
\quad
r_q\le\frac{4e+6(0.0072)^2/8}{1.58}<2.5\cdot10^{-5}.
$$
Both interpolants remain positive. Each nonzero triangular weight is a ratio of two integrals of $p$ over the appropriate portions of its panel. Combining these errors bounds the relative denominator error by $r_D=(1+r_p)(1+r_q)/(1-r_p)-1$. Each true secant is bounded by 5, so each secant error is bounded by
$$
d_S=\frac{2(2.61\cdot10^{-10})/(0.011\cdot0.089)+5r_p}{1-r_p}.
$$
Since $|M|<0.201$,
$$
|\widehat M-M|\le\frac{2d_S/0.025+0.201r_D}{1-r_D}<0.000060 .
$$
A common final gain in $[0.8,1.2]$ and common additive offset still permit $0.000075$ total error per reported reading relative to the transformed true value. The offset cancels and $0.8(0.0003949)-0.00015>0.00015$. This proves the rule. The common final gain allowance does not relax relative timing, trigger or raw stretch accuracy.

Run **python -B check.py** with Python 3.9 or later. **results.txt** records the rational bounds and a separate floating-point integration with alternating errors for both loads and both signs. The latter is an illustration. The guarantee relies on the supplied window enclosures. It establishes a finite observation protocol conditional on local rulers and a stable clock. It supplies neither a microscopic implementation of these instruments nor a bound for their additional gravitational load.
