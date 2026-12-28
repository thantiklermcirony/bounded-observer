# How accurately must one flag be read?

**Daniel John Murray · Bounded Observer · R344 · Conditional finite-sample result**

[Earlier localization test](../Inside-R343/Locate.md) · [Harmonic bounds](../Inside-R343/Depth.md) · [Rational checker](robust.py) · [Report](robust.txt)

With one neutral flag and calibrated angular couplings, **2,800,000 independent fresh launches** suffice for the following decision under explicit error limits. The probability of wrongly declaring a positive-partial-transpose operator to have negative partial transpose is below **0.00403**. The cost excludes the original phase scan and calibration. No such experiment has been performed here.

## 1. What is assumed

There are 60 signal spins and 60 reference spins. Their counts of ones are $H_S,H_R$. Use the same one-pass model, input $\rho$ and fixed binary yes effect $E$ commuting with $T=H_S+H_R$ as in the earlier localization test. Set $D=H_S-H_R$. The original scan is required to fit all the printed data within three printed bars. In particular its top coefficient magnitude $c$ and mean $m$ satisfy

$$
c\ge t=0.06541990,\qquad m/2\le b=0.20191930/2.
$$

These are deterministic consequences of the scan premises. The confidence calculation below covers the additional launches only. It assigns no probability to those premises.

Write $O,F$ for the all-zero and all-one strings, and $A,B$ for full signal and empty reference or vice versa. Put $r_i=\rho_{ii}$ and $d_i=r_i E_{ii}$. The protocol uses no direct count readout or substituted input strings. It assumes coherent access to both signs of the calibrated rotation, a trusted independent flag, and the same reader whenever yes is used.

## 2. Estimate six entries

For each launch draw $j$ uniformly from 0 through 120 and independently draw the real or imaginary quadrature with equal probability. Set $\theta=\pi j/121$. For generator $G=T$ or $D$, couple the two branches of the balanced flag to $\exp(\pm i\theta G)$. Read the flag with sign $s=\pm1$, choosing the imaginary quadrature convention so its mean equals the positive imaginary part. The complex response is

$$
g_G=\mathrm{tr}(e^{2i\theta G}\rho).
$$

For the $D$ launches also read yes or no. The sign multiplied by the yes indicator has complex response

$$
f_D=\mathrm{tr}(E e^{i\theta D}\rho e^{i\theta D}).
$$

A no contributes zero to this second statistic. All launches count in the denominator. To estimate the real coefficient at frequency $k$ in the variable $2\theta$, multiply the sign or the sign times yes by $2\cos(2k\theta)$ for the real quadrature and $2\sin(2k\theta)$ for the imaginary one. Take the ordinary sample average.

| Launches | Response | Frequencies | Entries | Total error radius per entry |
|---:|---|---|---|---:|
| 1,700,000 | $g_T$ | 0 and 120 | $r_O,r_F$ | 0.0054 |
| 1,100,000 | $g_D$ | 60 and −60 | $r_A,r_B$ | 0.0065 |
| Same $D$ launches | $f_D$ | 60 and −60 | $d_A,d_B$ | 0.0036 |

The 121 settings separate all orders from 0 to 120 for $g_T$, and all orders from −60 to 60 for the other two responses. In $f_D$, a pair of basis states with the same total has differences of the same parity. Their average difference is an integer. The two extreme orders can only arise from the single strings $A$ and $B$. Thus the random grid estimates the stated entries without aliasing in the ideal model.

## 3. Decision rule

Use superscripts $+$ and $-$ on estimated entries to denote the sample mean plus or minus its radius, with negative endpoints replaced by zero. Form

$$
p^+=r_O^+r_F^+,\qquad h_-^2=r_A^-r_B^-,\qquad u_+^2=d_A^+d_B^+.
$$

* If $p^+<4t^2$ **or** $`p^+u_+^2<t^2 h_-^2`$, declare that the **input** has negative partial transpose across the banks.
* Otherwise declare that the **yes effect** has negative partial transpose across the banks.

Each declaration implies nonseparability. The unflagged operator could also be nonseparable. This protocol does not prove which subsystem caused any particular observed event.

## 4. Why the finite radii suffice

Write $p=r_O r_F$, $h=\sqrt{r_A r_B}$ and $u=\sqrt{d_A d_B}$. Positivity gives $u\ge t$ and $h\ge2t$, since the off-diagonal entry of a binary effect is at most $1/2$ in modulus. The [earlier product](../Inside-R343/Locate.md) is $P=p u^2/h^2$.

If the input has positive partial transpose (PPT), its relevant coherence is bounded by $\sqrt p$, so $p\ge4t^2$. Furthermore $P\ge t^2$. Thus neither input-declaration inequality can hold on simultaneous coverage.

Suppose instead that the yes effect is PPT. Its coherence is bounded by $\sqrt{E_{OO}E_{FF}}$, and the input coherence is bounded by $h$. Hence $t\sqrt p\le h\sqrt{d_Od_F}\le h(b-u)$. It follows that

$$
p\le R h^2,\qquad R=((b-t)/t)^2,\qquad
P\le [u(b-u)/t]^2\le (b-t)^2 .
$$

The last step uses $u\ge t>b/2$. To bound deviations of interval endpoints from true values, take **twice** the three listed radii, $x=0.0108$, $y=0.0130$, $z=0.0072$. Since $r_O+r_F\le1-2h$,

$$
p^+\le Rh^2+x(1-2h)+x^2 .
$$

If $p^+<4t^2$ we already declare the input. Otherwise $h>h_0=0.185$, because this convex quadratic is below $4t^2$ at both endpoints of $[2t,h_0]$. Now define

$$
\Delta_p=x(1-2h_0)+x^2,\quad
\Delta_h=0.8y,\quad \Delta_u=2bz+z^2.
$$

We have $p\ge p^+-\Delta_p\ge4t^2-\Delta_p>0.1^2$, so $r_A+r_B\le1-2\sqrt p<0.8$. This gives $h_-^2\ge h^2-\Delta_h>0$, also when endpoints are clipped. Since $d_A+d_B\le m$, we have $u_+^2\le u^2+\Delta_u$. Consequently

```math
\frac{p^+u_+^2}{h_-^2}
\le
\frac{(b-t)^2(1+\Delta_u/t^2)}
{(1-\Delta_p/(4t^2))(1-\Delta_h/h_0^2)}
<0.004118<t^2.
```

Thus on simultaneous coverage the rule never flags a PPT effect either. The [checker](robust.py) evaluates these constants with rational arithmetic.

## 5. A sufficient calibration and sample budget

Assume every launch is independent, with the same ideal source and reader, fresh settings and no selection on detection. At each setting and quadrature assume absolute angle error at most $10^{-6}$ radians in each controlled branch, flag quadrature error at most $10^{-4}$ radians, and all remaining imperfections together within total variation distance 0.00015 of the corresponding outcome law. The latter includes flag preparation, reader deviations, losses with a predefined outcome assignment and any source deviation. These are proposed requirements. They do not follow from the original experiment.

The controlled unitary changes by at most $`\|G\|10^{-6}`$ in operator norm, using $`\|T\|=120`$, $`\|D\|=60`$. The change in any sign mean is at most twice this, by expanding the difference of two conjugations of an observable of norm at most one. Rotation of the flag quadrature adds at most its angle error. The remaining deviation adds at most twice the total variation allowance. After averaging over quadratures, the sum of the absolute sine and cosine weights is at most $\sqrt2<1.5$. The bias per coefficient is therefore at most

$$
1.5(2\cdot120\cdot10^{-6}+10^{-4}+2\cdot0.00015)=0.00096 .
$$

Reserve a further 0.00004 for numerical error in forming each sample mean. Subtract 0.001 from each listed radius to obtain its statistical allowance $s_0$.

Each observation lies in $[-2,2]$, so the absolute centered value is at most 4. The second moment is at most 2 for each unconditioned flag estimator by averaging the squared sine and cosine weights. For the yes estimator it is at most 0.41. Indeed the ideal yes probability at each setting averages the ordinary scan probabilities at phases $2\theta$ and $-2\theta$, by invariance under the common rotation. The grid mean is $m$. The choice of flag quadrature does not change the ideal yes marginal. At either quadrature the actual yes probability increases by at most $2\cdot60\cdot10^{-6}+0.00015$, so its weighted second moment is bounded by twice the sum of $m$ and that allowance. The bound does not assume independence of the sign and the yes bit.

For a statistical allowance $s_0$, variance cap $v$ and sample size $n$, Bernstein's two-sided bound is

```math
2\exp\!\left(-\frac{n s_0^2}{2v+8s_0/3}\right).
```

For completeness, for a centered variable $Z$ with $|Z|\le4$ and variance at most $v$, expand the exponential and use $|\mathrm E Z^k|\le 4^{k-2}v$ and $k!\ge2\cdot3^{k-2}$ for integers $k\ge2$. For $0<\lambda<3/4$ the resulting moment generating function is at most $\exp(v\lambda^2/[2(1-4\lambda/3)])$. Multiply across independent launches and apply the exponential Markov inequality with $\lambda=s_0/(v+4s_0/3)$ to both signs to obtain the display.

All six exponents exceed 8. A union bound gives failure probability at most $12e^{-8}<0.00403$ without requiring independence among estimates obtained from the same launches. The bound concerns this fixed sample size and rule. Repeated looks, reader drift, memory between trials and departures from the calibration model require a new analysis.

Run **python -B robust.py** for the [exact arithmetic report](robust.txt). The script checks numerical constants and includes a decision function. It does not verify physical apparatus or establish the calibration assumptions.

