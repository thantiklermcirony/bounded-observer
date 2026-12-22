[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Bound.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# An error bound through the first change of sign

[Chapter guide](README.md) · [Exact equations](Scalar.md) · [Rational checks](../../collection/Structure/transfer.py) · [Mode table](../../collection/Structure/transfer.txt) · [Explore](../../collection/Structure/index.html)

**Claim.** Use [the parameters and solution of Chapter 28](../Return-Field/Repair.md) without a new fit. Set the scalar rod wave and its velocity to zero. At $Y=10600$ in the variable $y=1+z$, give each mode the same initial pair $(P,W)=(3/5,2/5)$ defined in [Scalar §3](Scalar.md). The normalization is per infinitesimal disturbance. A cold reference with the same initial pair uses $H_c^2=A+C y^3$ and $e_c=3Cy^3/2$. Denote today's signed linear contrast relative to that cold reference by $\mathcal T$. With $m=10^{11}$ and $k_0^2=10^{-7}n(n+2)$, put
$$
 b_i=\frac{k_0^4Y}{6m^2 C},\qquad x=\sqrt{6 b_i}.
$$
Then for $`0<b_i\le6`$,
$$
 \boxed{\left|\mathcal T-3\frac{\sin x-x\cos x}{x^3}\right|<0.008.} \tag{1}
$$
For $`0<k_0\le30`$ the stronger $|\mathcal T-1|<0.00027$ holds. These are bounds on signed amplitudes. Squaring an amplitude loses its sign.

| Sphere degree | Today's wavenumber in inverse ruler units | Interval for $\mathcal T$, rounded outward |
|---:|---:|---:|
| 20,964,104 | 6629.43 | 0.5072 to 0.5233 |
| 28,147,974 | 8901.17 | 0.0036 to 0.0197 |
| 28,592,052 | 9041.60 | −0.0169 to −0.0008 |
| 32,104,579 | 10152.36 | −0.0942 to −0.0781 |

There is a change of sign between allowed degrees. An exact zero on the discrete spectrum need not occur. A different initial velocity or start time changes the formula. These are conditional predictions, with no assertion that these very short modes are linear in the present sky.

## 1. Control the rapidly varying coefficients

Use $N=\log(Y/y)$, $X=(P,W)^t$, and [Scalar (3)](Scalar.md). Define
$$
 R_c=\frac{3Cy^3}{A+Cy^3},\quad L=K\eta,\quad
 B=\frac{L^2}{2R},\quad b=b_i e^{-N},\quad
 j_e=\frac{J}{3Cy^3},\quad E(y)=4\cdot10^{-13}y^{3/2}.
$$
Here $b$ measures the strength of the pressure correction. It is unrelated to the clock of the previous chapter. We have $`\eta<E(y)<E_*=4.4\cdot10^{-7}`$ since $H^2\le A+2Cy^3$, $\sin^2\alpha\le3H^2/m^2$ and $\cos\alpha>0.9999$. The previous [corrected-energy identity](../Return-Field/Repair.md) bounds the log drift of that energy times $y^{-3}$ by $8 E(y)$ per unit log expansion, and its relative difference from the uncorrected energy by $2.36 E(y)$. Integrating from today gives a log drift at most $16 E(y)/3$. With $\exp z\le1/(1-z)$ for $0\le z<1$ this implies $|j_e-1|\le 8 E(y)$. Consequently

```math
 0.89<R<3,\quad |R-R_c|\le7E,\quad
 B=\frac{b}{j_e\cos^2\alpha},\quad
 |B-b|\le50E,\quad B<6.01,\quad L<6.1.
```

For the $R$ estimate use $dR/d\log j_e=R(3-R)/3\le3/4$ at fixed $y$. The [rational checks](../../collection/Structure/transfer.py) include the constants below. They check numerical inequalities in this proof. The differential equations and estimates are paper arguments.

## 2. Remove the rapid rotation with a controlled remainder

Use the sum of absolute components and its matrix norm. Define

```math
 A(R,B)=\begin{pmatrix}-1&R/2\\1-B&-R/2\end{pmatrix},\quad
 D=\begin{pmatrix}0&R/2\\ B&3-R/2\end{pmatrix},\quad
 G=\mathrm{diag}(-L,L),\quad A_c=A(R_c,b).
```

Then

```math
 X'=(A_c+hD+gG)X+F,\qquad \|F\|_1\le110E\|X\|_1 . \tag{2}
```

Here is an explicit error account. Put $`I=(1-1.5E_*)^{-1}`$. In the first equation for $P'$ the eliminated $d$ contributes
$-g(LP+3R f\eta W)/(1+3g\eta)$. Keeping $-gLP$ costs at most $`I\max(3L/4,4.5)\eta\|X\|_1`$ and $`|P'|\le5\|X\|_1`$. In $W'$ the last term becomes
$$
 -(1-f)(L-R\eta)(LP+3R f\eta W)/(R(1+3g\eta)).
$$
Keep $-2B(1-f)P$ and drop $-3g\eta P'$. Together these changes cost at most $`[7.5+I(L+3B+3(L+3\eta))]\eta\|X\|_1`$. The two row bounds total less than $`60\eta\|X\|_1`$. With $2f=1+h$ the retained coefficients are $A(R,B)+hD+gG$. Changing only $A$ to $A_c$ costs at most another $`50E\|X\|_1`$. In particular $`\|X'\|_1\le16\|X\|_1`$.

Set
$$
 M=\eta(gD-hG/4),\qquad Z=(1-M)X.
$$
For the fast angle, $g'=(1/\eta+3g)h$ and $h'=-4(1/\eta+3g)g$. Direct logarithmic differentiation gives
$$
 R'=-2Rf(3-R),\quad \eta'/\eta=-Rf+Rg\eta,\quad
 L'/L=-2+Rf+Rg\eta,\quad B'/B=-4+6f+2Rg\eta .
$$
Thus $`\|D'\|_1\le24.1`$, $`\|G'\|_1\le12.3`$, $`\|M\|_1\le4.6E`$. The derivative of $M$ differs from $hD+gG$ by at most
$[(3.1+1.5)4.6+24.1/2+12.3/4]E<37E$ in matrix norm. Inserting (2) now gives

```math
 \|Z'-A_c Z\|_1\le[110+37+4.6(16+6)]E\|X\|_1
 \le250 E\|X\|_1. \tag{3}
```

The rapid derivatives have disappeared. Dropping every term containing $\eta$ before checking the size of $K$ would lose the pressure term proportional to $B$.

## 3. Why the small errors stay small

Let $(p_c,w_c)^t$ solve the slow equation with matrix $A_c$ and the same initial pair. Its propagator has norm at most $Q=2.7$ on **every forward subinterval**. Indeed when $0\le b\le2$, the diagonal plus absolute off-diagonal column sums are nonpositive, so the sum norm cannot increase. Use $Q=1$ throughout for $b_i\le2$.

If $`2<b\le6`$, the interval has length at most $\log 3$ and $\rho=R_c/2$ lies between 1.499 and 1.5. The symmetric part of $A_c$ is bounded above by $0.55$ times the identity since $(\rho+1-b)^2\le3.501^2<4(1.55)(2.049)$. In the ordinary two-component square norm the growth factor is at most $3^{0.55}$. Conversion back to the sum norm costs at most $\sqrt2$, giving the stated bound. This auxiliary norm imposes no spatial geometry.

Writing $`S_*=\sup\|X\|_1`$ and $`c=4.6E_*+250Q(2E_*/3)`$, variation of constants in (3), $`\int E\,dN\le2E_*/3`$ and the endpoint change of variables yield

```math
 S_*\le Q(1+4.6E_*)/(1-c),\quad
 \|X-(p_c,w_c)^t\|_1\le 4.6QE_*+c S_*.
```

The second bound is below $0.00056$ for $Q=2.7$ and $0.00008$ for $Q=1$.

At $b=0$ let the cold first component be $p_0$. The two components sum to one, so $p_0'=-p_0+\rho(1-p_0)$ and $`0.30<p_0\le0.60`$ by comparison at these two barriers. The associated contrast is proportional to $p_0/y$. For $k_0\le30$, $b_i<5\cdot10^{-10}$, so one more variation of constants costs at most $`\int b\,dN\le b_i`$. Today $e=e_c$ exactly and the ratio is $P/p_0$. This proves the stronger large-scale bound. Throughout the interval $\Delta/\Delta_{\rm cold}=P/(p_0j_e)$ and the fractional error stays below $0.00028$.

## 4. The closed formula

Write $p=p_c$, $w=w_c$, $T=p+w$. Then $T'=-bp$ and $p'=-(1+\rho)p+\rho T$. Use

```math
 F_a(b)=\sum_{j=0}^\infty\frac{(-3 b)^j}{j!\,a(a+2)\cdots(a+2j-2)},\quad
 U=F_7,\quad V=\tfrac23 b\,dU/db .
```

The empty product is one. For $a=5,7,9$ the series is the average of $`\cos(\sqrt{6b}\,t)`$ on $[-1,1]$ with weight proportional to $(1-t^2)^{(a-3)/2}$, by integrating the even powers. Thus $|F_a|\le1$, $U_b=-3F_9/7$, $|1-U|\le3b/7$, $|V|\le2b/7$.

The recursion gives $bU_{bb}+(7/2)U_b+(3/2)U=0$. Therefore
$$
 (UT+Vp)'=(\rho-3/2)Vw .
$$
Its initial value is $U(b_i)+(3/5)V(b_i)=F_5(b_i)=3(\sin x-x\cos x)/x^3$ by the weighted integral. This identifies the dependence on the starting state. The exact vacuum contribution to the drift is bounded using $3/2-\rho\le3A/(2Cy^3)$, $b=b_i y/Y$ and $|w|\le Q$. The integrated error is at most $`(2/7)b_i Q\,3A/(4CY)`$. At the final endpoint the difference between $UT+Vp$ and $T$ is at most $5b_iQ/(7Y)$.

It remains to convert $T$ to a potential ratio. Set $d_p=p-p_0 T$. Then
$$
 d_p'=-(1+\rho)d_p+p_0 b p,\qquad d_p(0)=0 .
$$
The factor from $\rho$ alone in the forward propagator to today is $`H_c(1)/H_c(y)\le\sqrt{1+A/C}\,y^{-3/2}`$. The factor from 1 cancels the $y$ in $b$. Therefore $`|d_p|_{\rm today}\le0.6 Q b_i(1.23)/Y`$, using $(2/3)\sqrt{1+A/C}<1.23$. Combining all four errors gives
$$
 \left|\frac{P_{\rm today}}{p_{0,\rm today}}-F_5(b_i)\right|
 \le\frac{0.00056+0.6 Q b_i(1.23)/Y}{0.30}
 +\frac{5 b_i Q}{7Y}+\frac{2 b_iQ}{7Y}\frac{3A}{4C}<0.008 .
$$
This proves (1). The table uses the odd and even partial sums through orders 19 and 20. The remaining terms alternate and decrease. To rule out any earlier reversal through $b_i=13/4$, the alternating tail gives $F_7(b_i)\ge1-3b_i/7+b_i^2/14-b_i^3/154>0$ on this interval. The cubic is decreasing and positive at the endpoint. Hence $F_5'=-3F_7/5<0$ there and $F_5(13/4)>0.01163>0.008$. The first change of sign is bracketed by the two middle modes in the table. No numerical evolution at mass $10^{11}$ enters those enclosures.

## 5. What the survey can check

With $D=p/y$ up to normalization, eliminating $w$ gives
$$
 D''+(2-\rho)D'+\rho(b-1)D=0,\qquad
 \rho b=\frac{k^4}{4m^2 H_c^2}.
$$
In particular the cold limit is the equation used in [Growth](Growth.md). The initial cold potential differs from the regular growing solution with $p_0+w_0=1$ by less than $10^{-11}$. Indeed the instantaneous stationary value $\rho/(1+\rho)$ decreases from $0.6$ and differs by less than this much at $Y$. The regular solution lies between these two values there by comparison. The difference decays thereafter.

The exact bound controls amplitude, **not the instantaneous derivative**. For example two measurements of $\log|\Delta|$ separated by $\delta N$ differ from the cold finite-difference log growth rate by less than $0.000561/\delta N$ on the large-scale band, from $|\log(1\pm0.00028)|$. At a separation 0.1 this is less than 0.00561. A redshift-space distortion measurement uses actual velocities and a survey template. Tracer dynamics, time averaging, the primordial spectrum, contributions outside the band and the conversion to a measured rms amplitude remain assumptions. The four reported growth measurements do not measure the reversal in the table.
