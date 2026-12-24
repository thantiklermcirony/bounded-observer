[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R114/Precision/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# From 26 finite phase registers to an error bar on the interaction

[R114](../README.md) · [Clock construction](../History/README.md) · [Field inverse](../Replay/README.md) · [Exact checks](../../../../papers/observation-2026-12-24/Inside-R114/Precision/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R114/Precision/results.txt)

**Conditional result.** The 26-register design in History admits a decoder with

```math
\Pr\!\left(|\widehat\eta-\eta|\ge 8\cdot10^{-18}\right)<3.9\cdot10^{-10}
```

on the restricted launch class below. Even if only the coarser guarantee of $10^{-18}$ absolute error on each of the five proper-time derivatives is used, the interaction error is below $5\cdot10^{-8}$ on that same good event.

These are bounds in model units under exact calibration of the field laws and the readout assumptions of History. The stated statistical budget includes phase displacement of order $10^{-87}$ cycles. It supplies no error allowance for uncertain field constants or unknown additional matter.

## 1. Inputs

Use the [Replay launch](../Replay/README.md) with $|\xi|\le1/20000$, $0<\lambda\le1$, $0\le\eta\le12$. Impose three restrictions,
$$
P=\dot\phi(0)\ge0.1,\qquad
X=W''(0)=\frac23\sum_j k_j^2 v_j^2\ge0.1,\qquad |k_j|\le107.
$$
The last bound applies to every excited mode. The decoder does not need the list of wave numbers, the mode fractions, the launch energy or the clock load fraction. The two lower bounds prevent loss of the scalar and spatial signals. The upper bound controls the early extrapolation and the largest possible spatial signal.

Write $s_i=d^i\log(V/6)/dt^i$ at launch and $\theta=s_1$. All derivatives here use proper time unless a density derivative is stated. The 24 early cumulative marks in [History section 4](../History/README.md), with the remainder and first register retained, supply simultaneous absolute bounds in the order $s_1,\ldots,s_5$,
$$
(2\cdot10^{-44},\ 9\cdot10^{-39},\ 8\cdot10^{-33},\
 8\cdot10^{-27},\ 9\cdot10^{-21}).
$$
The script recomputes these bounds from the interpolation estimate and explicit inverse derivatives. The clock errors can be correlated. Subsequent inequalities are deterministic on the joint good event.

## 2. A decoder that stays away from zero denominators

Set $\kappa=3/2$, $H=607/1920$, $h=1/12$, $F=1/3$, $L=1/4$, $q^2=1/96$, $C=1/5$, $A=(C+Fq^2)L$. Write $B=1/4096$, $\mu=1/1000$, $S=w_1^{-1}+w_2^{-1}$, $J=w_1^{-2}+w_2^{-2}$ with the calibrated widths. Define $g_i$ as the $`i`$th density derivative at $s=0$ of the following launch branch,
$$
g(s)=\frac{3(u+u_s)}{2V}
 =\frac{\mu}{4}e^{-s}\Big[1+\lambda B\big(-2S+2(J-S)s+Js^2\big)\Big].
$$

Apply the following formulas to the observations. Project each indicated intermediate result to its closed interval before reusing it. Such clipping cannot enlarge an absolute error relative to a true value in the interval.

1. Clip $\theta$ to $H+2h\pm1/20000$ and set $\xi=\theta-H-2h$.
2. Recover $\lambda=(1-4[(s_2+\theta^2)/\kappa-A]/\mu)/(2BS)$ and clip to $[0,1]$. Evaluate the $g_i$ with this estimate.
3. Recover $P=-[(s_3+2\theta s_2)/\kappa-\theta g_1+2HA]/(Fq^2L)$ and clip to $[0.1,1/6]$. Set $R=247/9000+4(H+h)\xi/3$ and $K=(R-P^2)/F$.
4. Compute the zero-frequency comparison $s_4^0,s_5^0$ from section 3. Put $U=(s_4-s_4^0)/\kappa$ and clip to $[0,170]$.

The useful elimination is
$$
d=PL\big[6P(\theta+H-P)+3R-Fq^2L\big],\qquad
Z=\frac{-(s_5-s_5^0)/\kappa-(5\theta+6h)U}{d}.
$$
Indeed $Z=\eta X$. The first row of Replay gives $U=FX+P^2LZ$. Adding $3P$ times this row to the second cancels the coefficient of $X$ and leaves $-dZ$. The corresponding combination on the data side equals $(s_5-s_5^0)/\kappa+(5\theta+6h)U$ because the lower three derivatives agree with the reference.

Clip $Z$ to $[0,4896]$, then set

```math
\widehat X=\mathrm{clip}_{[0.1,408]}\!\left(\frac{U-P^2LZ}{F}\right),\qquad
\widehat\eta=\mathrm{clip}_{[0,12]}(Z/\widehat X).
```

The same symbols on the right denote the intermediate estimates. To justify the caps, $`0.027<R<1/36`$ implies $K<(1/36-0.1^2)/F$, so $X\le2(107)^2K/3<408$, $Z<4896$, and $U\le170$. For the true and clipped arguments $\theta+H>0.79$ and

```math
0.01<0.1L[0.6(0.79-1/6)+3(0.027)-Fq^2L]<d<0.04.
```

## 3. The reference is finite arithmetic

It suffices to compute the reference at the estimated launch, without an extra run of the instrument. In the following formulas all derivatives are reference derivatives. Let $Q=R-P^2$, $L'=-2HL$, $F'=-FP$ and $A'=(C+Fq^2)L'+q^2 F'L$. Then

```math
\begin{aligned}
s_2^0&=\kappa(A+g_0)-\theta^2,\qquad
s_3^0=\kappa(A'+g_1\theta)-2\theta s_2^0,\\
P'&=-\theta P-Q/2,\\
P''&=-s_2^0 P-\theta P'+PQ/2-(P-\theta)(Q+Fq^2L)-Fq^2HL,\\
F''&=F(P^2-P'),\qquad F'''=F(-P^3+3PP'-P''),\\
H'&=\kappa(A+g_0/3)-\theta H,\qquad
H''=\kappa(A'+g_1\theta/3)-s_2^0H-\theta H',\\
L''&=-2(H'L+HL'),\qquad L'''=-2(H''L+2H'L'+HL'').
\end{aligned}
```

The scalar acceleration derivative uses $\dot Y^2=q^2L$ at launch and $(\dot Y^2+K)'=2(P-\theta)(\dot Y^2+K)$ for zero wave number. Obtain $A'',A'''$ by the product rule on $(C+Fq^2)L$. Differentiating the summed expansion equation gives

```math
\begin{aligned}
s_4^0&=\kappa(A''+g_2\theta^2+g_1s_2^0)-2[(s_2^0)^2+\theta s_3^0],\\
s_5^0&=\kappa(A'''+g_3\theta^3+3g_2\theta s_2^0+g_1s_3^0)
 -2[3s_2^0s_3^0+\theta s_4^0].
\end{aligned}
```

## 4. Why the numerical guarantee holds

The [check](../../../../papers/observation-2026-12-24/Inside-R114/Precision/check.py) carries each quantity as a bound $M$ on both magnitudes and a bound $e$ on their difference. Addition and subtraction add both bounds. Multiplication uses $M_x M_y$ and $M_x e_y+M_y e_x$. For a true quotient $y=n/d$ in $[0,Y]$ and a clipped estimate with denominator at least $`d_*`$,

```math
|\widehat y-y|\le
\frac{|\widehat n-\widehat d\, y|}{\widehat d}
\le\frac{e_n+Y e_d}{d_*}.
```

This uses the actual upper bound on the quotient once. It avoids a second division by a small lower bound. The final lines of this propagation give the following rounded-up absolute errors.

| Quantity | All five input errors at most $10^{-18}$ | Individual bounds from History |
|---|---:|---:|
| $P$ | $1.41\cdot10^{-14}$ | $6.15\cdot10^{-30}$ |
| $d$ | $7.68\cdot10^{-15}$ | $3.36\cdot10^{-30}$ |
| $Z$ | $3.76\cdot10^{-9}$ | $6.01\cdot10^{-19}$ |
| $X$ | $9.55\cdot10^{-11}$ | $1.26\cdot10^{-20}$ |
| $\eta$ | $4.91\cdot10^{-8}$ | $7.51\cdot10^{-18}$ |

As a separate check, Replay generates two launches with $\xi=0$, $\lambda=1/2$, $P=3/20$, wave numbers 0 and 10, and fraction $F/[2(F+\eta P^2L)]$ of the kinetic energy at 10. For $\eta=0,12$ the first four derivatives agree exactly and the fifth difference is $-164027/888000$. The decoder recovers both, including every vertex of the stated error box within tolerance. The bound for all intermediate errors follows from the arithmetic above.

Run **python -B check.py** from this folder with [Replay](../../../../papers/observation-2026-12-24/Inside-R114/Replay/check.py) beside it. No external packages are used. The decoder assumes exact processing of the label fractions and calibrated constants. A smaller instrument or an implementation subject to rounding, detector drift or uncertain dynamics requires its own budget. The result concerns an ideal continuum model with supplied clocks and an assumed spectral cutoff.
