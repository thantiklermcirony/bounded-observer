# How much must a sender leave in the field?

The [wave calculation](../Wave/README.md) uses a strong sender and a weak receiver to distinguish a fair bit. At **99.952% ideal success**, its sender exponent is **within 1% of the absolute minimum for those two fixed pulse shapes**. Improving the geometry or waveform can matter far more than tuning the strengths. The shapes incur a factor of **3,406 to 3,419** over the ideal of unrestricted quadrature matching.

This is a cost in displacement, measured as the negative log visibility that a coherent superposition of the two sender labels would retain after emission. The sender actually uses a definite label. This dimensionless cost does not measure joules or heat. A sender that had to preserve its label coherence would face a very different constraint.

## Channel and allowed choices

Let $a,b$ be adjustable real receiver and sender strengths, respectively. The drives are linear in a vacuum field, the sender finishes before the receiver starts, and no other interaction carries the sign. For unit-strength displacement vectors $\alpha,\beta$ in a common interaction picture define

```math
G_A=2\|\alpha\|^2,\qquad G_B=2\|\beta\|^2,\qquad
D=4\,\mathrm{Im}\sum_n\alpha_n\bar\beta_n,\qquad
\gamma=\frac{|D|}{2\sqrt{G_A G_B}}.
```

Take $G_A,G_B>0$. Cauchy–Schwarz gives $0\le\gamma\le1$. Equality at one requires a matched quadrature, which the receiver may lack the means to access. At zero there is no information from this channel. Assume $\gamma>0$ below. The receiver starts in an equal superposition. Its two possible density matrices have equal diagonals and off-diagonal entries $e^{-u}e^{\pm i d}/2$, where

$$
u=\Gamma_A=a^2G_A,\qquad \Gamma_B=b^2G_B,\qquad d=abD .
$$

Their difference has eigenvalues $\pm e^{-u}|\sin d|$. The appropriate signed $Y$ measurement attains the trace distance as a classical total variation distance. A fair bit then has optimal success $(1+\mathrm{TV})/2$ using only this receiver. Define the normalized sender cost $h=\gamma^2\Gamma_B$. We have

$$
\mathrm{TV}=e^{-u}|\sin d|,\qquad d^2=4uh.
$$

This optimization allows both gains to vary independently without amplitude or timing penalties. It concerns one ideal use of the channel. Extra gate errors, field access, feedback, gains outside the validity of the quadratic model or different waveforms require separate treatment.

## Sharp minimum, including all phase windings

For a target $`0<r<1`$ in TV, choose the unique $`0<x<\pi/2`$ satisfying

$$
r=e^{-\ell(x)}\sin x,\qquad
\ell(x)=\tfrac12 x\cot x,\qquad p(x)=\frac{x^2}{4\ell(x)}=\tfrac12x\tan x.
$$

Indeed $\ell$ decreases from $1/2$ to zero since $\ell'(x)=(\sin x\cos x-x)/(2\sin^2x)<0$. Thus the target increases from zero to one.

**The exact answer is**

$$
\boxed{\min\Gamma_B=\frac{p(x)}{\gamma^2},\qquad
\Gamma_A=\ell(x),\qquad |d|=x.}
$$

The stated receiver exponent and phase magnitude are necessary for the minimum. They also suffice, using $|a|=\sqrt{\ell(x)/G_A}$ and $|b|=\sqrt{p(x)/(\gamma^2 G_B)}$ with calibrated sign.

A quantitative proof controls near misses. Even relax the phase law to $d^2\le4uh$. Put $t=|d|$ and $\ell=\ell(x)$. For any feasible choice $u>0$, as $u=0$ forces zero phase. The tangent to sine at $x$ bounds $|\sin d|$ from above by $\sin x+\cos x(t-x)$. This follows by concavity up to $\pi/2$, beyond which the tangent is at least one. Feasibility gives

```math
\sin x(1+u-\ell)\le\sin x\,e^{u-\ell}\le|\sin d|
\le\sin x+\cos x(t-x).
```

Therefore $ux\le\ell(2t-x)$ and

$$
u x^2+\ell(t-x)^2\le\ell t^2\le4u\ell h,
\qquad
\boxed{h\ge p(x)+\frac{(t-x)^2}{4u}} .
$$

Equality at minimum forces $t=x$. The phase bound now gives $u\ge\ell$ and feasibility gives $u\le\ell$. Later phase lobes cannot improve the price. The same lower bound applies whenever the stated inequalities hold, even if a restricted device cannot attain the proposed gains.

### High reliability

Write $\delta=\pi/2-x$. The cancellation of the quadratic terms in $-\log r=\ell(x)-\log\cos\delta$ gives $-\log r=\pi\delta/4+O(\delta^3)$, while $p(x)=\pi/(4\delta)-1/2+O(\delta)$. Hence

$$
\gamma^2\min\Gamma_B
=\frac{\pi^2}{16(1-r)}-\frac{\pi^2}{32}-\frac12+O(1-r).
$$

The sharp limit of $(1-r)\gamma^2\min\Gamma_B$ is $\pi^2/16$. In terms of a fair-bit error probability $\epsilon=(1-r)/2$, the leading cost is $\pi^2/(32\gamma^2\epsilon)$. At the opposite limit $p(x)\sim e r^2/2$ as $r\downarrow0$.

## Numbers for the two balls

The [field certificate](../Wave/check.py) bounds $`34299<G_A<34301`$, $`9392<G_B<9394`$, $614<|D|<615$. These imply $3406.820892<1/\gamma^2<3418.854248$. For each actual set of coefficients the optimal gains may use those coefficients. The table encloses the resulting minimum over the uncertainty range, with outward rounding.

| Fair-bit success | Optimal receiver exponent, approximately | Enclosure of minimum sender exponent |
|---:|---:|---:|
| 75% | 0.381940 | 1,507 to 1,513 |
| 90% | 0.184157 | 7,736 to 7,764 |
| 95% | 0.096438 | 18,247 to 18,312 |
| 99% | 0.019872 | 102,317 to 102,679 |
| 99.9% | 0.001999 | 1,047,994 to 1,051,697 |
| 99.952% | 0.00095971336 | 2,186,306 to 2,194,029 |
| 99.99% | 0.000199988 | 10,504,737 to 10,541,843 |
| 99.999% | 0.00001999988 | 105,072,165 to 105,443,297 |

At $r=0.99904$, $`1.56957343035<x<1.56957343036`$ and $`641.7438953<p(x)<641.7438956`$. For the chosen $a=1/6000$, $b=46/3$ the success is above $0.99952311479811$ throughout the coefficient box. Compare at the **same** coefficients. The $G_B$ cancels, giving the strict one-percent result

$$
1.006656673 <\frac{b^2G_B}{\min\Gamma_B}
=\frac{b^2 D^2}{4G_Ap(x)}<1.009997247 .
$$

## If a single pair of gains must work for a whole calibration interval

There is a distinct minimax problem. Require one pair of strengths and a fixed sign convention across the entire independent coefficient box. Write $L\le |D|\le H$ with $`0<L<H`$, known sign of $D$, positive upper bounds $G_A^+,G_B^+$, and $\gamma_0^2=L^2/(4G_A^+G_B^+)$. The objective is the worst sender cost $b^2G_B^+$. Continuity gives the same supremum and feasibility test on open boxes. This treats all combinations as admissible and may be conservative for correlated coefficients.

Define

$$
x_c=\frac{\pi L}{L+H},\qquad
r_c=e^{-\ell(x_c)}\sin x_c,\qquad r_{\max}=\sin x_c.
$$

For $`0<r<r_{\max}`$ let $y=\min(x(r),x_c)$, $u_c=\log(\sin y/r)>0$. Then

$$
\boxed{\min b^2G_B^+=\frac{y^2}{4u_c\gamma_0^2}} .
$$

No finite gains reach $r_{\max}$. To see the ceiling, put $t=L|ab|$. The phase interval is $[t,tH/L]$. When $`t<x_c`$ its left endpoint has sine below $\sin x_c$. When $t\ge x_c$ its width is at least $\pi-2x_c$, the length of each interval on which absolute sine exceeds $\sin x_c$. Either way the minimum absolute sine is at most $\sin x_c$, and positive signal needs positive receiver loss. For $t\le x_c$ the interval lies in $[t,\pi-t]$ and the minimum is $\sin t$.

For $r\le r_c$ take $t=x(r)$ and $u=a^2G_A^+=\ell(x(r))$. This attains the earlier lower bound at the worst corner. For $r>r_c$ we have $y=x_c$ and $u\le u_c<\ell(y)$. When $t\ge y$, $t^2/(4u)\ge y^2/(4u_c)$ directly. When $`t<y`$, the same two tangent inequalities at $y$ give

$$
u-u_c\le (t-y)\cot y
=2\ell(y)(t/y-1)\le 2u_c(t/y-1).
$$

Thus $u y^2\le u_c t^2$ by completing the square. The common bound is attained at $t=y$, $a^2=u_c/G_A^+$, $|b|=y/(L|a|)$. The attaining interval lies in the first lobe, so one readout orientation suffices.

For $L=614,H=615$ the transition and ceiling in **success probability** are approximately $0.999498339211$ and $0.999999591609$. At success $0.99952$ the worst-case optimum lies in $[2194032.3301,2194032.3311]$. The rational gains $a=0.00016726372$, $b=15.2825646$ guarantee at least $0.99952000000647$ at cost below $2194032.399$. Their margin is tiny. The original gains spend about $`0.666\%`$ more than the worst-case minimum and leave more room for apparatus error. The ceiling reflects an intentionally coarse calibration interval. Better calibration changes it.

## Verification

[Price.lean](Price.lean) proves the normalized single-instance theorem in Mathlib, including existence and uniqueness of the target phase, a feasible optimizer, the phase penalty, the least cost, and necessity of the optimizer's phase and receiver exponent. The variables called $a,h,d$ in the Lean feasibility predicate are $u,h,d$ above. The [compiler log](Lean-log.txt) records 16 checked statements and their axioms. The field model, asymptotic expansion and minimax extension are analytic arguments outside the Lean file.

Run **python check.py** with Python 3. The [script](check.py) assumes the coefficient bounds above. Floating point proposes brackets, then exact fractions certify both endpoints by alternating series for sine, cosine and the negative exponential. Positivity of cosine below 2 places each target bracket in the first quadrant. For the calibration threshold the script brackets the unique zero of $\cos(x_c(H+L)/(2L))$ in that range of arguments. All printed intervals are rounded outwards. See [results](results.txt).
